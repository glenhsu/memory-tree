# 視覺與 GUI（mem-vision）

**鐵則**：縮圖僅初篩，任何存疑必原尺寸＋zoom 複驗（vision 誤判率高）。

## 視覺確認優先序
- ①內建 vision_analyze（native fast path 直看；NIM 422 時 fallback nemotron VL＝nvidia/nemotron-3.5-super-vl-120b-a12b）②UI 操作＝native-devtools 截圖＋vision ③codex-vision/oMLX 降為備援。「request format rejected」＝NIM 422 content screening 非真失敗。

## PIC.json（鍵 'id'）
- 描述嚴格 50 字內、繁中、開頭直述核心元素、無開場白引號句號。

## 易經/命理線挑圖
- 讀字幕檔後依主題分桶手動安排（桶：易經古籍書卷、八卦太極道觀、占卜籤錢骰子、古史辨史實、獵弓行旅馬傷、光明太陽明夷、高島易斷）。

## GUI 操作
- `caffeinate -u -t 15~40` 先喚醒（5 秒不夠）；cliclick 座標＝邏輯點（vision 縮圖座標直接用，不可乘 2）；TCC 授權框先點「允許」；雙 Chrome 實例改鍵盤流（Cmd+L→Cmd+C→pbpaste）。
