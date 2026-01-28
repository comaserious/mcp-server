import asyncio
from fastmcp import Client
from server import mcp   # FastMCP 객체 import

async def main():
    client = Client(mcp)   # 👈 FastMCP를 transport로 전달

    async with client:
        tools = await client.list_tools()
        print("TOOLS:", tools)

        result = await client.call_tool(
            name="add",
            arguments={"a": 3, "b": 5}
        )
        print("RESULT:", result.data)

asyncio.run(main())
