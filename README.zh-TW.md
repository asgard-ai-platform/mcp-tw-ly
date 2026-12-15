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
- 選用環境變數：`LYV2_API_HOST`（API 主機，預設 `https://v2.ly.govapi.tw`）、`LYV2_RETRIES`（重試次數，預設 3）與 `LYV2_TIMEOUT`（逾時秒數，預設 60）

## 快速開始

### 安裝

```bash
pip install mcp-tw-ly
```

從原始碼安裝（貢獻者）：

```bash
git clone https://github.com/asgard-ai-platform/mcp-tw-ly.git
cd mcp-tw-ly
uv run python mcp_server.py

# Interactive dev/test (MCP Inspector)
uv run mcp dev mcp_server.py
```

### 搭配 Claude Code

```bash
claude mcp add --transport stdio mcp-tw-ly -- mcp-tw-ly
```

或是從本地 clone 執行，本 repo 內附的 `.mcp.json` 會被自動偵測：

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

### 搭配 Claude Desktop

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "mcp-tw-ly": {
      "command": "mcp-tw-ly"
    }
  }
}
```

不需要 API 金鑰。

## 工具（18）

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

## 使用範例

### 「我想查黃國昌委員的基本資料」

> **You:** 幫我查第 11 屆黃國昌委員的資料

**AI 呼叫：**

```
get_legislator(
  term = 11,
  name = "黃國昌",
)
```

**結果：** `SUCCESS` — 黃國昌，男，台灣民眾黨，全國不分區及僑居國外國民。學歷：臺灣大學法律系學士、美國康乃爾大學法學博士。曾任中央研究院法律學研究所研究員。已於 2026/02/01 辭職離職。

---

### 「上禮拜的院會在討論什麼？」

> **You:** 上禮拜院會有開什麼會？討論了哪些事情？

**AI 呼叫：**

```
get_meet(
  meet_id = "院會-11-5-5",
)
```

**結果：** `SUCCESS` — 第 11 屆第 5 會期第 5 次會議，日期：2026-03-27、2026-03-31、2026-04-07。議程包含：台灣民眾黨黨團提案要求行政院核准新興民生計畫預算 718 億元，以及對行政院院長施政方針繼續質詢。出席委員共 113 人。

---

### 「查一下這個議案的內容」

> **You:** 幫我查議案編號 202110200590000 的詳細內容

**AI 呼叫：**

```
get_bill(
  bill_no = "202110200590000",
)
```

**結果：** `SUCCESS` — 「衛生福利部組織法第二條、第五條及第八條條文修正草案」，提案委員沈發惠等 18 人。提案日期 2026-03-27，目前狀態：排入院會。案由：因應超高齡社會長照需求、少子女化兒少保護，及全民健保政策權責分工，修正衛福部組織法。

---

### 「這個議案有沒有相關的其他議案？」

> **You:** 議案 202110200590000 有什麼相關議案？

**AI 呼叫：**

```
get_bill_related_bills(
  bill_no = "202110200590000",
)
```

**結果：** `SUCCESS` — 找到相關議案：202110189540000「衛生福利部組織法第二條條文修正草案」，由范雲等 18 人提案（2026-01-30），目前狀態：交付審查。內容聚焦於強化婦女福利業務之專責層級。

---

### 「羅智強委員有什麼質詢紀錄？」

> **You:** 幫我查羅智強在第 11 屆第 1 會期第 1 次會議的質詢

**AI 呼叫：**

```
get_interpellation(
  interpellation_id = "11-1-1-1",
)
```

**結果：** `SUCCESS` — 質詢委員：羅智強，刊登日期 2024-02-16。事由：就文化部發放文化成年禮金政策屢傳遭濫用亂象，未達政策預期效果，向行政院提出質詢。質詢內容涉及文化幣被用於購買非文化類商品（化妝品、日用品、3C）、網路轉賣等問題。

---

### 「蘇巧慧委員是哪個選區的？」

> **You:** 蘇巧慧委員的基本資料，她是哪個黨、哪個選區？

**AI 呼叫：**

```
get_legislator(
  term = 11,
  name = "蘇巧慧",
)
```

**結果：** `SUCCESS` — 蘇巧慧，女，民主進步黨，新北市第 5 選舉區。學歷：美國賓州大學法律碩士、台大法律系司法組。經歷：第九屆、第十屆立法委員，現任第 11 屆第 5 會期內政委員會委員。

---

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
