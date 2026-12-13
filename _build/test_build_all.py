"""Regression tests for the guide build driver (no generated HTML changed)."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import build_all


class BuildAllTests(unittest.TestCase):
    def test_failed_render_preserves_previous_guide_and_returns_error(self):
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            existing = directory / "lecture01_summary_met_jumum.html"
            existing.write_text("last successful build", encoding="utf-8")

            def render(lecture):
                if lecture == 1:
                    raise ValueError("synthetic render error")
                return f"Guide {lecture}"

            with patch.object(build_all, "load", side_effect=lambda name: int(name[1:])), \
                 patch.object(build_all, "render", side_effect=render), \
                 patch("builtins.print"):
                self.assertEqual(build_all.main(["--output-dir", str(directory)]), 1)

            self.assertEqual(existing.read_text(encoding="utf-8"), "last successful build")
            self.assertEqual(
                (directory / "lecture13_summary_met_jumum.html").read_text(encoding="utf-8"),
                "Guide 13",
            )
            self.assertEqual(len(list(directory.iterdir())), 13)
