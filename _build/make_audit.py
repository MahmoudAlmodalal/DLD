#!/usr/bin/env python3
"""Structural audit of every lecture module → _build/audit/coverage.csv."""
import os, sys, csv, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load(n):
    path = os.path.join(HERE, "content", "l%02d.py" % n)
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location("l%02d" % n, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.LECTURE


rows = []
issues = []
for n in range(1, 14):
    lec = load(n)
    if not lec:
        issues.append("L%02d: module missing" % n)
        continue
    qs = lec.get("questions", [])
    cats = {}
    for q in qs:
        cats[q["cat"]] = cats.get(q["cat"], 0) + 1
        if not q.get("sol"):
            issues.append("L%02d Q: missing solution" % n)
    expect = {"MCQ": 4, "TF": 4, "CALC": 4, "ANALYSIS": 3, "DESIGN": 3, "TRAP": 2}
    if cats != expect:
        issues.append("L%02d: question distribution %s" % (n, cats))
    if len(qs) != 20:
        issues.append("L%02d: %d questions" % (n, len(qs)))
    for i, p in enumerate(lec["pages"], 1):
        kinds = [b[0] for b in p["blocks"]]
        rows.append({
            "lecture": n, "page": i,
            "title_ar": p["title_ar"], "title_en": p.get("title_en", ""),
            "blocks": len(kinds),
            "examples": kinds.count("example"),
            "tables": kinds.count("table"),
            "svgs": kinds.count("svg"),
            "drills": kinds.count("drill"),
            "traps": len(p.get("traps", [])),
            "memory": len(p.get("memory", [])),
        })
        if not p.get("traps") or not p.get("memory"):
            issues.append("L%02d p%d: missing callouts" % (n, i))
        if "drill" not in kinds:
            issues.append("L%02d p%d: missing drill" % (n, i))
        if "example" not in kinds and "table" not in kinds:
            issues.append("L%02d p%d: no worked example or table" % (n, i))
    if not lec.get("labjs") or not lec.get("lab", {}).get("controls"):
        issues.append("L%02d: lab incomplete" % n)

os.makedirs(os.path.join(HERE, "audit"), exist_ok=True)
out = os.path.join(HERE, "audit", "coverage.csv")
with open(out, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print("wrote", out, len(rows), "content pages")
print("ISSUES:", len(issues))
for x in issues[:80]:
    print(" -", x)
