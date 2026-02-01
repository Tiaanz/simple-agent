from pathlib import Path
from google import genai
from google.genai import types

from until import convert_mcp_tool_to_gemini_function

# "gemini-3-flash-preview"
# "gemini-2.5-flash"
GEMINI_MODEL = "gemini-3-flash-preview"
SYSTEM_PROMPT = Path("system_prompt.md").read_text(encoding="utf-8")


class Agent:
    def __init__(self, client):
        self.model = genai.Client()
        self.mcp_client = client

       
    async def chat_loop(self):
        """Run an interactive chat loop"""
        print("\nAgent Started!")
        print("Type your queries or 'quit' to exit.")

        while True:
            try:
                query = input("\nQuery: ").strip()

                if query.lower() == "quit":
                    break

                response = await self.process_query(query)
                print("\n" + response)

            except Exception as e:
                print(f"\nError: {str(e)}")
    
    async def process_query(self, query: str) -> str:
        contents = [
        types.Content(
            role="user",
            parts=[types.Part(text=query)],
        )
        ]

        tools_gemini = [
        convert_mcp_tool_to_gemini_function({
            "name": registry["tool"].name,
            "description": registry["tool"].description,
            "input_schema": registry["tool"].inputSchema,
                }) for registry in self.mcp_client.tool_registry.values()
            ]


        config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
        tools=[types.Tool(function_declarations=tools_gemini)],
        )

        return await self._run_model_until_done(contents, config)
    
    async def _run_model_until_done(self, contents, config, depth=0):
        if depth > 8:
            return "Tool recursion limit reached."

        response = self.model.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config=config,
        )

        if not response.candidates:
            return "No response"

        candidate = response.candidates[0]
        parts = candidate.content.parts if candidate.content else []

        tool_called = False
        print("parts", parts)

        for part in parts:
            if part.function_call:
                tool_called = True

                tool_name = part.function_call.name
                tool_args = part.function_call.args
                print(f"[Calling tool {tool_name}]")

                entry = self.mcp_client.tool_registry[tool_name]
                session = entry["session"]

                result = await session.call_tool(tool_name, tool_args)

                print("function_call_result", result.content)

                extracted_text = ""
                for item in result.content:
                    if hasattr(item, "text"):
                        extracted_text += item.text

                tool_response_part = types.Part.from_function_response(
                    name=tool_name,
                    response={"result": extracted_text},
                    )

                contents.append(
                    types.Content(role="tool", parts=[tool_response_part])
                )

        # Recurse ONLY after all tool calls are executed
        if tool_called:
            return await self._run_model_until_done(contents, config, depth + 1)

        # Base case: text-only response
        final_text = []
        for part in parts:
            if part.text:
                final_text.append(part.text)

        return "\n".join(final_text)