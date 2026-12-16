#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Memory Tree Mini Benchmark runner（2026-12-17）
用法：python3 run_mini_bench.py --cases benchmarks/cases.yaml --tree <樹目錄>
對每題 query 模擬 grep 兜底（正文＋keywords/aliases 行，跳過 [DEPRECATED 檔案），
比對預期命中與必避節點，輸出各類命中率與單行總覽；未達門檻 exit 1。
"""
import argparse, fnmatch, re, sys, glob, os

CATEGORIES = {"HIT": 0.95, "ALIAS": 0.90, "GUARD": 1.00, "COLD": 0.95}  # GUARD：誤觸 0%＝全對才過


def parse_cases(path):
    cases, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if re.match(r"^\s*-\s*id:", line):
            cur = {"id": line.split("id:", 1)[1].strip()}  # type: dict[str, object]
            cases.append(cur)
        elif cur is not None and ":" in line and not line.lstrip().startswith("#"):
            body = line.lstrip()
            if body.startswith("- "):
                body = body[2:]
            if ":" not in body:
                continue
            k, v = body.split(":", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k in ("query", "expect_file"):
                cur[k] = v
            elif k in ("expect_keywords", "must_avoid"):
                cur[k] = [x.strip(" []\"'") for x in v.split(",") if x.strip(" []\"'")]
    return cases


def node_text(fp):
    try:
        return open(fp, encoding="utf-8").read()
    except Exception:
        return ""


def is_deprecated(t):
    return "[DEPRECATED:" in t[:1500]


def searchable(t):
    return t  # 正文＋檔頭 keywords/aliases 行都在全文內，grep 模擬直接搜全文


def run(cases_path, tree):
    cases = parse_cases(cases_path)
    nodes = {}
    for fp in glob.glob(os.path.join(tree, "mem-*.md")):
        t = node_text(fp)
        if not is_deprecated(t):
            nodes[os.path.basename(fp)] = searchable(t)
    cat_stat = {c: [0, 0] for c in CATEGORIES}
    misses = []
    for c in cases:
        cat = c.get("category", "HIT")
        cat_stat.setdefault(cat, [0, 0])
        cat_stat[cat][1] += 1
        q = c.get("query", "")
        terms = [w for w in re.split(r"[\s,，、]+", q) if w]
        hits = [name for name, t in nodes.items() if all(term.lower() in t.lower() for term in terms)]
        # 補：query 整串也試一次（短語型查詢）
        if not hits:
            hits = [name for name, t in nodes.items() if q.lower() in t.lower()]
        expect = c.get("expect_file", "")
        ok = any(fnmatch.fnmatch(name, expect) for name in hits) if expect else bool(hits)
        avoided = True
        for pat in c.get("must_avoid", []):
            if any(fnmatch.fnmatch(name, pat) for name in hits):
                avoided = False
        passed = ok and avoided
        if passed:
            cat_stat[cat][0] += 1
        else:
            misses.append(f"{c['id']}（{cat}）query=「{q}」 命中={hits[:3]}")
    print(f"Mini Benchmark：{len(cases)} 題，樹 {len(nodes)} 個活躍節點（DEPRECATED 已排除）")
    fail = False
    for cat, (p, n) in cat_stat.items():
        rate = p / n if n else 1.0
        threshold = CATEGORIES.get(cat, 0.90)
        flag = "OK" if rate >= threshold else "LOW"
        if rate < threshold:
            fail = True
        print(f"  {cat}: {p}/{n} = {rate:.0%}（門檻 {threshold:.0%}）{flag}")
    for m in misses:
        print("✗ 漏命:", m)
    total_p = sum(v[0] for v in cat_stat.values())
    total_n = sum(v[1] for v in cat_stat.values())
    print(f"SUMMARY: cases={total_n} | passed={total_p} | rate={total_p/total_n if total_n else 0:.0%} | misses={len(misses)}")
    return 1 if fail else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--tree", required=True)
    a = ap.parse_args()
    sys.exit(run(a.cases, a.tree))


if __name__ == "__main__":
    main()
