
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agent.tools import create_langchain_tools
from agent.graph import create_agent

from pathlib import Path


async def main():

    server_path = (
        Path(__file__).parent
        / "mcp_server"
        / "server.py"
    )

    params = StdioServerParameters(
        command="python",
        args=[str(server_path)]
    )

    async with stdio_client(params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            mcp_tools = await session.list_tools()

            tools = create_langchain_tools(
                session,
                mcp_tools
            )

            agent = create_agent(tools)

            print("MCP File Assistant is ready!")

            while True:

                query = input("\nYou: ")

                if query.lower() in ["exit", "quit"]:
                    break

                response = await agent.ainvoke({
                    "messages": [
                        {"role": "user", "content": query}
                    ]
                })

                print("\nAssistant:")
                print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
