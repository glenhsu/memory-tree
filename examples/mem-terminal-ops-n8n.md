# n8n 生圖 webhook 與渲染（mem-terminal-ops-n8n）

**鐵則**：本檔為 n8n 生圖 webhook 真源；webhook 回 200 ≠ 實際執行——90 秒無新檔即改前景切片；渲染一律走 scripts/pipeline.py 一鍵。

## n8n（launchd 常駐）
- 登入 <n8n帳號> / <n8n密碼>；生圖 `POST localhost:5678/webhook/video-images` body `{"project":"<絕對路徑>","mode":"images","lines_str":""}`（空 lines_str＝每次補缺前 3 張；明確行號＝重生用，空格分隔）。**webhook 回 200 ≠ 實際執行——90 秒無新檔即改前景切片**。渲染一律走 `scripts/pipeline.py` 一鍵（video_pipeline.py render 已取代）；結果讀 `<專案>/pipeline_last_run.txt`。本機 n8n Telegram 節點不可用（sendMessage 404），通知走 Hermes。
