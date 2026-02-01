from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pathlib import Path

class MCPClient:
    def __init__(self):
        # Initialize session and client objects
        self.tool_registry = {}
        self.sessions: dict[str, ClientSession] = {}
        self.exit_stack = AsyncExitStack()

    async def connect_to_server(self, name: str, server_script_path: str):
        """Connect to a MCP server

        Args:
            server_script_path: Path to the server script (.py or .js)
        """
        is_python = server_script_path.endswith(".py")
        is_js = server_script_path.endswith(".js")
        if not (is_python or is_js):
            raise ValueError("Server script must be a .py or .js file")

        if is_python:
            path = Path(server_script_path).resolve()
            server_params = StdioServerParameters(
                command="uv",
                args=["--directory", str(path.parent), "run", path.name],
                env=None,
            )
        else:
            server_params = StdioServerParameters(command="node", args=[server_script_path], env=None)

        stdio_transport = await self.exit_stack.enter_async_context(stdio_client(server_params))
        self.stdio, self.write = stdio_transport
        session = await self.exit_stack.enter_async_context(ClientSession(self.stdio, self.write))

        await session.initialize()
        self.sessions[name] = session

        # List available tools
        response = await session.list_tools()
        for tool in response.tools:
            self.tool_registry[tool.name] = {
                    "session": session,
                    "server": name,
                    "tool": tool,
                }
        print("\nConnected to server with tools:", [tool.name for tool in response.tools])

    async def cleanup(self):
        """Clean up resources"""
        await self.exit_stack.aclose()


