# examples/ — 一棵真實運作中、已去辨識化的記憶樹
A real, working memory tree, de-identified.

- 28 個檔案＝實際運作的樹（2026-12-15 A/B 優化後）：樹根 `MEMORY.md`（鐵則＋場景索引＋守則檔＋資源層）、場景樹枝 `mem-skill-*`、樹葉 `mem-leaf-*`、資源層 `mem-*`、守則檔 `mem-channel-persona.md`
- **路由節點模式**：高頻檔拆成「純路由節點（鐵則＋索引區）＋子檔（`mem-<主題>-<子題>.md`）」——查詢只讀需要的子檔（實測查詢成本 -20%～-55%）
- `< >` 括起的佔位符＝去辨識化替換（頻道名／帳號／ID／路徑／憑證）——結構與規則形狀是原樣，可直接對照抄
- 驗證這棵樹：`python3 scripts/check_memory_tree.py examples/` → PASS

A real 28-file tree (post A/B optimization): root (iron rules + scene index + rule files + resources), scene branches, leaves, resources, a persona rule file, and route-node families splitting hot files into "pure routing node + sub-files" (query cost -20%~-55% measured). `<placeholders>` mark de-identified values — structure and rule shapes are verbatim.
