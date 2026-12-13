#!/usr/bin/env python3
"""Rebuild the thirteen study-guide pages without losing earlier output."""
import argparse
from pathlib import Path
import stat
from tempfile import NamedTemporaryFile

from render import load, render


ROOT = Path(__file__).resolve().parents[1]


def write_guide(destination, html):
    """Replace a guide only after the complete new file is ready."""
    temporary = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=destination.parent,
            prefix=f".{destination.name}-", delete=False
        ) as file:
            temporary = Path(file.name)
            file.write(html)
        if destination.exists():
            temporary.chmod(stat.S_IMODE(destination.stat().st_mode))
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT, help="Destination for the 13 guides")
    output_dir = parser.parse_args(argv).output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    failures = []
    for n in range(1, 14):
        destination = output_dir / f"lecture{n:02d}_summary_met_jumum.html"
        try:
            lecture = load(f"l{n:02d}")
            output = render(lecture)
            write_guide(destination, output)
            print(f"L{n:02d} → {destination.name}")
        except Exception as error:
            failures.append(n)
            print(f"L{n:02d} FAILED: {error}")
    print(f"Complete: {13 - len(failures)}/13 guides")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
