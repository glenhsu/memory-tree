# 執行環境操作：Splash／CodeX／SOP 足跡（mem-terminal-ops-runtime）

**鐵則**：Splash 為 launchd 服務（直接 kill 會自動重生，須 bootout）；CodeX 重開 ≠ 上下文重置（要它吃新規則必須帶話或讓它重讀檔案）。

## Splash 開關（2026-12-13 實證）
- Splash 是 **launchd 服務 `local.splash.server`**：直接 kill 會自動重生，必須 `launchctl bootout gui/501/local.splash.server`。
- 現況：已停用＋plist 移至 `~/Library/LaunchAgents.disabled/local.splash.server.plist`（開機不自啟）。**恢復法**：plist 移回 LaunchAgents → `launchctl enable gui/501/local.splash.server` → `launchctl bootstrap gui/501 local.splash.server.plist`。下次生圖前先恢復。

## CodeX 停啟循環（2026-12-13 實證）
- **停**＝`osascript -e 'tell application "ChatGPT" to quit'`（app 叢集隨之退場）＋`kill -9` codex CLI PID（`~/.codex-bin/codex-aarch64`）；**telecodex 橋（~/telecodex）存活、不會自動重生 CLI**。**開**＝`open -a ChatGPT`——CLI 會 `resume` 舊 session：**重開 ≠ 上下文重置**，要它吃到新規則必須帶話或讓它重讀檔案。

## SOP.md 足跡層（2026-12-07 導入 hooosberg/SOP.md v0.3）
- `~/Desktop/Qwen/trails.log` 記工具時間性可信度（+/-/x/~/!，讀時半衰期代謝，150 條軟上限）；寫讀法＝`scripts/sop_cli.py trail/smell`；永久規則仍以 skill＋README 為真源，兩層互補不重複。
