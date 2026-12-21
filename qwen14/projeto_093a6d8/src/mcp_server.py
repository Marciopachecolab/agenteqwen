"""MCP server: the project's tools, usable by any MCP client (Claude Desktop, VS Code,
Cursor, an agent framework...).

    python -m src.mcp_server                       stdio (the client starts it itself)
    python -m src.mcp_server --http                HTTP, on http://127.0.0.1:8000/mcp

Tools (the same functions the agents call, in src/tools/):
    latin_form       analyses a Latin word: lemma, morphology, quantities, stress
    rules_in_period  the sound changes dated in a period
    check_step       checks one step of a derivation (notation, what changed, the rule)
    derive_with_rules  the whole derivation by the rule engine (no model)

Check it with the MCP Inspector:  npx @modelcontextprotocol/inspector python -m src.mcp_server
"""

import os
import sys

try:  # mcp 2.x
    from mcp.server.mcpserver import MCPServer as Server
    MCP_V2 = True
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server
    MCP_V2 = False

server = Server(
    "phonetique-historique",
    instructions=("Tools for the historical phonetics of French (Latin to modern French), "
                  "in the Bourciez notation used by the agrégation jury. Dates are years "
                  "(negative = BC). Start with latin_form, then go through the periods "
                  "with rules_in_period, and check each step with check_step."),
)


# The tools are imported inside each function, so that a problem with one of them
# (e.g. pycollatinus for latin_form) does not stop the others from working.

@server.tool()
def latin_form(word: str) -> list:
    """Analyse a Latin word (e.g. 'cantare'): its possible lemmas and morphology, and for each
    a transcription in Bourciez notation with vowel quantities and the tonic stress, plus notes
    (hidden quantities, muta cum liquida...)."""
    from .tools.latin import latin_form as tool
    return tool(word)


@server.tool()
def rules_in_period(date_from: int, date_to: int) -> list:
    """Every sound-change rule whose dates overlap the period, with its change, conditions and
    dates. Years, negative before Christ: e.g. 400 to 499 for the 5th century."""
    from .tools.rules import rules_in_period as tool
    return tool(date_from, date_to)


@server.tool()
def check_step(previous_form: str, new_form: str, rule_id: str = "") -> dict:
    """Check one step of a derivation, e.g. [kantáre] -> [k̮antáre] with rule palat_ka: the notation
    (brackets, Bourciez symbols, one stressed vowel), what changed between the two forms, and whether
    that change matches the rule. It does not check the rule's conditions."""
    from .tools.check import check_step as tool
    return tool(previous_form, new_form, rule_id)


@server.tool()
def derive_with_rules(word: str) -> dict:
    """The whole derivation of a Latin word (e.g. 'cantare') to modern French by the rule engine:
    the sound changes of the rule table applied in chronological order, without any language model.
    Returns the Latin form, every step (date, form, rule) and the final form."""
    from .rule_engine import derive
    return derive(word)


if __name__ == "__main__":
    if "--http" in sys.argv:
        # in Docker the server must listen on 0.0.0.0 (set MCP_HOST); on your computer, 127.0.0.1
        host = os.environ.get("MCP_HOST", "127.0.0.1")
        if MCP_V2:
            server.run(transport="streamable-http", host=host)
        else:  # mcp 1.x: host and port are settings
            server.settings.host = host
            server.run(transport="streamable-http")
    else:
        server.run()
