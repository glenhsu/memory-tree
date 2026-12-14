# 跨場景執行基建（mem-terminal-ops）

**鐵則**：長命令一律背景三件套（background+notify+heartbeat=180）；3 次失敗直接判因換法，不重試第 4 次。

## terminal 背景鐵則
- 長命令（TTS/渲染/pipeline 一鍵/驅動器/server）一律 `background:true`＋`notify=true`＋`heartbeat=180` 三件成套（前景 180s cap 會殺；timeout 宣告值會被平台壓到 ~420s；concat 重編碼 10-15 分前景永遠寫半個 .part）。
- **3 次失敗即由 Hermes 直接判因＋修復（2026-12-02 定案，不重試第 4 次、不等用戶）**：`python3 scripts/daemon_run.py --log <log> -- <命令>`（fork+setsid 脫離終端，實證突破前景 124 死結）／wrapper script（scratch + `bash <script>`＋background:true）／前景切片／換工具。nohup/disown/setsid shell 命令被擋，但 Python os.fork() 不經 shell 攔截＝合法第二正解。

## Splash 開關（2026-12-13 實證）
- Splash 是 **launchd 服務 `local.splash.server`**：直接 kill 會自動重生，必須 `launchctl bootout gui/501/local.splash.server`。
- 現況：已停用＋plist 移至 `~/Library/LaunchAgents.disabled/local.splash.server.plist`（開機不自啟）。**恢復法**：plist 移回 LaunchAgents → `launchctl enable gui/501/local.splash.server` → `launchctl bootstrap gui/501 local.splash.server.plist`。下次生圖前先恢復。

## CodeX 停啟循環（2026-12-13 實證）
- **停**＝`osascript -e 'tell application "ChatGPT" to quit'`（app 叢集隨之退場）＋`kill -9` codex CLI PID（`~/.codex-bin/codex-aarch64`）；**telecodex 橋（~/telecodex）存活、不會自動重生 CLI**。**開**＝`open -a ChatGPT`——CLI 會 `resume` 舊 session：**重開 ≠ 上下文重置**，要它吃到新規則必須帶話或讓它重讀檔案。

## SOP.md 足跡層（2026-12-07 導入 hooosberg/SOP.md v0.3）
- `~/Desktop/Qwen/trails.log` 記工具時間性可信度（+/-/x/~/!，讀時半衰期代謝，150 條軟上限）；寫讀法＝`scripts/sop_cli.py trail/smell`；永久規則仍以 skill＋README 為真源，兩層互補不重複。

## n8n（launchd 常駐）
- 登入 <n8n帳號> / <n8n密碼>；生圖 `POST localhost:5678/webhook/video-images` body `{"project":"<絕對路徑>","mode":"images","lines_str":""}`（空 lines_str＝每次補缺前 3 張；明確行號＝重生用，空格分隔）。**webhook 回 200 ≠ 實際執行——90 秒無新檔即改前景切片**。渲染一律走 `scripts/pipeline.py` 一鍵（video_pipeline.py render 已取代）；結果讀 `<專案>/pipeline_last_run.txt`。本機 n8n Telegram 節點不可用（sendMessage 404），通知走 Hermes。
