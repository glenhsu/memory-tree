# 場景：做影片（mem-skill-video）

**鐵則**：管線唯一真源＝video-project-state skill＋`~/Desktop/Qwen/scripts/README.md`（轉檔先讀 README；pipeline.py 一鍵、品質閘門內建）——本檔記場景框架＋skill 之外的獨立定案。

## 掛載 skills
- 主 SOP：`video-project-state`（全流程＋坑庫，用前 skill_view 重載）
- 逐字稿：`tts-voiceover-script`｜生圖：`local-image-models`｜TTS/SRT：`local-tts`
- 輔助：`slideshow-video`/`icjing-slideshow-pipeline`（舊線）｜`slideshow-content-matching`/`slideshow-image-matching`｜`ollama-vision-captioning`（PIC.json）｜`sulphur-3-animation-pipeline`（動畫 GIF）

## 生圖自審（四項全過才進 plan）
- ①主體合段落敘事 ②人臉可有臉＝清晰不扭曲（原尺寸逐張驗）③無亂碼假字 ④風格統一；不符先改 prompt、第 2 次失敗改構圖換 seed。細則＝local-image-models skill（真源）。

## 生圖執行
- **一關一開（2026-12-13 用戶定案）**：生圖前 `launchctl unload` Splash plist（未關＝GPU OOM）、全部完成立即 `load` 恢復——錯誤碼與驗證法＝video-project-state §5（真源）。
- **整批主路徑＝daemon 切片鏈**（迴圈腳本 2 行/批＋watch 心跳、SLICES_ALL_DONE 收尾；20261213 兩片零干預實證）；補缺/重生＝前景 `video_pipeline.py images <行號>`（重生前必 rm 舊檔）；驅動器降備選（依賴 webhook：回 200≠執行、啟動後 5-6 分無首圖即殺）——命令細節＝skill §5。

## 成片 QC 鐵則
- 縮圖僅初篩；卡文以輸入源（emphasis.json/segments_cards.json）為準；細節規則＝video-project-state skill §8 抽幀 QC（真源在 skill：原尺寸單幀、錨窗中段、服裝年代抽驗）。
- **金句卡呈現時長 ≥10 秒（2026-12-13 用戶定案，同日由 5s 上修）**：交付前驗 segments_cards.json 各卡 duration ≥10（本片六卡 12.7–40.0s 實錄全過）；低於＝收窄錨句重錨，勿交付。

## 影片品質紅線（五項）
- 五項全文＝video-project-state skill「行為規則 0」（真源）；記憶側一行：破音字逐字把關／人臉清晰不扭曲／風格統一／卡片主題＋烘卡原尺寸驗大字／免責句同源（**同圖重複引用專案：metadata 章節必手改**）。

## 場景規則掛載（2026-12-15 設立，Harness² 式）
- **`~/Desktop/Qwen` 已 git init（純本地）**→ AGENTS.md 鏈式掛載生效：cwd 在 Qwen 樹下時，`Qwen/AGENTS.md`（場景鐵則 7 條：單一真源/daemon/字典/metadata/生圖/華許）＋專案夾 `AGENTS.override.md`（片級）自動進上下文。
- 新片專屬紅線寫專案夾 `AGENTS.override.md`；定案修訂先改 `Qwen/AGENTS.md` 或 README 真源，不加副本。

## 教訓累積
- 各片交付教訓（卡窗收窄/vision QC/免責模式）→ `mem-leaf-video-lessons.md`（葉檔）。

## remotion-app 來源
- **從上一片整份複製**——各線現況最新基座查 ledger 尾行指針（video-project-state/references/projects-ledger.md）；易經線主題真源＝old/20261127_702010，勿用易易#1。

## 逐字稿禁 Markdown（2026-12-01 定案）
- 來源文檔書面結構一律轉口播語句（真源＝tts-voiceover-script skill 步驟 3）；母片不燒字幕（srt+ass 外掛交付）。

## Remotion 烘卡效能
- 本地字體＋`--concurrency=3`＋bundled headless shell；細節坑位＝video-project-state skill「Remotion 實驗室」區（真源在 skill，記憶不重複）。
