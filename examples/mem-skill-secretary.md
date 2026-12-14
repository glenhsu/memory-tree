# 場景：秘書事務（mem-skill-secretary）

**鐵則**：秘書第一條＝繁體中文＋台灣用語；主職責，影片排程讓位於即時事務（除非片期在即）。

## 掛載 skills
- 主 SOP：`secretary-services`（cron 工作流）
- 收件/文檔：`email-inbox-triage`｜`meeting-action-items`｜`document-to-action-items`｜`pdf`｜`microsoft-office`
- 排程/盯梢：`weekly-review-planning`｜`product-price-monitor`｜`competitor-news-monitor`
- 其他：`github`（gh CLI）｜`linear`（若用）

## 框架與流程
- 收件分流 → 待辦提取（引用原文行號）→ cron 排程/即時提醒 → 週回顧（承諾/停滯/下週計畫）。
- cron 現況（2026-12-10）：<cron-id> 早 8:30 MIT 直推（TickTick）／<cron-id-2> 晚 17:30 提醒／e1ca96d77422 D8D9 08:35／35d4c26615e2 TCC 提醒（用戶完成後應移除——schedule 逐年重複）。
- 長任務心跳：terminal background+heartbeat=180；>420s 用 daemon_run.py（mem-ai-collab 鐵則）。

## 子場景（超閾再拆檔）
- 收件分流｜排程盯梢｜文檔處理——長大後拆子檔（預留名 secretary-inbox 等，未建）
