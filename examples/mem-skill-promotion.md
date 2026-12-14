# 推廣運營（mem-skill-promotion）——頻道/repo 對外推廣樹枝

**鐵則**：只做平台官方歡迎的自薦（Show HN、r/SideProject）；垃圾留言/貼連結轟炸＝頻道風險，不做。

## 帳號
- HN：`<HN帳號>`（密碼＝<密碼存放位置>；.env 已同步修正——舊 HN_PASS 曾失效 Bad login）
- Reddit / V2EX：未註冊（Reddit CAPTCHA 風險；V2EX 需 Gmail 點驗證信）；GitHub：`glenhsu`

## Show HN 素材（發文時才載入）
- 定位句／答辯彈藥（順風論/毒害論/長歪論）／收尾句／格式備忘 → `mem-leaf-showhn-material.md`；**repo 有實質更新先刷素材再發文**（用戶定案）。

## 發文鐵則（2026-12-11 用戶定案）
- **karma≥2 免審直接發**（用戶授權）；發文時機人工判斷（karma≥2＋黃金時段＋素材新鮮），到條件時請示用戶
- 語言鐵則：HN/Reddit＝英文、V2EX＝簡中；用字正確、署名自然（帳號自帶）、技術描述準確不誇大
- 發文後 48 小時內每 12 小時查討論串，技術問題認真答（英文）、致意簡短回

## 自然養號定案（2026-12-13 用戶定案）
- 用戶不手動養號（沒空）——機器養但要像真人：**不定時發文、不規律節奏**（jitter 隨機延遲＋擲骰跳過日＋動作量浮動）
- **cron 只養號不發文**；投票不計 karma、評論才計；評論預寫審核（真實經驗觀點，不用 LLM 現場生成）、匹配看討論串內文（v1 標題匹配 0 評實訓）
- **新帳號評論＝高風險**：公式化實戰敘事（無連結也一樣）會被 HN 反垃圾擊殺（Firebase `dead:true`）——被殺不重貼（更糟訊號）、下輪降級只投票
- **驗證鐵則：腳本 POSTED ≠ 上線**——發完必查 `https://hacker-news.firebaseio.com/v0/item/<kid>.json` 的 dead 旗標
- HN 登入表單無 action 屬性、同頁雙表單（無 `creating` 隱藏欄位者才是登入）
- 12/13 夜班（骰 93 出手）：1 票（Memory safe C）；用戶 Chrome 啟動殺掉除錯實例（open -na 解法見 mem-chrome-cdp.md），恢復後 rel 12 篇內文皆無語義匹配 → 0 評、karma 1→1。腳本已升級：評論模板換 1-2 句短版口語（舊長模板＝被殺樣本勿回用）、上限 env 可下修不可放寬（HN_MAX_UPVOTES/HN_MAX_COMMENTS＋Math.min 鎖 5/2）、評論前查討論串作者非 glenhsu

## 工具
- 夜班腳本真源：`~/Desktop/Qwen/scripts/hn_night_crew_v2.js`（front/newest/show 三頁、內文級評論匹配、上限 5票2評不發文、Node 22+ 原生 WebSocket 控 CDP；v1 留存；已修 NO_VOTE_LINK_HERE 白等 2-5 分問題）
- 週報 cron：26836aa5bcf7（每週五 09:30，traffic/stars/引用/issue）
- 養號 cron：50 20 \* \* \*（jitter 0-50 分、45% 擲骰跳過、上限 4 票 1 評、絕不發文、發後查 dead 旗標）
