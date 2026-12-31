"""Read-only stdio adapter. The client can never select the demo identity."""

import json
import os
from http.client import HTTPConnection
from typing import Annotated, Any

from mcp.server.fastmcp import FastMCP
from pydantic import Field

server = FastMCP("Synthetic desk")


@server.tool()
def lookup(
    ticket: Annotated[int, Field(gt=0, le=2**63 - 1)],
    question: Annotated[str, Field(min_length=1, max_length=500)],
) -> dict[str, Any]:
    """Look up guidance for one synthetic desk ticket. Always requires review."""
    conn = HTTPConnection("127.0.0.1", int(os.environ.get("LAB_PORT", "18080")), timeout=8)
    try:
        conn.request(
            "POST",
            f"/tickets/{ticket}/assist",
            json.dumps({"question": question}),
            {"Authorization": "Bearer north-demo", "Content-Type": "application/json"},
        )
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError("Lookup unavailable. Use manual review.")
        data: dict[str, Any] = json.loads(response.read())
        return data
    finally:
        conn.close()


if __name__ == "__main__":
    server.run(transport="stdio")
