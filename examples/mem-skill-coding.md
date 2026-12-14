# 場景：寫程式（mem-skill-coding）

**鐵則**：superpowers 管線（brainstorm→plan→TDD→review→finish）；測試先行，沒有先寫測試的代碼就刪。

## 掛載 skills
- 主工作流：`superpowers`（管線總綱＋坑庫）｜`plan`（計畫模式）｜`test-driven-development`｜`systematic-debugging`（bug 四階段：根因→模式→假設→修復驗證）｜`subagent-driven-development`｜`software-development/writing-plans-hermes`
- 依題材：`single-file-web-app`（單檔 HTML 交付物）｜`pyside6-desktop-apps`（macOS GUI）｜`pyinstaller-macos-packaging`（打包 .app）｜`phaser-game-project`/`phaser-game-feel-tdd`/`phaser-mobile-touch-controls`（遊戲）｜`debugging-hermes-tui-commands`（Hermes 自身）｜`github`（gh CLI）

## 框架與流程
- **brainstorm**：一次一問、多選題偏好；2-3 方案帶 trade-offs＋推薦；設計核可才動代碼（HARD GATE）。
- **plan**：任務 2-5 分鐘級（寫測試→看失敗→實作→看過→commit）；存 docs/plans。
- **TDD**：RED-GREEN-REFACTOR；純邏輯系統獨立測試後才整合場景/介面。
- **debugging**：先根因調查後修；修根不修症狀；3 次失敗直接判因換法（terminal 背景鐵則同源）。
- Phaser 坑庫在 superpowers skill 內（worldX/worldY、多觸控、Scene key、dt 慣例…）——用前 skill_view 重載。

## 子場景（超閾再拆檔）
- 遊戲線（Phaser/Vite/TS）｜工具線（Python/scripts 庫＝~/Desktop/Qwen/scripts）｜網頁線——長大後各自拆子檔（預留名 coding-game 等，未建）
