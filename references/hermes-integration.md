# Hermes 整合細節（hermes-integration）——平台特定＋本機現況，非框架內容

## 核心機制（Hermes 記憶注入）
- **MEMORY.md 每回合全量注入 context**——它的大小直接吃掉每回合 token，所以它只能是索引
- 子檔案不注入，**用到才 read_file**（一次性成本）
- USER.md 同樣每回合注入，同規則管理
- skill 觸發時本體＋指定 references 依需載入（skill_view file_path）

## 本機實際布局（2026-12-11 現況）
- `MEMORY.md`＝樹根索引（鐵則＋場景索引 5 條＋資源層索引 8 檔＋回饋閉環提示，~3KB）
- 場景樹：mem-skill-analysis／mem-skill-coding／mem-skill-secretary／mem-video（＋葉檔 mem-leaf-video-lessons）／mem-promotion
- 資源層：mem-services、mem-ai-collab、mem-chrome-cdp、mem-terminal-ops、mem-tts-pronunciation、mem-engines、mem-vision、mem-channel-persona（USER 子檔）
- 個人檔案命名漸進對齊雙前綴：樹枝 mem-skill-*／樹葉 mem-leaf-*
- 這段是「我家花園」的快照（個人內容）——框架讀者請看 SKILL.md 本體，不要照抄檔名
