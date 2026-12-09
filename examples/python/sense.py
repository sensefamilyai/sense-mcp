"""Minimal helper for calling Sense MCP tools from a script.

Set SENSE_TOKEN to an API token from Settings > Developer > API Tokens.
"""
import os

import requests


def sense(tool, **arguments):
    response = requests.post(
        "https://api.getsense.ai/mcp/",
        headers={
            "Authorization": f"Bearer {os.environ['SENSE_TOKEN']}",
            "Accept": "application/json, text/event-stream",
        },
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/call",
              "params": {"name": tool, "arguments": arguments}},
        timeout=30,
    )
    response.raise_for_status()
    result = response.json()["result"]
    if result.get("isError"):
        raise RuntimeError(result["content"][0]["text"])
    return result["structuredContent"]
