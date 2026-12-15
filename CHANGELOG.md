# Changelog

## [0.1.1] - 2026-12-15

### Fixed
- Cap the `mcp` dependency below 2.0. mcp 2.x removed `mcp.server.fastmcp`, so fresh installs that resolved mcp 2.x failed at startup.

## [0.1.0] - 2026-03-30

### Added
- 18 MCP tools across 4 domains: legislators, bills, meetings, interpellations
- `LyV2Client` with retry and timeout for Legislative Yuan API v2
- Pagination and filtering support for all list endpoints
- E2E test runner covering all 18 tools
- Claude Code integration (.mcp.json, CLAUDE.md)
- Documentation in English and Traditional Chinese
