# Contributing

Thank you for contributing to this MCP Server!

## Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-tw-ly.git
cd mcp-tw-ly
uv venv && source .venv/bin/activate
uv pip install -e .
```

## Adding a New Tool

1. **Choose module**: Pick an existing file in `tools/` or create a new `tools/{domain}.py`
2. **Write the tool**:
   ```python
   from app import mcp
   from pydantic import Field
   from services.container import get_lyv2_client
   from sources import SourceAPIError

   @mcp.tool()
   def my_new_tool(
       param: str = Field(description="What this param does"),
   ) -> dict:
       """What this tool does — shown in MCP tools/list."""
       client = get_lyv2_client()
       try:
           return client.some_method(param)
       except SourceAPIError as e:
           return {"error": True, "status_code": e.status_code, "endpoint": e.endpoint, "message": str(e)}
   ```
3. **Register**: If you created a new module, add `import tools.{module}  # noqa: F401` in `mcp_server.py`
4. **Test**: Add a test case in `tests/test_all_tools.py`
5. **Verify**: Run `uv run python tests/test_all_tools.py`

## Code Conventions

- English for code, docstrings, and tool descriptions; Chinese only in API parameter names/values (to match the upstream API)
- Use `LyV2Client` methods via `get_lyv2_client()` — never call `requests` directly in tool functions
- All tools return `dict`
- Use Pydantic `Field()` for every parameter — description is required
- Call `client = get_lyv2_client()` inside the tool, not at module level

## Testing

All tests run against the live API:
```bash
uv run python tests/test_all_tools.py   # Run all tool tests
```

## Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/add-new-tool`
3. Make your changes
4. Run tests
5. Submit a PR with a clear description
