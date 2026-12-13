# Digital Logic Design study guides

Thirteen Arabic-first, self-contained HTML guides for Digital Logic Design. They cover number systems, Boolean algebra, logic minimization, combinational circuits and sequential design. Guides include worked examples, a question bank, and options to print with or without the answer key.

## Read the guides

Open [the guide index](index.html) in a web browser, then choose a lecture. The individual HTML files can also be opened locally. Links to companion websites require internet access.

## Rebuild or preview

The checked-in pages are generated from Python content modules in `_build/content/`. To render a separate preview without overwriting the published pages:

```sh
python3 _build/build_all.py --output-dir /tmp/dld-preview
python3 -m unittest discover -s _build -p 'test_*.py' -v
```

Omit `--output-dir` to update the guides in the repository root. A failed render reports a nonzero exit status and leaves the previous version of that guide in place. See [the build notes](_build/README.md) for structure and print checks.
