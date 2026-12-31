"""Exercise the bounded tool workflow against the running desk."""

import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run() -> None:
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
        env={"LAB_PORT": os.environ.get("LAB_PORT", "18080")},
    )
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools = await session.list_tools()
        assert [tool.name for tool in tools.tools] == ["lookup"]
        for ticket, expected in [(101, "N-7"), (102, None), (103, "denied")]:
            result = await session.call_tool(
                "lookup", {"ticket": ticket, "question": "Refund guidance?"}
            )
            if expected == "denied":
                assert result.isError
            else:
                assert not result.isError and result.structuredContent
                assert result.structuredContent["citation"] == expected
                assert result.structuredContent["review_required"]
            print(ticket, expected)


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(run(), timeout=35))
