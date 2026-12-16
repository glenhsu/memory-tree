# EXP-YYYYMMDD-<slug>｜經驗紀錄（三層架構・經驗層）

> 樹外紀錄：不進樹狀路由、不進 grep 兜底、不進樹葉索引——只有蒸餾成 SOP 後以 experience_refs 被知識層引用。
> 成敗都記（成敗不入知識樹 ≠ 失敗不記錄）；不複製大量原始輸入與產出。

```
id: EXP-YYYYMMDD-<slug>
date: YYYY-MM-DD
task: <一句話：這次做什麼>
environment: <環境/版本/工具（夠下次重現條件即可）>
approach: <用了什麼方法/路徑/SOP（有就指名）>
result: SUCCESS | FAILURE
failure_mode: <失敗時必填：失效邊界＋避坑條件（下次在什麼條件下會再中）；成功時填「觀察到的失效邊界」或 n/a>
lesson: <一句話教訓——可執行的規則，不是感想>
source: <原始會話/歸檔/檔案引用（session_search 關鍵字或路徑）>
```

寫法三律：
1. **個案資料不留**——輸入值、產出內容、過程敘述全丟；留「條件類型＋判準＋邊界」
2. **失敗是邊界不是故事**——failure_mode 寫「什麼條件下此法失效」，不寫事故經過
3. **等著被引用**——SOP 升遷鏈（maturity＋experience_refs）會回頭指認這裡；沒有 EXP 支撐的 SOP 升不了 VERIFIED_SOP
