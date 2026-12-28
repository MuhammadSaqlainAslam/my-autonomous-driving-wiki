import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build


class BuildTestCase(unittest.TestCase):
    def test_wikilinks_ignore_code_and_preserve_aliases(self):
        text = "[[Real Note]] and [[Target|alias]]\n`[[Inline]]`\n```md\n[[Block]]\n```"
        self.assertEqual(build.extract_wikilinks(text), ["Real-Note", "Target"])

    def test_math_is_protected_and_restored(self):
        source = "Inline $a_1$ and display $$b_2 = c_3$$\n```\n$code_4$\n```"
        protected, placeholders = build.protect_math(source)
        self.assertNotIn("$a_1$", protected)
        self.assertIn("$code_4$", protected)
        self.assertEqual(build.restore_math(protected, placeholders), source)

    def test_html_sanitizer_preserves_tables_and_removes_executable_content(self):
        dirty = (
            '<script>alert(1)</script><table><tr><td>NDS</td></tr></table>'
            '<a href="javascript:alert(2)" onclick="alert(3)">bad</a>'
            '<a href="https://arxiv.org/abs/2212.10156">source</a>'
        )
        clean = build.sanitize_html(dirty)
        self.assertNotIn("<script", clean)
        self.assertNotIn("onclick", clean)
        self.assertNotIn("javascript:", clean)
        self.assertIn("<table>", clean)
        self.assertIn('href="https://arxiv.org/abs/2212.10156"', clean)

    def test_note_type_inference_and_explicit_metadata(self):
        self.assertEqual(build.infer_note_type({"arxiv": "2312.00752"}), "paper")
        self.assertEqual(build.infer_note_type({"tags": ["glossary"]}), "concept")
        self.assertEqual(build.infer_note_type({"tags": ["hardware"]}), "reference")
        self.assertEqual(build.infer_note_type({"tags": ["meta"]}), "navigation")
        self.assertEqual(build.infer_note_type({"note_type": "reference", "arxiv": "2312.00752"}), "reference")
        self.assertEqual(build.infer_note_type({"note_type": "dataset"}), "dataset")
        self.assertEqual(build.infer_note_type({"note_type": "benchmark"}), "benchmark")
        self.assertEqual(build.infer_note_type({"note_type": "simulator"}), "simulator")

    def test_readme_statistics_are_generated_from_notes(self):
        readme = (
            "1 paper, reference, and research notes + 1 concept/glossary notes (2 total)\n"
            "with 1 backlinks\nshows ← 1, meaning 1 other notes\n"
            "| Paper | Year | ~Citations | Source |\n"
            "| Paper | 2024 | ~1 | [arXiv:2312.00752](https://arxiv.org/abs/2312.00752) |\n"
            "| Paper | Year | Focus | Source |\n"
            "| Paper | 2024 | Architecture research | [arXiv:2312.00752](https://arxiv.org/abs/2312.00752) |\n"
        )
        notes = [
            {"tags": [], "backlinks": ["a", "b"], "arxiv": "2312.00752", "citation_count": 1234},
            {"tags": ["glossary"], "backlinks": [], "arxiv": "", "citation_count": None},
        ]
        updated = build.render_readme_stats(readme, notes)
        self.assertIn("1 paper, reference, and research notes + 1 concept/glossary notes (2 total)", updated)
        self.assertIn("with 2 backlinks", updated)
        self.assertIn("shows ← 2, meaning 2 other notes", updated)
        self.assertIn("| ~1,234 |", updated)
        self.assertIn("| Architecture research |", updated)

    def test_build_reproduces_committed_notes(self):
        with tempfile.TemporaryDirectory(
            prefix=".test-build-", dir=ROOT, ignore_cleanup_errors=True
        ) as tmp:
            with mock.patch.object(build, "DOCS_DIR", Path(tmp)):
                build.build(update_readme=False)
                fresh = json.loads((Path(tmp) / "notes.json").read_text(encoding="utf-8"))
                meta = json.loads((Path(tmp) / "meta.json").read_text(encoding="utf-8"))

        self.assertEqual(meta["note_count"], len(fresh))
        self.assertEqual(meta["paper_count"], sum(n["note_type"] == "paper" for n in fresh))
        self.assertTrue(meta["wiki_updated"])
        self.assertTrue(meta["citations_updated"] == "" or meta["citations_updated"].startswith("20"))

        committed = json.loads((ROOT / "docs" / "notes.json").read_text(encoding="utf-8"))
        self.assertEqual(fresh, committed)

    def test_results_validation_drops_malformed_entries(self):
        valid = {
            "benchmark": "nuScenes", "split": "val", "metric": "NDS", "value": "0.569",
            "direction": "higher", "protocol": "offline", "evidence": "UniAD 0.569",
            "source": "CVPR 2023, Table 1", "review_status": "verified",
        }
        raw = [
            valid,
            {"benchmark": "nuScenes", "metric": "mAP", "value": "n/a"},
            {"metric": "L2", "value": 1.0},
            {"benchmark": "nuScenes", "metric": "L2", "value": 1.0, "direction": "smaller"},
            "bad",
            {**valid, "value": float("nan")},
            {**valid, "evidence": ""},
        ]
        rows, warnings = build.normalize_results(raw, "X")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["value"], 0.569)
        self.assertEqual(rows[0]["direction"], "higher")
        self.assertEqual(rows[0]["unit"], "ratio")
        self.assertEqual(len(warnings), 6)
        self.assertEqual(build.normalize_results(None, "X"), ([], []))


class ResultsExtractorTestCase(unittest.TestCase):
    PAPER = "Table 1 reports NDS on the nuScenes val set. Our method reaches an NDS of 56.9. Baseline A reaches 60.1. Table 2 reports mAP on the nuScenes val set. Our method mAP is 56.9%."

    def candidate(self, **changes):
        row = {
            "benchmark": "nuScenes", "split": "val", "metric": "NDS", "value_text": "56.9",
            "direction": "higher", "protocol": "offline", "unit": "ratio",
            "evidence": "Our method reaches an NDS of 56.9.",
            "context_evidence": "Table 1 reports NDS on the nuScenes val set.",
        }
        row.update(changes)
        return row

    def test_only_own_quoted_numbers_with_context_survive(self):
        import results_extractor as rx
        good = self.candidate()
        invented = self.candidate(value_text="60.1", evidence="Our method reaches an NDS of 60.1.")
        wrong_quote = self.candidate(evidence="Our method reaches an NDS of 56.9 on Waymo.")
        baseline = self.candidate(value_text="60.1", evidence="Baseline A reaches 60.1.")
        kept, rejected = rx.verify_candidates([good, invented, wrong_quote, baseline], self.PAPER)
        self.assertEqual([r["value"] for r in kept], [56.9])
        self.assertEqual(len(rejected), 3)

    def test_percentages_become_ratios(self):
        import results_extractor as rx
        row = self.candidate(metric="mAP", value_text="56.9%", evidence="Our method mAP is 56.9%.")
        row["context_evidence"] = "Table 1 reports NDS on the nuScenes val set."
        kept, _ = rx.verify_candidates([row], self.PAPER)
        self.assertEqual(kept, [])  # metric must also be present in the context
        row["context_evidence"] = "Table 2 reports mAP on the nuScenes val set."
        kept, _ = rx.verify_candidates([row], self.PAPER)
        self.assertEqual(kept[0]["value"], 0.569)
        self.assertEqual(kept[0]["unit"], "ratio")

    def test_write_results_inserts_frontmatter_once(self):
        import results_extractor as rx
        rows = [{"benchmark": "nuScenes", "split": "val", "metric": "L2", "value": 1.03,
                 "direction": "lower", "protocol": "open-loop", "backbone": "", "source": "x"}]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "N.md"
            p.write_text("---\ntitle: N\n---\nbody\n", encoding="utf-8")
            self.assertTrue(rx.write_results(p, rows))
            self.assertFalse(rx.write_results(p, rows))
            text = p.read_text(encoding="utf-8")
            self.assertIn("eval_protocol: open-loop", text)
            self.assertTrue(text.endswith("---\nbody\n"))
            import yaml
            fm = yaml.safe_load(text.split("---\n")[1])
            self.assertEqual(fm["results"][0]["value"], 1.03)


if __name__ == "__main__":
    unittest.main()
