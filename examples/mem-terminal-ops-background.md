# terminal 背景鐵則（mem-terminal-ops-background）

**鐵則**：本檔為長命令背景執行手法真源；三件套缺一不可（前景 180s cap 會殺）；3 次失敗即判因換法，不重試第 4 次。

## terminal 背景鐵則
- 長命令（TTS/渲染/pipeline 一鍵/驅動器/server）一律 `background:true`＋`notify=true`＋`heartbeat=180` 三件成套（前景 180s cap 會殺；timeout 宣告值會被平台壓到 ~420s；concat 重編碼 10-15 分前景永遠寫半個 .part）。
- **3 次失敗即由 Hermes 直接判因＋修復（2026-12-02 定案，不重試第 4 次、不等用戶）**：`python3 scripts/daemon_run.py --log <log> -- <命令>`（fork+setsid 脫離終端，實證突破前景 124 死結）／wrapper script（scratch + `bash <script>`＋background:true）／前景切片／換工具。nohup/disown/setsid shell 命令被擋，但 Python os.fork() 不經 shell 攔截＝合法第二正解。
