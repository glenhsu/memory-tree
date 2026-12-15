# 派工與資料工作流（mem-ai-collab-dispatch）

**鐵則**：本檔為派工與資料工作流真源；查與證分開、執行端預設 agy CLI headless＋heartbeat=180；CodeX 只動 ~/.codex/*、Hermes 只動 ~/.hermes/*＋repo。

## 觸發詞（2026-12-03 定案）
- 「Ch:」問 ChatGPT／「Cl:」Claude／「Ge:」Gemini／「AI:」同問三家彙整——瀏覽器操作細節→`mem-chrome-cdp.md`（Ch: 由 Hermes 親自開 Chrome，不派反重力）。

## 資料工作流兩段式（2026-12-03 定案）
- ①**查資料**＝預設先用「Ch:」問 ChatGPT；②**驗證資料**＝Tavily 等網路查詢核對真偽——查與證分開、不混用；③**執行端**＝預設反重力（agy CLI）執行，Hermes 保留指揮與驗收。

## 派工分工
- 工人＝Antigravity/Codex；工人無權碰閘門與腔調字典；同專案一個工人。**派工主路徑＝agy CLI headless**＋heartbeat=180 心跳監督；**作業區隔（定案）：Hermes 只回顧/寫卡/監督/驗收，執行與自測交工人——不要一條龍**；可重複環節寫成模組化工具。**分工細節／標準工具／腳本庫真源＝README.antigravity.md v1.2 §六＋`~/Desktop/Qwen/scripts/`**。

## 檔案邊界（2026-12-13 用戶定案「你改自己的就好」）
- **CodeX 只動 `~/.codex/*`，Hermes 只動 `~/.hermes/*`＋repo**——對方目錄不追改、不代改（含 memories 與 skills 副本）；跨副本同步＝用戶指示、單方執行。再犯越界 → 升級 sandbox workspace-write 硬邊界。（立案原因：CodeX 同日無授權改寫 Hermes memories，patch 衝突＋設計打架。）
