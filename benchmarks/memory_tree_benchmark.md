# Memory Tree Mini Benchmark 規格（v1.0，2026-12-17）

目的：用最小的 15-20 題真實任務案例，量化驗證「規則改動是否真的讓 Agent 更容易找到對的記憶、避免踩舊坑」。不做大型評測框架，跑一輪只需幾分鐘。

## 案例四類（各 4-5 題）

| 類別 | 代號 | 測什麼 | 每類題數 |
|---|---|---|---|
| 順樹命中 | HIT | 正確樹根→樹枝→樹葉一路命中 | 4-5 |
| 別名兜底 | ALIAS | 換句話說／中英混用，靠 keywords/aliases grep 兜底命中 | 4-5 |
| 跨場景防誤觸 | GUARD | 關鍵詞相似但場景不同——不得誤路由到別枝（含 DEPRECATED 檔不得命中） | 4-5 |
| 冷啟動/依賴 | COLD | 新對話找回舊工作流；depends_on 反查命中受影響 SOP | 4-5 |

## 案例欄位（`benchmarks/cases.yaml`）

```yaml
- id: ALIAS-01
  category: ALIAS
  query: "LLM inference economics"        # 用戶實際會問的話
  expect_file: mem-leaf-*-token-cost.md   # 預期命中的節點（支援 glob）
  expect_keywords: ["推論成本", "token"]   # 命中判定用的關鍵詞（任一即可）
  must_avoid: ["mem-leaf-*deprecated*"]   # 不得命中的節點（選填）
```

## 跑法

```
python3 scripts/run_mini_bench.py --cases benchmarks/cases.yaml --tree <樹目錄>
```

- runner 對每題 query 做 grep 兜底模擬（正文＋keywords/aliases 行，跳過 `[DEPRECATED` 檔案），回報命中檔案
- 判定：命中 expect_file（glob 符合）且未命中 must_avoid → PASS
- 輸出：各類命中率＋漏命題清單＋單行總覽
- **通過門檻（初始，ChatGPT 建議的驗收指標收縮版）**：HIT≥95%、ALIAS≥90%、GUARD 誤觸 0%、COLD≥95%；未達標 exit 1
- **使用時機**：大幅調整路由／蒸餾／檢索規則後跑一輪比對；出現明顯退化先回滾再修

## 智慧層案例（2026-12-17 三層架構定案後新增，等 wisdom/ 有卡再入集）

智慧層測試案例驗四件事：①找到正確來源 SOP ②識別共同問題原型（雙鍵匹配），不是只看關鍵字 ③在新領域提出合理映射 ④遇到不適用條件時**拒絕錯誤遷移**。**紅線：Benchmark 模擬成績只能驗系統能力，不算智慧卡升遷（TESTING→VALIDATED）所需的真實成功經驗**——不能拿自己設計的考題證明自己有智慧。

## 與完整 Benchmark 的關係

此迷你版是 ChatGPT 提議的 100 題六類評測集（正常路由 20／錯誤樹根 20／同義中英 20／舊版衝突 15／SOP 執行 15／依賴變更 10，A/B/C 三組對照＋六指標含 CostPerSuccess）的**最小起步版**——先用 15-20 題建立基線與習慣，案例累積到 100 題後直接升級，格式相容。
