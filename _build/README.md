# DLD study-guide build pipeline

All 13 lecture HTML files are generated from Python content modules in `content/`.

```
python3 build_all.py                 # render all 13 HTML files
python3 make_audit.py                # structural audit → audit/coverage.csv
python3 qa_measure.py <file.html>    # A4 overflow / page fill (CDP, port 9333)
python3 qa_final.py  <file.html>     # functional + student/key PDF QA (CDP, port 9344)
```

## Files
- `style.css` — A4 print-first design system (navy/green MET identity, LTR isolation)
- `engine.js` — quiz grading, navigation, answer-key toggle, two print modes, lab modal
- `assets.py` — deduplicated MET logo + group QR data URIs
- `fonts.py` — embedded WOFF2 subsets (Cairo / Inter / JetBrains Mono) for offline PDF fidelity
- `render.py` — HTML renderer (cover, content pages, 20-question bank, answer key, final sheet)
- `content/l01.py … l13.py` — slide-by-slide Arabic/English lecture content

## Outputs
- `../lectureNN_summary_met_jumum.html` — self-contained, one file per lecture
- Student print: cover + content + question bank ( answers hidden )
- Model-answer print: adds the two detailed key pages and the final memory sheet

Backups of the original HTML files are in `backup/`.
