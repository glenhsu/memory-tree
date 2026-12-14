# 本地 LLM 引擎與語音助理（mem-engines）

**鐵則**：Splash（8001）＝唯一主力（2026-12-10 用戶定案）；引擎比對細節→`local-llm-engines` skill。

## 引擎定案（2026-12-10）
- **Splash（8001）＝唯一主力**（unsloth/Qwen4-35B-A3B-MLX-4bit，機上唯一權重 33GB；Codex 實測 59.1 tok/s、vision 7.1s）。
- oMLX（8000）純備援不常駐（Qwen3.8/GGUF/Inkling 已刪，磁碟 31→98GB；MTP 路線＝3-bit 降級不採用）。
- ollama/MTPLX 預設停止；引擎比對→`local-llm-engines` skill。

## 語音助理
- faster-whisper（zh/small）＋oMLX＋Qwen TTS shim（:8010，D1 克隆模式 1.7B Base＋ref_hsch.wav 台灣腔；instruct 台灣字眼必漂粵語，克隆才穩）。

## Strata/Basalt 生態（2026-12-14 研究，來源：肥猫AIGC 影片+HF repo）
- 新格式鏈：`.strata`（v1.2 主包＋PLE 伴隨檔放系統 RAM）／`.basalt`（NVFP4 單檔全包 PLE+vision+MTP+DFlash2）；引擎＝Plinth GUI／basalt serve（Basalt ≥0.7.1）；模型 repo＝SC117/Qwen4-35B-A3B-abliterated-*（73 萬下載）
- Basalt 硬體紅線：Blackwell sm_120/121 only（RTX 50 系；實測 5070 Ti 上 184 tok/s 含 MTP 投機解碼+DFlash2）；MXFP8 track 未驗證
- Apple Silicon 走不通此路（NVFP4 限 Blackwell；MLX 無 Qwen4 MTP）——同模型我們 Splash MLX-4bit 實測 57-59 tok/s（M5/32GB，2026-12-14 乾淨重測 57.0；此前的 23.7 為 TTFT+系統忙碌污染的錯值）；40/30系/AMD/AS 用 UD-GGUF 或 GSQ-RCO-GGUF
- 開源 repo 上 HF 頁面＝deep-link 帶 tags（strata-v1.2/tensor-transplant/q4-lite）＋README 即方法說明書——查新格式先抓 HF API tags

## Splash 加速 A/B 實測（2026-12-14，M5/32GB）
- **定案：Splash 已內建影片同款技術**——model dir 自帶 `draft/`（incoai/Qwen4-35B-A3B-DFlash2，790MB）＋`target/model-mtp.safetensors`；引擎自動載入 DFlash2，實測 2.2-2.6 tok/cycle（無草稿＝1.0）
- **旗標級已到天花板**：`--recalibrate-ane` 同題組 A/B 中位數 48.5 vs 基準 50.1（雜訊內無效）；ANE 預設已開（只有 --disable-ane）；專家常駐零串流（22/25.7GB）；draft 深度＝架構原生（block_size 8 自適應）無旋鈕
- 基準測速法：固定 5 題組＋引擎自報 log（splash.log「Done · N tok/s · M tok/cycle」），草稿接受度隨內容浮動大（單輪 41-69），必須中位數
- 剩餘未用旗標屬其他軸：--persistent-cache（跨重啟 TTFT）、--kv-format nvfp4（長情境）
- **物理天花板＝記憶體頻寬**：我們 M5 基礎款 50-55 tok/s 屬同級正常；GitHub 同模型 130 tok/s（subashc2023/qwen4-mlx）＝M5 Max＋Q8 GGUF 35GB（32GB 機裝不下）；影片 184＝RTX 5070 Ti
