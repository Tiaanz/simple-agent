import asyncio
from dotenv import load_dotenv

from agent import Agent
from mcp_client import MCPClient


load_dotenv()  # load environment variables from .env


async def main():
    if len(sys.argv) < 2:
        print("Usage: python client.py <server1.py> [server2.py ...]")
        sys.exit(1)

    servers = {}
    server_paths = sys.argv[1:]

    for arg in server_paths:
        if "=" not in arg:
            raise ValueError(f"Invalid server argument: {arg}")

        name, path = arg.split("=", 1)
        servers[name] = path

    client = MCPClient()
    agent = Agent(client)
    try:
        for name, path in servers.items():
            await client.connect_to_server(name, path)

        await agent.chat_loop()
    finally:
        await client.cleanup()


if __name__ == "__main__":
    import sys

    asyncio.run(main())