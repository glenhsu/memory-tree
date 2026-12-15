# 發布打包清單（publish-checklist）——把 skill 變成可發布 repo，發布時才載入

- ①README 以英文為主體＋頂部語言切換連結（國際觸及），繁中版 `README.zh-TW.md`、簡中版 `README.zh-CN.md`——三檔互鏈（當前語言粗體、其餘可點、絕不自連）
- ②不放 Keywords 堆砌段（spam 嫌疑、觀感扣分）——可發現性由 About 描述＋topics 承擔（GitHub 預設只搜名稱/描述/topics，README 內文要 `in:readme`）
- ③`gh repo edit --add-topic` 補滿主題 tags（發現性＝topics＋README 內文雙層）
- ④執行檔補英文版 `SKILL.en.md`
- ⑤`templates/` 給採用者直接抄＋LICENSE
- ⑥ git 作者未設時 repo 級 `git config user.name/email` 後 `commit --amend --reset-author`
- ⑦ push 後把 repo 同步回本機 skill（runtime 讀的是本地副本，GitHub-only 更新不生效；驗證 `diff -rq`）——CodeX 實證 2026-12-11
- push 報 "could not read Username...Device not configured"＝git 缺憑證：有 `gh` → `gh auth setup-git` 一次修好；無 `gh`（如 WSL）→ token inject-and-clean（remote URL 帶 token → push → 立即還原乾淨 URL）——CodeX 實證 2026-12-11
- ⑧**實樹去辨識化發布（examples/）**：把真實運作的樹發布成範例前必洗料——替換表洗掉頻道名/帳號/信箱/使用者 ID/本機路徑/憑證換 `<佔位符>`；**長字串先換短字串後換**（「XX的逆襲」沒先換會被裸「XX」規則截斷成半洗）；洗後必跑殘留 regex 掃描（email/hex-id/原名/路徑）＋驗證器過閘（`check_memory_tree.py examples/`）才 commit；commit 作者用 noreply 信箱
- ⑨洗料腳本要把替換表寫在檔內而非手工改——手工補換會被腳本重跑覆蓋（實證：手補的佔位符在重跑後回退成原敏感詞）
- examples/ 政策（2026-12-15 用戶定案）：只放 3 個代表檔（樹根／守則檔路由節點／場景樹枝），不做全量鏡像；同步時跑 scrub_memories.py 後只維護這三檔
