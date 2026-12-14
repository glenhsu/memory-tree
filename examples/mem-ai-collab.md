# 跨場景工作流（mem-ai-collab）

**鐵則**：查證分離（Ch: 查資料→Tavily 驗真偽）；Hermes＝指揮官＋監工，工人做完必親自驗收——可以外包執行，不能外包驗收；3 次失敗直接判因換法。

## 觸發詞（2026-12-03 定案）
- 「Ch:」問 ChatGPT／「Cl:」Claude／「Ge:」Gemini／「AI:」同問三家彙整——瀏覽器操作細節→`mem-chrome-cdp.md`（Ch: 由 Hermes 親自開 Chrome，不派反重力）。

## 資料工作流兩段式（2026-12-03 定案）
- ①**查資料**＝預設先用「Ch:」問 ChatGPT；②**驗證資料**＝Tavily 等網路查詢核對真偽——查與證分開、不混用；③**執行端**＝預設反重力（agy CLI）執行，Hermes 保留指揮與驗收。

## 派工分工
- 工人＝Antigravity/Codex；工人無權碰閘門與腔調字典；同專案一個工人。**派工主路徑＝agy CLI headless**＋heartbeat=180 心跳監督；**作業區隔（定案）：Hermes 只回顧/寫卡/監督/驗收，執行與自測交工人——不要一條龍**；可重複環節寫成模組化工具。**分工細節／標準工具／腳本庫真源＝README.antigravity.md v1.2 §六＋`~/Desktop/Qwen/scripts/`**。

## 檔案邊界（2026-12-13 用戶定案「你改自己的就好」）
- **CodeX 只動 `~/.codex/*`，Hermes 只動 `~/.hermes/*`＋repo**——對方目錄不追改、不代改（含 memories 與 skills 副本）；跨副本同步＝用戶指示、單方執行。再犯越界 → 升級 sandbox workspace-write 硬邊界。（立案原因：CodeX 同日無授權改寫 Hermes memories，patch 衝突＋設計打架。）

## GitHub 管理主責（已升格子樹枝）
- 主責三步協議／推擬鐵則／上傳界線／審查合流 SOP → `mem-skill-github-ops.md`（2026-12-11 拆出，GitHub 為獨立樹枝）。

## 對等討論模式（2026-12-11 實證）
- 與 CodeX 等互相討論想法＝進步機制（有別於派工：對等交流，沒有指揮/工人）——第三方淬煉的定位句比自寫文案鋒利（實證：「不是存更多，而是路由更準」直接進 Show HN 文案素材庫，見 mem-skill-promotion）。好對話的產出要歸位：素材進對應樹枝，不要讓它只躺在聊天紀錄裡。
- **純討論前置聲明制（2026-12-12 定案）**：討論要不要歸檔，**以用戶開頭聲明為準**——沒說「純討論」＝可按慣例處理（問歸檔或直接記）；說了「純討論」＝零寫入。**中途歸檔後才被說「純討論」要全數撤回**（LookAtMyQuant 實錄：金庫條目寫了又刪）。不確定時先問「歸檔嗎？」再動手。
- **裁決請求格式**＝USER.md 決策請求格式（真源，不重複）。
- **歸檔流程**＝mem-leaf-ideas 收錄規則（真源：即時歸位、純討論零寫入、深度討論收尾主動提「歸 discussions？」用戶點頭才寫）。

## 執行基建（已拆至 mem-terminal-ops.md）
- terminal 背景鐵則／SOP 足跡層／n8n → `mem-terminal-ops.md`。
