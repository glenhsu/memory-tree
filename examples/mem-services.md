# 服務對接與憑證（mem-services）

**鐵則**：憑證值一律不印、不進摘要（[REDACTED]）；真源位置優先於記憶。

## 憑證位置
- TAVILY_API_KEY＋GITHUB_TOKEN 在 ~/.zshrc+~/.profile；NVIDIA_API_KEY 在 ~/.hermes/.env（勿印值）。

## TickTick（2026-12-08 對接完成）
- 用戶 Personal Access Token（tp_ 前綴）存 ~/.hermes/.env 的 TICKTICK_ACCESS_TOKEN（值勿印）；官方 Open API 直連（非 MCP 非 OAuth）；CLI＝~/Desktop/Qwen/scripts/ticktick.py（add/list/done/projects 全測通過）＋ticktick_mit_today.py（今日到期頂層任務推送，台北時區換算已驗）；MIT 清單 projectId=62bb070d22d4ed706882faf2（「0. 重要(MIT) & 專案」）；國際版域 api.ticktick.com。
- **cron <cron-id>**（2026-12-08 用戶定案）：早上 8:30 直推 MIT 清單今日到期頂層任務（只列第一層不展開子項），晚上 17:30（<cron-id-2>）維持提醒不動。

## LINE
- home_channel=<LINE使用者ID>（<使用者名>），hermes send -t line 可送達。

## YouTube
- 頻道「<頻道名>」<YouTube頻道ID>；抓影片清單用 innertube `POST youtube.com/youtubei/v1/browse`（key=AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_11qcW8，params EgZ2aWRlb3PyBgQKAjoA；title 在 lockupViewModel）。

## Muse（Meta 個人 AI agent，muse.ai）（2026-12-09 全鏈完成）
- **分工定位（2026-12-12 用戶定案）**：低風險高重複的生活治理活（收件箱治理/訂閱清理/日曆自動化）交給 Muse——Hermes 不搶這類；Hermes 專注高價值與自建能力線（影片/研究/開發/運營）。
- 登入 <google帳號>（Google OAuth、裝置已記住、**台灣 IP 免代理直接用**）；代理名「Muse」；**Gmail＋Google 日曆已授權連接**（讀信/草稿寄信＋日曆讀寫排程；手機可收通知遠端批准操作）；免費每週額度；手機＝瀏覽器開 muse.ai 即用（台灣 App 商店可能搜不到，日區 ID 可裝）。
- **IG 註冊失敗實錄（2026-12-12）**：CDP 自動化註冊全流程走通（填表/生日選單/驗證碼確認）→提交後直接 suspended（風控偵測）——**社群平台註冊（IG/Reddit）＝手動任務，不再嘗試自動化**；資料與後續見 ~/Desktop/帳密-HN-Reddit-V2EX.txt。
- 日本 IP 激活工具鏈留存備用：~/.hermes/muse_jp.conf＋~/.hermes/muse_jp_wireproxy.conf（wireproxy SOCKS5 127.0.0.1:25344）＋~/bin/wireproxy——平時免開。CDP 操作法＝geo-blocked-service-access skill 的 references/google-oauth-automation.md。憑證明文＝~/Desktop/憑證帳號-Muse-Proton.txt（600，勿印值）。**不連 IG/FB**。
