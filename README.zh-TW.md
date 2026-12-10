# 記憶樹（Memory Tree）

**[English](README.md) | 繁體中文**

**場景導向的 AI 記憶架構＋經驗回饋閉環**——讓 AI 助手的長期記憶像一棵樹一樣生長：越用越專業，而不是所有資訊擠在一個 md 檔裡、每次大海撈針。

## 解決什麼問題

常見的 agent 記憶是單一大檔（如 `MEMORY.md`），每回合全量注入 context。問題：

- 檔案一下就滿，token 預算被記憶吃光
- 所有類別資訊混在一起，找東西靠大海撈針
- 經驗沒有歸位的地方——做完就散失，永遠從零開始

**記憶樹**的答案：索引與內容分層、經驗按場景歸位、每次任務回饋同一條路線。

實際轉換成果（本機記憶第一次樹化）：`MEMORY.md` **13.6KB → 1.9KB（-86%）**，每回合注入成本大幅下降；拆成 10 個檔案後單檔最大 4.3KB、零條目丟失；從此單檔永不超過 3KB 閾值——**亂（場景歸位）、大（閾值拆分）、耗 token（索引注入）三個問題一次解決**。

## 樹的結構

```
樹根（要做什麼＝場景）        ← MEMORY.md 索引，每回合注入
└── 樹枝（這類事怎麼做＝路線）  ← mem-skill-<場景>.md，用到才讀
    ├── 樹葉：一行條目        ← 小經驗／小坑／指針
    ├── 樹葉：葉檔案          ← 完整執行方案（SOP、skill 使用法）
    └── 子樹枝（無限分岔）     ← 規模夠大才分化，深度不設限
```

**路由方向永遠由粗到細**：認樹根 → 順樹枝 → 摘樹葉。
**做完回饋**：新經驗沉澱回同一條路線——下次直接取用，越用越專業。

## 三條形狀約束

1. **樹枝無限分岔**——深度跟著規模走，不預設上限
2. **上下層同一脈承接**——父子語義連貫，路由不斷鏈（斷鏈＝找不到樹葉）
3. **廣度優先、獨特才分岔**——通用條目留上層，真正獨特的才開分支，避免資訊浪費

## 經驗回饋閉環

```
接任務 → 認樹根（查場景索引）
   ↓
執行 → 順樹枝（框架＋掛載 skills＋流程）
   ↓
樹上沒有？→ 冷啟動：先上網找大家的解法 → 執行
   ↓
做完 → 寫回同一條路線（定案＋實證才入樹）
   ↓
下次同類任務 → 直接走更好的路徑 → 越用越聰明
```

- **品質兩級制**：只有【定案】（用戶明示）與【實證】（做過且驗證）才寫進樹葉——未驗證的假設不進樹
- **外部知識內化**：上網查到的解法經過實戰過濾才寫回——樹的成長靠「自己踩坑＋吸收社群」雙引擎
- **閉環即代謝**：skill 有在用就會自動更新，不需另建時效管理

## 快速開始

1. 把 `templates/MEMORY.md.template` 複製為記憶目錄的 `MEMORY.md`，填入你的鐵則
2. 每識別出一個場景，建 `mem-skill-<場景>.md`（模板：`templates/mem-skill-<scene>.md.template`），並在 MEMORY.md 索引區加一行
3. 之後每個任務：查索引 → 讀節點 → 執行 → 做完回饋寫回
4. 檔案超過 ~50 行或 3KB，就往下一層拆（子樹枝），父節點留一行指針
5. 定期檢視：掃超閾、掃「記憶 vs skill 真源」重複、掃過時值、掃死內容

## 設計定案摘要

| 議題 | 定案 |
|---|---|
| 樹葉形態 | 一行條目 或 葉檔案（完整 SOP） |
| 入樹資格 | 【定案】＋【實證】才記錄，【假設】不記 |
| 冷啟動 | 先上網找大家的解法，做完寫回樹葉 |
| 跨樹枝重複 | 不合併，各保語境 |
| 時效管理 | 不需要——閉環即代謝 |
| 檢索 | 純樹路由，不用橫向關聯 |
| 拆分閾值 | 單檔 >~50 行／3KB 再往下拆，層數不設限 |

## 適用環境

為 [Hermes Agent](https://hermes-agent.nousresearch.com/docs) 的記憶機制設計（`MEMORY.md` 每回合注入、子檔案按需 `read_file`、skills 目錄）。核心原則場景無關，可移植到任何「索引注入＋按需載入」的記憶系統——Claude Code 的 CLAUDE.md、Cursor 的 rules、各種 agent framework 的長期記憶檔皆適用。

SKILL.md 為繁中版執行檔（Hermes 環境實證），英文版見 [SKILL.en.md](SKILL.en.md)——可依你的 agent 環境自行調整。

## 關鍵字（讓遇到記憶問題的人找得到）

`agent memory` · `long-term memory` · `persistent memory` · `memory management` · `memory architecture` · `memory tree` · `hierarchical memory` · `memory file too large` · `memory bloat` · `context window` · `context management` · `context engineering` · `token optimization` · `reduce token cost` · `MEMORY.md` · `CLAUDE.md` · `Cursor rules` · `AGENTS.md` · `system prompt` · `AI agent` · `LLM agent` · `coding agent` · `agent skills` · `self-improving agent` · `experience loop` · `feedback loop` · `knowledge base` · `AI 記憶` · `長期記憶` · `上下文管理` · `記憶檔管理` · `記憶分類` · `省 token` · `記憶樹` · `AI 助手記憶`

## License

MIT
