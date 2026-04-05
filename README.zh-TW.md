# mcp-tw-ly

[![PyPI version](https://img.shields.io/pypi/v/mcp-tw-ly)](https://pypi.org/project/mcp-tw-ly/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tw-ly)](https://pypi.org/project/mcp-tw-ly/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tw-ly)](https://github.com/asgard-ai-platform/mcp-tw-ly/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tw-ly)](https://github.com/asgard-ai-platform/mcp-tw-ly/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tw-ly)](https://github.com/asgard-ai-platform/mcp-tw-ly/commits/main)

台灣立法院公開資訊查詢 MCP 伺服器，資料來源為 [立法院 API v2](https://v2.ly.govapi.tw)。基於 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 透過 stdio JSON-RPC 2.0 提供 AI 可呼叫工具。

[English](README.md)

## 功能特色

- **無需認證** — 公開 API，不需要 API Key
- **`@mcp.tool()` 裝飾器** — Pydantic 型別化工具註冊
- **Claude Code 整合** — `.mcp.json` 自動發現 + `CLAUDE.md`

## 可用工具

| 工具 | 說明 |
|------|------|
| `list_legislators` | 列出立法委員，支援過濾（屆、黨籍、選區、姓名） |
| `get_legislator` | 依屆次與姓名查詢單一立委資料 |
| `get_legislator_meets` | 查詢立委出席會議記錄 |
| `get_legislator_propose_bills` | 查詢立委提案議案 |
| `get_legislator_cosign_bills` | 查詢立委連署議案 |
| `get_legislator_interpellations` | 查詢立委質詢記錄 |
| `list_bills` | 列出議案，支援議案欄位過濾 |
| `get_bill` | 依議案編號查詢單一議案資料 |
| `get_bill_related_bills` | 查詢議案相關議案 |
| `get_bill_doc_html` | 查詢議案文件 HTML 內容 |
| `get_bill_meets` | 查詢議案相關會議 |
| `list_meets` | 列出會議，支援會議欄位過濾 |
| `get_meet` | 依會議代碼查詢單一會議資料 |
| `get_meet_ivods` | 查詢會議相關 IVOD |
| `get_meet_bills` | 查詢會議內議案 |
| `get_meet_interpellations` | 查詢會議內質詢 |
| `list_interpellations` | 列出質詢，支援質詢欄位過濾 |
| `get_interpellation` | 依質詢編號查詢單一質詢資料 |

## 快速開始

```bash
# 啟動伺服器
uv run python mcp_server.py

# 互動式開發／測試（MCP Inspector）
uv run mcp dev mcp_server.py
```

### Claude Code 整合

透過 `.mcp.json` 加入 Claude Code（本 Repo 已附）：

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

## 專案結構

```
mcp-tw-ly/
├── app.py                   # FastMCP 單例
├── mcp_server.py            # 入口（stdio 傳輸）
├── sources/
│   ├── http_source.py       # 基礎 HTTP 客戶端（含重試）
│   └── lyv2_client.py       # 立法院 API v2 客戶端
├── services/
│   └── container.py         # 依賴注入 / 客戶端工廠
└── tools/
    ├── bill.py              # 議案相關 MCP 工具
    ├── interpellation.py    # 質詢相關 MCP 工具
    ├── meet.py              # 會議相關 MCP 工具
    └── legislator.py        # 立委相關 MCP 工具
```

## 資料來源

所有資料來自 [https://v2.ly.govapi.tw](https://v2.ly.govapi.tw) — 立法院開放資料 API v2（govapi.tw），無需 API Key。

## 測試

```bash
python tests/test_all_tools.py   # 執行所有工具 E2E 測試
```

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。
