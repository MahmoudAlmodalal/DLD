#!/usr/bin/env python3
"""Rebuild all 13 lecture HTML files from their content modules."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from render import load, render

missing = []
for n in range(1, 14):
    try:
        name = "l%02d" % n
        lec = load(name)
        out = os.path.join(ROOT, "lecture%02d_summary_met_jumum.html" % n)
        with open(out, "w", encoding="utf-8") as f:
            f.write(render(lec))
        print("L%02d → %s (%d pages, %d Q)" %
              (n, os.path.basename(out), lec["num"] and (1 + len(lec["pages"]) + 3 + 2 + 1),
               len(lec["questions"])))
    except Exception as e:
        missing.append((n, str(e)))
        print("L%02d FAILED: %s" % (n, e))
print("done; failures:", missing)
