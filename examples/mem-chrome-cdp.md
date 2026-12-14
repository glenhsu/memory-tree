# 瀏覽器自動化（mem-chrome-cdp）——Ch:/Cl:/Ge: 與網頁操作共用樹枝

**鐵則**：Chrome 獨立實例（預設 profile 帶調試埠會靜默拒絕，必須獨立 user-data-dir）；絕不自動提交 Google 密碼（觸發限流鎖）。

## Chrome 獨立實例（CDP 9222）
- 啟動：`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --remote-debugging-port=9222 --user-data-dir=$HOME/.hermes/cache/chrome-debug --no-first-run`（background:true；terminal `&` 會被拒——用 background 參數）
- 探活：`curl http://127.0.0.1:9222/json/version`
- 頁面跳轉後 CDP execution context 會 stale（evaluate 全炸 Uncaught）——**重連或每輪 fresh WebSocket**（Node 原生 WebSocket 腳本天然避開，實證 hn_night_crew.js）
- **用戶自己的 Chrome 啟動後會佔走 AppKit 單例**（2026-12-13 實證）：除錯實例會被 open 事件搞死（newtab incorrect profile type → 數秒內退出）、直接重啟帶 URL 參數會被轉發給用戶實例後 exit 0 靜默失敗。解法：`open -na "Google Chrome" --args --remote-debugging-port=9222 --user-data-dir=...`（`-n` 強制新實例、**不帶 URL 參數**），頁面用 CDP 開：`curl -X PUT 'http://127.0.0.1:9222/json/new?<url>'`。zsh 下 `--remote-allow-origins=*` 必須加引號（'*'），否則 glob 炸掉整條指令

## Ch:/Cl:/Ge: 網頁版對話（2026-12-03 上線）
- 帳號：<google帳號>（三站同 Google session；登入態存 chrome-debug profile，永久有效）
- 觸發詞：「Ch:」＝ChatGPT（GPT-6）；「Cl:」＝Claude（Sonnet 5.5）；「Ge:」＝Gemini
- 對話循環：cdp_connect → 找 textbox（Claude「Write your prompt to Claude」/ Gemini「請輸入 Gemini 提示詞」）→ cdp_fill → Enter → sleep 30-60s → evaluate 讀 `document.body.innerText`
- SOP 與坑：見 skill `chrome-cdp-pilot`
- Google SSO 過期重登：密碼頁「試試其他方法」→ 手機輕觸「是」（3 位數核對）；macOS 鑰匙串授權不用試貼密碼，直接 AXPress 永遠允許
- Google 密碼：存 `~/.hermes/.env`（GOOGLE_PASS；Telegram 曾留痕，建議日後輪替）

## HN 等推廣站操作
- HN 表單頁 evaluate 前先 take_dom_snapshot（跳轉後 UID 失效要重抓）
- HN 頂欄登入者 selector＝`.pagetop a[href^="user?id="]`（無 .me class）
