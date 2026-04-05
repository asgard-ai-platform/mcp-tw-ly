# mcp-tw-ly

MCP server for querying Taiwan's Legislative Yuan (立法院) public data via the [Legislative Yuan API v2](https://v2.ly.govapi.tw). Built on [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) over stdio JSON-RPC 2.0.

[繁體中文](README.zh-TW.md)

## Features

- **No authentication required** — public API, no API keys needed
- **`@mcp.tool()` decorator** — Pydantic-typed tool registration
- **Claude Code integration** — `.mcp.json` auto-discovery + `CLAUDE.md`

## Available Tools

| Tool | Description |
|------|-------------|
| `list_legislators` | List legislators with optional filters (term, party, constituency, name) |
| `get_legislator` | Get a single legislator by term and name |
| `get_legislator_meets` | Get meetings attended by a legislator |
| `get_legislator_propose_bills` | Get bills proposed by a legislator |
| `get_legislator_cosign_bills` | Get bills co-signed by a legislator |
| `get_legislator_interpellations` | Get interpellations where the legislator is the interpellator |
| `list_bills` | List bills with optional bill filters |
| `get_bill` | Get a single bill by bill number |
| `get_bill_related_bills` | Get bills related to a bill |
| `get_bill_doc_html` | Get HTML document entries for a bill |
| `get_bill_meets` | Get meetings related to a bill |
| `list_meets` | List meetings with optional filters |
| `get_meet` | Get a single meeting by meeting code |
| `get_meet_ivods` | Get IVOD entries related to a meeting |
| `get_meet_bills` | Get bills related to a meeting |
| `get_meet_interpellations` | Get interpellations related to a meeting |
| `list_interpellations` | List interpellations with optional filters |
| `get_interpellation` | Get a single interpellation by ID |

## Quick Start

```bash
# Run server
uv run python mcp_server.py

# Interactive dev/test (MCP Inspector)
uv run mcp dev mcp_server.py
```

### Claude Code Integration

Add to your Claude Code config via `.mcp.json` (already included in this repo):

```json
{
  "mcpServers": {
    "mcp-tw-ly": {
      "command": "uv",
      "args": ["run", "python", "mcp_server.py"],
      "cwd": "/path/to/mcp-tw-ly"
    }
  }
}
```

## Project Structure

```
mcp-tw-ly/
├── app.py                   # MCPServer singleton
├── mcp_server.py            # Entry point (stdio transport)
├── sources/
│   ├── http_source.py       # Base HTTP client with retry
│   └── lyv2_client.py       # Legislative Yuan API v2 client
├── services/
│   └── container.py         # Dependency injection / client factory
└── tools/
    ├── bill.py              # Bill MCP tools
  ├── interpellation.py    # Interpellation MCP tools
    ├── meet.py              # Meet MCP tools
    └── legislator.py        # Legislator MCP tools
```

## Data Source

All data comes from [https://v2.ly.govapi.tw](https://v2.ly.govapi.tw) — Taiwan Legislative Yuan open data API v2 (govapi.tw). No API key required.

## Testing

```bash
python tests/test_all_tools.py   # Run all tool E2E tests
```

## License

MIT License — see [LICENSE](LICENSE) for details.
