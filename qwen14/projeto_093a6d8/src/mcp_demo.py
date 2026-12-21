"""Shows the MCP server working: starts it, lists its tools and calls three of them.

    python -m src.mcp_demo
"""

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def text(result) -> str:
    return "\n".join(c.text for c in result.content if hasattr(c, "text")) or "(empty)"


async def main():
    params = StdioServerParameters(command=sys.executable, args=["-m", "src.mcp_server"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            print("Tools:", ", ".join(t.name for t in tools), "\n")
            for name, args in [("latin_form", {"word": "cantare"}),
                               ("rules_in_period", {"date_from": 400, "date_to": 499}),
                               ("check_step", {"previous_form": "[kantáre]", "new_form": "[k̮antáre]",
                                               "rule_id": "palat_ka"})]:
                print(f"{name}({json.dumps(args, ensure_ascii=False)})")
                out = text(await session.call_tool(name, args))
                print(out[:600] + (" ..." if len(out) > 600 else ""), "\n")


if __name__ == "__main__":
    asyncio.run(main())
