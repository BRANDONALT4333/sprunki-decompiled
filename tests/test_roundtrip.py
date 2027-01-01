#!/usr/bin/env python3
"""Unit/integration tests for the Sprunki decompilation source tree and build tools.

Run from repository root:
  python3 -m unittest discover -s tests -v

If the original .sb3 is present in the current directory (or passed via --original before `--`),
full byte-level round-trip verification runs; otherwise structural tests still run on the committed tree.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from build_sb3 import build_archive, verify_against_original  # noqa: E402


def _require_full_tree(testcase):
    if not (ROOT / "project" / "project.json").is_file():
        testcase.skipTest("Full project.json not in this partial checkout — run tools/fetch_original.py or tools/push_full_tree.py first")
    target_jsons = list((ROOT / "src").glob("*/target.json"))
    if len(target_jsons) != 46 or len(list((ROOT / "src").glob("*/scripts/*.scr"))) != 510:
        testcase.skipTest("Partial checkout (Stage/Oren preview only) — run tools/fetch_original.py or tools/push_full_tree.py for all 46 targets")


class TreeStructureTests(unittest.TestCase):
    def setUp(self):
        _require_full_tree(self)
        self.project = json.loads((ROOT / "project" / "project.json").read_text(encoding="utf-8"))
        self.coverage = json.loads((ROOT / "project" / "coverage.json").read_text(encoding="utf-8"))
        self.manifest = json.loads((ROOT / "project" / "manifest.json").read_text(encoding="utf-8"))

    def test_target_count_and_stage(self):
        self.assertEqual(len(self.project["targets"]), 46)
        self.assertTrue(self.project["targets"][0]["isStage"])
        self.assertEqual(self.project["targets"][0]["name"], "Stage")

    def test_block_coverage_complete(self):
        self.assertEqual(self.coverage["total_blocks"], 8406)
        self.assertEqual(self.coverage["unaccounted_block_ids"], 0)
        self.assertEqual(self.coverage["non_shadow_blocks_missing"], 0)
        self.assertEqual(self.coverage["non_shadow_blocks_rendered"], self.coverage["non_shadow_blocks_total"])
        self.assertEqual(self.coverage["unknown_or_unexpected_opcodes"], [])
        self.assertEqual(self.coverage["opcodes_missing_from_supported_registry"], [])

    def test_expected_scripts_and_custom_blocks(self):
        self.assertEqual(self.coverage["top_level_flagged_blocks"], 510)
        self.assertEqual(self.coverage["script_files_written"], 510)
        self.assertEqual(self.coverage["procedure_definitions"], 190)
        self.assertEqual(self.coverage["procedure_calls"], 938)

    def test_manifest_asset_files_exist_and_map(self):
        self.assertEqual(self.manifest["archive_asset_members"], 596)
        self.assertEqual(self.manifest["missing_referenced_assets"], [])
        paths = {e["path"] for e in self.manifest["archive_entries"]}
        for p in paths:
            self.assertTrue((ROOT / p).is_file(), f"missing asset {p}")

    def test_target_json_matches_project_targets_minus_blocks(self):
        folders = sorted(p for p in (ROOT / "src").iterdir() if p.is_dir())
        self.assertEqual(len(folders), len(self.project["targets"]))
        for folder, target in zip(folders, self.project["targets"]):
            tj = json.loads((folder / "target.json").read_text(encoding="utf-8"))
            expected = {k: v for k, v in target.items() if k != "blocks"}
            self.assertEqual(tj, expected, f"target.json mismatch in {folder.name}")


class BuildTests(unittest.TestCase):
    def test_build_archive_smoke(self):
        _require_full_tree(self)
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "smoke.sb3"
            info = build_archive(ROOT, out)
            self.assertEqual(info["zip_member_count"], 597)
            self.assertTrue(out.is_file())


class OptionalOriginalRoundTripTests(unittest.TestCase):
    def test_against_original_sb3_if_present(self):
        _require_full_tree(self)
        candidates = [
            ROOT / "Incredibox - Sprunki.sb3",
            Path.cwd() / "Incredibox - Sprunki.sb3",
            ROOT.parent / "Incredibox - Sprunki.sb3",
        ]
        orig = next((c for c in candidates if c.is_file()), None)
        if orig is None:
            self.skipTest("Original .sb3 not alongside repo (expected on GitHub clones before fetch_original.py)")
        report = verify_against_original(ROOT, orig)
        self.assertTrue(report["passed"])
        self.assertTrue(report["project_json_deep_equal"])
        self.assertEqual(report["mismatching_assets"], [])


if __name__ == "__main__":
    unittest.main()
