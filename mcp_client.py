import asyncio
import sys
from langchain_mcp_adapters.client import MultiServerMCPClient



async def load_tools():
    client = MultiServerMCPClient(
        {
            "support_tools": {
                "transport": "stdio",
                "command": sys.executable,
                "args": ["-m", "mcp_server.server"],
            }
        }
    )

    return await client.get_tools()

async def main():
    tools = await load_tools()
    order_tool = next(tool for tool in tools if tool.name == "order_status")
    result = await order_tool.ainvoke({"order_id": "ORD-1001"})
    print(result)

    # for tool in tools:
    #     print(tool.name)

if __name__ == "__main__":
    asyncio.run(main())

