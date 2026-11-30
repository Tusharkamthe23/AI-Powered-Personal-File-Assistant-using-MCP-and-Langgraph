"""MCP client entry point."""

import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER_PATH = (
    Path(__file__).resolve().parent.parent
    / "mcp_server"
    / "server.py"
)


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=[str(SERVER_PATH)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP connection
            await session.initialize()

            # Discover available tools
            tools = await session.list_tools()

            print("\nAvailable MCP Tools:")

            for tool in tools.tools:
                print(tool.name, "-", tool.description)

            # Execute list_files
            result = await session.call_tool(
                "list_files",
                arguments={}
            )

            print("\nFile List:")
            print(result.content)

            # Execute search_files
            result = await session.call_tool(
                "search_files",
                arguments={"keyword": "resume"}
            )

            print("\nSearch Results:")
            print(result.content)


if __name__ == "__main__":
    asyncio.run(main())
