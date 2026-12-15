# 跨場景執行基建（mem-terminal-ops）

**鐵則**：長命令一律背景三件套（background+notify+heartbeat=180）；3 次失敗直接判因換法，不重試第 4 次。長命令詳細手法→`mem-terminal-ops-background.md`；n8n 生圖→`mem-terminal-ops-n8n.md`；Splash／CodeX／SOP→`mem-terminal-ops-runtime.md`。

## 索引區
- `mem-terminal-ops-background.md`｜背景三件套詳細手法（daemon_run.py／os.fork 繞道）
- `mem-terminal-ops-n8n.md`｜n8n 生圖 webhook 與渲染路徑
- `mem-terminal-ops-runtime.md`｜Splash 開關／CodeX 停啟／SOP 足跡層
