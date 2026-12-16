#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_memory_tree.py — 記憶樹結構與路由驗證器（規範化閘門，變更後必跑）

驗證項：
  A. MEMORY.md 引用的記憶檔都存在（mem-*.md / USER.md）
  B. 樹上每個檔案都被某處引用（零孤兒）——MEMORY.md 或任一 mem-*.md
  C. 樹內所有 mem-*.md / USER.md 相互引用都存在（零斷鏈）
  D. 結構規範：每個 mem-* 檔含「鐵則」標記（三段式第一段）
  E. 命名規範：樹枝 mem-skill-*、樹葉 mem-leaf-*、資源層 mem-*（存量舊名僅 mem-video 允許暫緩）
  F. 拆分閾值：>50 行或 >3.2KB 警告
  G. 陳舊度（2026-12-16）：檔頭 last_verified 超過 90 天 → WARN stale（缺標記不警告，漸進採用）
  I. 跨枝相似度（2026-12-16）：不同場景枝關鍵詞高度重疊 → HINT 評估抽共用 skill（純提示不擋）
  K. 三層健康檢查（2026-12-17）：experiences/EXP-* 格式與引用完整性、maturity/experience_refs 升遷證據鏈、wisdom/WIS-* 狀態與來源連動（W5）——證據完整度檢查，不判語義

exit 0＝全過；exit 1＝有 FAIL。
"""
import datetime
import os
import re
import sys

# 可帶目錄參數驗任意樹（採用者驗自己的樹／驗 examples 副本）；無參數＝本機樹
MEMDIR = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.expanduser("~/.hermes/memories")


def mem_files():
    return sorted(f for f in os.listdir(MEMDIR)
                  if f.endswith(".md") and (f.startswith("mem-") or f in ("USER.md", "MEMORY.md")))


MEM_REF = re.compile(r"(?:mem-[A-Za-z0-9\-]+|USER)\.md")


def section_refs(root_text, header):
    """MEMORY.md 指定段（**標題** 起）引用的檔案集合。"""
    m = re.search(r"\*\*" + header + r"\*\*(.*?)(?:\n§|\n\*\*|\Z)", root_text, re.S)
    return set(MEM_REF.findall(m.group(1))) if m else set()


def read(name):
    with open(os.path.join(MEMDIR, name), encoding="utf-8") as fh:
        return fh.read()


def main():
    fails, warns = [], []
    files = mem_files()
    texts = {f: read(f) for f in files if os.path.getsize(os.path.join(MEMDIR, f)) < 500_000}
    all_text = "\n".join(texts.values())
    mem_ref = re.compile(r"(?:mem-[A-Za-z0-9\-]+|USER)\.md")

    # A. MEMORY.md 引用的記憶檔存在
    root_refs = set(mem_ref.findall(texts.get("MEMORY.md", "")))
    for ref in sorted(root_refs):
        if ref not in files:
            fails.append(f"A 斷鏈：MEMORY.md 引用 {ref} 不存在")

    # B. 零孤兒：每個檔案都被樹上某處引用（自己除外；MEMORY.md/USER.md 本體免查）
    for f in files:
        if f in ("MEMORY.md", "USER.md"):
            continue
        mentioned = any(f in t and t is not texts[f] for t in texts.values())
        if not mentioned:
            fails.append(f"B 孤兒：{f} 未被樹上任何檔案引用")

    # C. 零斷鏈：樹內相互引用都存在
    for f, t in texts.items():
        for ref in set(mem_ref.findall(t)):
            if ref not in files:
                fails.append(f"C 斷鏈：{f} 引用 {ref} 不存在")

    # D. 結構規範：含「鐵則」標記
    for f in files:
        if f == "USER.md":
            continue
        if "鐵則" not in texts[f]:
            fails.append(f"D 結構：{f} 缺「鐵則」段（三段式第一段）")

    # E. 命名規範：場景索引段的樹枝必為 mem-skill-*；守則檔/資源層及家族子檔豁免
    #    家族子檔＝mem-<主題>-<子題>.md（2026-12-15 WSL 樹實戰回饋：資源層拆檔隨父豁免）
    root_text = texts.get("MEMORY.md", "")
    res_files = section_refs(root_text, "資源層")
    rule_files = section_refs(root_text, "守則檔")
    scene_refs = set(mem_ref.findall(root_text)) - res_files - rule_files
    family = set(res_files) | set(rule_files)
    changed = True
    while changed:
        changed = False
        for parent in list(family):
            pt = texts.get(parent)
            if not pt:
                continue
            stem = parent[:-3]  # 去 .md
            for ref in set(mem_ref.findall(pt)):
                if ref in files and ref not in family and ref.startswith(stem + "-"):
                    family.add(ref)
                    changed = True
    for f in files:
        if f in ("MEMORY.md", "USER.md") or f.startswith("mem-leaf-"):
            continue
        if f.startswith("mem-skill-") or f in res_files or f in rule_files or f in family:
            continue
        if f in scene_refs:
            fails.append(f"E 命名：{f} 是場景樹枝應為 mem-skill-<場景>.md")
        else:
            warns.append(f"E 命名：{f} 非 mem-skill-/mem-leaf-/守則檔/資源層成員，確認歸類")

    # F. 拆分閾值（CJK 校準：>50 行或 ~5KB）
    for f, t in texts.items():
        lines = t.count("\n") + 1
        size = os.path.getsize(os.path.join(MEMDIR, f))
        if lines > 50 or size > 5000:
            warns.append(f"F 閾值：{f} {lines} 行/{size}B（>50 行或 ~5KB 應拆）")

    # G. 陳舊度：last_verified 超過 freshness_days（檔內可選覆蓋，預設 90 天）→ WARN stale（待重驗，非已失效；未標記＝漸進採用不警告）
    # DEPRECATED 檔案退出健康監控（不列入 stale／I 相似計算），滿 30 天提示可清理
    today = datetime.date.today()
    deprecated_files = {}
    for f, t in texts.items():
        dm = re.search(r"\[DEPRECATED:([^\]]*)\]", t[:1500])
        if dm:
            deprecated_files[f] = dm.group(1)
            dd = re.search(r"(\d{4}-\d{2}-\d{2})", dm.group(1))
            if dd:
                try:
                    d0 = datetime.date.fromisoformat(dd.group(1))
                    if (today - d0).days > 30:
                        warns.append(f"J 退場：{f} [DEPRECATED] 標記超過 30 天，safe to prune（歷史交版本庫）")
                except ValueError:
                    pass
    for f, t in texts.items():
        if f in ("MEMORY.md", "USER.md") or f in deprecated_files:
            continue
        m = re.search(r"last_verified:\s*(\d{4}-\d{2}-\d{2})", t[:1500])
        if m:
            fd = re.search(r"freshness_days:\s*(\d+)", t[:1500])
            days = int(fd.group(1)) if fd else 90
            try:
                d = datetime.date.fromisoformat(m.group(1))
                if (today - d).days > days:
                    warns.append(f"G 陳舊：{f} last_verified {d}（>{days} 天）stale＝待重驗非已失效——重新驗證後更新標記，或由修訂版取代")
            except ValueError:
                warns.append(f"G 陳舊：{f} last_verified 格式非 YYYY-MM-DD")

    # I. 跨枝相似度：不同場景的枝/葉關鍵詞高度重疊 → HINT 評估抽共用 skill（提示不擋）
    STOP = {"mem", "skill", "skills", "leaf", "read", "file", "files", "md", "txt", "json",
            "py", "git", "github", "http", "https", "com", "www", "the", "and", "json", "yaml",
            "todo", "done", "patch", "copy", "bak", "cache", "hermes", "qwen", "desktop",
            "agents", "override", "template", "templates", "sop"}
    def terms(text):
        toks = set()
        for w in re.findall(r"[A-Za-z0-9_]{3,}", text):
            if w.lower() not in STOP and not re.fullmatch(r"\d+", w):
                toks.add(w.lower())
        for seg in re.findall(r"[\u4e00-\u9fff]{2,}", text):
            toks.update(seg[i:i + 2] for i in range(len(seg) - 1))
        return toks

    def scene_of(name):
        stem = name[:-3] if name.endswith(".md") else name
        rest = stem[len("mem-skill-"):] if stem.startswith("mem-skill-") else \
               stem[len("mem-leaf-"):] if stem.startswith("mem-leaf-") else None
        return rest.split("-")[0] if rest else None

    scenes = {}
    for f in files:
        s = scene_of(f)
        if s and f in texts:
            scenes.setdefault(s, []).append(f)
    names = sorted(scenes)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            # DEPRECATED 檔案退出 I 相似計算
            if any(f in deprecated_files for f in scenes[a] + scenes[b]):
                continue
            # 判讀過的組合跳過：任一側掛 [I-REVIEWED] 且記錄的節點版本（@last_verified 日期）仍一致；版本不符＝重新提示
            reviewed = False
            for f in scenes[a] + scenes[b]:
                for rm in re.finditer(r"\[I-REVIEWED\][^\n]*", texts[f]):
                    if a not in rm.group(0) and b not in rm.group(0):
                        continue
                    stale_rec = False
                    for nm in re.finditer(r"([\w\-\.]+\.md)@(\d{4}-\d{2}-\d{2})", rm.group(0)):
                        rec_date = nm.group(2)
                        cur = re.search(r"last_verified:\s*(\d{4}-\d{2}-\d{2})", texts.get(nm.group(1), "")[:1500])
                        if cur and cur.group(1) != rec_date:
                            stale_rec = True
                    if not stale_rec:
                        reviewed = True
            if reviewed:
                continue
            ta = set().union(*(terms(texts[f]) for f in scenes[a]))
            tb = set().union(*(terms(texts[f]) for f in scenes[b]))
            shared = ta & tb
            if len(shared) >= 10 and len(shared) / min(len(ta), len(tb), 1) > 0.35:
                top = sorted(shared)[:6]
                warns.append(f"I 跨枝相似：「{a}」←→「{b}」共享詞 {len(shared)} 個（{','.join(top)}…）——是做法/模板相同（可抽共用 skill）？還是只是聊同一件事（保留各自語境不合併）？判讀後掛 [I-REVIEWED]＋[EXTRACTED]/[REJECTED]")

    # H. 不重複不變式：≥16 字的相同行跨檔出現（守則應只活在一個層級）
    seen = {}
    for f, t in texts.items():
        for line in t.split("\n"):
            s = line.strip()
            if len(s) >= 16 and not s.startswith("#"):
                seen.setdefault(s, []).append(f)
    for s, fs in sorted(seen.items()):
        if len(fs) > 1:
            warns.append(f"H 跨檔重複：{fs[0]} ←→ {', '.join(fs[1:])}：「{s[:24]}…」守則應一處全文他處指針")

    # K. 三層健康檢查（2026-12-17 交叉定案）：experiences/（經驗層）＋maturity/experience_refs（升遷鏈）＋wisdom/（智慧層 W1-W5）
    #    只查證據完整度與引用存在性，不判斷語義上是否真通用；EXP/WIS 檔放子目錄＝樹外，不參與路由/孤兒/命名檢查
    exp_dir = os.path.join(MEMDIR, "experiences")
    wis_dir = os.path.join(MEMDIR, "wisdom")
    exp_results = {}  # 檔名 -> result (SUCCESS/FAILURE)
    if os.path.isdir(exp_dir):
        for fn in sorted(os.listdir(exp_dir)):
            if not (fn.startswith("EXP-") and fn.endswith(".md")):
                continue
            try:
                with open(os.path.join(exp_dir, fn), encoding="utf-8") as fh:
                    et = fh.read()
            except OSError:
                continue
            if not re.search(r"^id:\s*EXP-", et, re.M):
                warns.append(f"K 經驗層：experiences/{fn} 缺 id: EXP-… 欄位")
            rm = re.search(r"^result:\s*(\S+)", et, re.M)
            if not rm:
                warns.append(f"K 經驗層：experiences/{fn} 缺 result: SUCCESS|FAILURE")
            elif rm.group(1).strip(" *`") not in ("SUCCESS", "FAILURE"):
                warns.append(f"K 經驗層：experiences/{fn} result 應為 SUCCESS|FAILURE（得 {rm.group(1).strip()[:20]}）")
            else:
                exp_results[fn] = rm.group(1).strip(" *`")
            if not re.search(r"^failure_mode:", et, re.M):
                warns.append(f"K 經驗層：experiences/{fn} 缺 failure_mode（失效邊界/避坑條件，成功也寫觀察到的邊界或 n/a）")
    exp_exists = lambda name: os.path.isfile(os.path.join(exp_dir, name))
    for f, t in texts.items():
        m = re.search(r"^experience_refs:(?:\s*\n((?:\s*-\s*.+\n?)+)|\s*(\S+))", t[:3000], re.M)
        refs = []
        if m:
            block = m.group(1) or m.group(2)
            refs = re.findall(r"[\w\-\.]+\.md", block)
        if refs:
            missing = [r for r in refs if not exp_exists(r)]
            if missing:
                warns.append(f"K 升遷鏈：{f} experience_refs 指向不存在的經驗檔：{', '.join(missing)}")
        succ = [r for r in refs if exp_results.get(r) == "SUCCESS"]
        mat = re.search(r"^maturity:\s*(\S+)", t[:3000], re.M)
        mat_v = mat.group(1).strip(" *`") if mat else None
        if mat_v == "VERIFIED_SOP" and len(succ) < 3:
            warns.append(f"K 升遷鏈：{f} maturity=VERIFIED_SOP 但獨立 SUCCESS 經驗僅 {len(succ)} 筆（需 ≥3 筆不同任務；重試不算）")
        elif mat_v == "CANDIDATE" and refs:
            warns.append(f"K 升遷鏈：{f} maturity=CANDIDATE——達 3 筆獨立 SUCCESS 後人工確認才升 VERIFIED_SOP")
    wis_count = 0
    if os.path.isdir(wis_dir):
        for fn in sorted(os.listdir(wis_dir)):
            if not (fn.startswith("WIS-") and fn.endswith(".md")):
                continue
            wis_count += 1
            try:
                with open(os.path.join(wis_dir, fn), encoding="utf-8") as fh:
                    wt = fh.read()
            except OSError:
                continue
            sm = re.search(r"^status:\s*(\S+)", wt, re.M)
            if not sm:
                warns.append(f"K 智慧層：wisdom/{fn} 缺 status: HYPOTHESIS|TESTING|VALIDATED|REJECTED")
            elif sm.group(1).strip(" *`") not in ("HYPOTHESIS", "TESTING", "VALIDATED", "REJECTED"):
                warns.append(f"K 智慧層：wisdom/{fn} status 應為 HYPOTHESIS|TESTING|VALIDATED|REJECTED")
            # W5 連動：來源 SOP 退場/暫停引用 → 智慧卡必須重檢
            for ref in sorted(set(re.findall(r"mem-[A-Za-z0-9\-]+\.md", wt))):
                src = texts.get(ref)
                if src is None:
                    warns.append(f"K 智慧層：wisdom/{fn} 來源 {ref} 不存在於樹上")
                elif ref in deprecated_files or "REVIEW_REQUIRED" in src[:1500]:
                    warns.append(f"W5 重檢：wisdom/{fn} 的來源 {ref} 已退場/暫停引用——高階原則建立在空地基上，重新檢視此卡")

    print(f"記憶樹檢查：{len(files)} 檔")
    for w in warns:
        print("⚠ ", w)
    for x in fails:
        print("✗", x)
    # 健康摘要行（2026-12-17 定案）：單行總覽，不影響 exit code
    stale_n = sum(1 for w in warns if w.startswith("G "))
    dep_n = len(deprecated_files)
    hint_n = sum(1 for w in warns if w.startswith("I "))
    root_bytes = 0
    for _f in files:
        if str(_f).endswith("MEMORY.md"):
            root_bytes = len(texts.get(str(_f), "").encode("utf-8"))
            break
    exp_n = len([x for x in os.listdir(exp_dir) if x.startswith("EXP-") and x.endswith(".md")]) if os.path.isdir(exp_dir) else 0
    print(f"SUMMARY: files={len(files)} | root_bytes={root_bytes} | stale={stale_n} | pending_hint={hint_n} | deprecated={dep_n} | exp={exp_n} | wisdom={wis_count} | warns={len(warns)} | errors={len(fails)}")
    if fails:
        print(f"FAIL：{len(fails)} 項")
        return 1
    print("PASS：路由與結構全綠")
    return 0


if __name__ == "__main__":
    sys.exit(main())
