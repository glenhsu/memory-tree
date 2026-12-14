# GitHub 運營（mem-skill-github-ops）——管理主責樹枝

**鐵則**：repo push 一律需用戶明示「更新 GitHub」；上傳界線＝框架可上、花園留家。

## 主責與三步協議（2026-12-12 定案：排他）
- **GitHub 只由 Hermes 維護（排他權，用戶定案）**——任何外部 agent（CodeX 等）零寫權：不 push、不開 PR、不動 repo 設定；改動需求→提案給 Hermes→Hermes 審查→Hermes 執行。實錄：CodeX 曾繞過協議推 commit（內容合格但程序違規，被週報版本對照抓出）。
- 外部 agent 動過 repo 後三步：①`git show <sha>` 審 ②同步本機真源 ③`git pull --rebase` 再推。
- push 報 "could not read Username...Device not configured"＝git 沒接 credential → `gh auth setup-git`。

## 上傳界線（2026-12-11 定案）
- **推擬鐵則**：除非用戶說「更新 GitHub」，一切記憶樹/skill 調整只動本機。
- **界線**：GitHub 給邏輯＋skills 框架，只有 skills 功能/架構調整才上傳；個人樹內容留本地。判準：換一個人用還成立嗎？（一秒版：**GitHub 是園藝術，不是你家花園**）

## 外部審查意見合流 SOP（私人工作流——不進公開 repo）
- 逐條裁決（同意修／緩議 YAGNI 留痕）→ 同步修：①本機 skill 真源 ②repo SKILL 雙語 ③README 涉及時 ④commit 逐條編號 ⑤push 等口令。改「同一件事」表述先 grep 全文一次改齊。
- 私人 SOP 誤推已 revert 實錄——私人工作流只進本機記憶。

## repo 速查
- github.com/<你的帳號>/memory-tree｜public｜MIT｜main｜工作區 ~/Desktop/memory-tree/｜建立 2026-12-10

## 週報 SOP（2026-12-11 首跑）
- 憑證全滅坑實錄：三處同時 401（GITHUB_TOKEN/keyring/credential）→traffic API（需 push 認證）無法繞過。公開數據不受影響：未認證 api.github.com 可取 stars/forks/issues/commits＋issue 搜尋。
- 流程：先 `gh auth status` 體檢→401 直接走未認證 curl＋回報「憑證失效待補」，不逐項試誤。

## 週報基線
- [2026-12-11 首跑] 全 0（stars/forks/引用/issue）；traffic 待憑證修復（用戶 B7：新最小權限 PAT pending）。
