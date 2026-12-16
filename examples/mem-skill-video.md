# 場景：做影片（mem-skill-video）

**鐵則**：管線唯一真源＝`<影片管線 skill>`＋`<工作樹>/scripts/README.md`（轉檔先讀 README；pipeline 一鍵、品質閘門內建）——本檔記場景框架＋skill 之外的獨立定案。

## 掛載 skills
- 主 SOP：`<影片管線 skill>`（全流程＋坑庫，用前 skill_view 重載）
- 逐字稿：`<TTS 逐字稿 skill>`｜生圖：`<生圖 skill>`｜TTS/SRT：`<語音 skill>`
- 輔助：`<舊線 pipeline>`｜<配圖比對 skills>｜<視覺 captioning skill>｜<動畫 skill>

## 生圖自審（四項全過才進 plan）
- ①主體合段落敘事 ②人臉可有臉＝清晰不扭曲（原尺寸逐張驗）③無亂碼假字 ④風格統一；不符先改 prompt、第 2 次失敗改構圖換 seed。細則＝<生圖 skill>（真源）。

## 生圖執行
- **一關一開（<日期> 用戶定案）**：生圖前 `launchctl unload` <本地生圖引擎> plist（未關＝GPU OOM）、全部完成立即 `load` 恢復——錯誤碼與驗證法＝<影片管線 skill> §5（真源）。
- **整批主路徑＝daemon 切片鏈**（迴圈腳本 2 行/批＋watch 心跳、完成哨兵收尾；<日期> 兩片零干預實證）；補缺/重生＝前景 `<pipeline 腳本> images <行號>`（重生前必 rm 舊檔）；驅動器降備選（依賴 webhook：回 200≠執行、啟動後數分無首圖即殺）——命令細節＝skill §5。

## 成片 QC 鐵則
- 縮圖僅初篩；卡文以輸入源（<emphasis 檔>/<cards 檔>）為準；細節規則＝<影片管線 skill> §8 抽幀 QC（真源在 skill：原尺寸單幀、錨窗中段、服裝年代抽驗）。
- **金句卡呈現時長 ≥10 秒（<日期> 用戶定案，同日由 5s 上修）**：交付前驗各卡 duration ≥10（<本片各卡實錄>全過）；低於＝收窄錨句重錨，勿交付。

## 影片品質紅線（五項）
- 五項全文＝<影片管線 skill>「行為規則 0」（真源）；記憶側一行：破音字逐字把關／人臉清晰不扭曲／風格統一／卡片主題＋烘卡原尺寸驗大字／免責句同源（**同圖重複引用專案：metadata 章節必手改**）。

## 場景規則掛載（<日期> 設立，Harness² 式）
- **`<工作樹>` 已 git init（純本地）**→ AGENTS.md 鏈式掛載生效：cwd 在工作樹下時，`<工作樹>/AGENTS.md`（場景鐵則 7 條：單一真源/daemon/字典/metadata/生圖/<免責>）＋專案夾 `AGENTS.override.md`（片級）自動進上下文。
- 新片專屬紅線寫專案夾 `AGENTS.override.md`；定案修訂先改 `<工作樹>/AGENTS.md` 或 README 真源，不加副本。

## 教訓累積
- 各片交付教訓（卡窗收窄/vision QC/免責模式）→ mem-leaf-video-lessons（葉檔，預留未建）。

## 渲染基座來源
- **從上一片整份複製**——各線現況最新基座查 ledger 尾行指針（<影片管線 skill>/references/projects-ledger.md）；<主題線>主題真源＝<最新基座 ID>，勿用舊基座。

## 逐字稿禁 Markdown（<日期> 定案）
- 來源文檔書面結構一律轉口播語句（真源＝<TTS 逐字稿 skill> 步驟 3）；母片不燒字幕（srt+ass 外掛交付）。

## 烘卡效能
- 本地字體＋`--concurrency=3`＋bundled headless shell；細節坑位＝<影片管線 skill>「<渲染實驗室>」區（真源在 skill，記憶不重複）。
