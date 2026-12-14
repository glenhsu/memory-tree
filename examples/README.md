# examples/ — 一棵真實運作中、已去辨識化的記憶樹
A real, working memory tree, de-identified.

- 19 個檔案＝實際運作的樹：樹根 `MEMORY.md`（鐵則＋場景索引＋守則檔＋資源層）、場景樹枝 `mem-skill-*`、樹葉 `mem-leaf-*`、資源層 `mem-*`、守則檔 `mem-channel-persona.md`
- `<>` 括起的佔位符＝去辨識化替換（頻道名／帳號／ID／路徑／憑證）——結構與規則形狀是原樣，可直接對照抄
- 驗證這棵樹：`python3 scripts/check_memory_tree.py examples/` → PASS

A real 19-file tree: root (iron rules + scene index + rule files + resources), scene branches (`mem-skill-*`), leaves (`mem-leaf-*`), resources, and a persona rule file. `<placeholders>` mark de-identified values (channel name / accounts / IDs / paths / credentials) — the structure and rule shapes are verbatim.
