# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

`mcp-tw-ly` is an MCP (Model Context Protocol) server that exposes Taiwan Legislative Yuan (立法院) public data as AI-callable tools over stdio JSON-RPC 2.0. Data source: [https://v2.ly.govapi.tw](https://v2.ly.govapi.tw) — no authentication required.

## Commands

```bash
# Run server
uv run python mcp_server.py

# Interactive dev/test with MCP Inspector
uv run mcp dev mcp_server.py

# Run all tool E2E tests (hits live API)
uv run python tests/test_all_tools.py
```

## Architecture

```
stdio (JSON-RPC 2.0)
  → mcp_server.py          side-effect imports trigger tool registration
    → app.py               FastMCP singleton (mcp)
      → tools/legislator.py  @mcp.tool() decorated functions
        → services/container.py  lazy singleton: get_lyv2_client()
          → sources/lyv2_client.py  domain methods per resource
            → sources/http_source.py  retry + timeout HTTP client
              → sources/base_source.py  abstract interface
```

### Key Patterns

- **Tool registration**: `mcp_server.py` imports tool modules as a side effect; `@mcp.tool()` + `Field()` registers each function with the MCP runtime.
- **Client lifecycle**: `services/container.py` holds a module-level singleton `LyV2Client`. Configurable via env vars `LYV2_API_HOST`, `LYV2_RETRIES`, `LYV2_TIMEOUT`.
- **Error handling**: `SourceAPIError` is caught in every tool and returned as `{"error": True, "status_code": ..., "endpoint": ..., "message": ...}` — tools never raise.
- **Path params**: `LyV2Client` methods use `{term}/{name}` style paths; `HttpSource._format_path` URL-encodes them.

### Adding a New Tool

1. Add a method to `sources/lyv2_client.py` for the new endpoint.
2. Add the tool function with `@mcp.tool()` in `tools/legislator.py` (or a new module).
3. If a new module, import it in `mcp_server.py`.
4. Add a test case in `tests/test_all_tools.py`.

### Code Conventions

- All code, docstrings, and tool descriptions in English; Chinese only in API parameter names/values (to match the upstream API).
- All tools return `dict`.
- Use `Pydantic Field()` for every parameter — description is required.
- Call `client = get_lyv2_client()` inside the tool, not at module level.
