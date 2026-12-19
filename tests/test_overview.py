"""Offline integration checks for the plan index and its local HTML view."""

import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/iterate-research-project"
EXAMPLE = SKILL.parents[1] / "examples/answer-voting"
spec = importlib.util.spec_from_file_location("overview", SKILL / "scripts/build_overview.py")
overview = importlib.util.module_from_spec(spec)
spec.loader.exec_module(overview)


class OverviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = shutil.copytree(overview.TEMPLATE.parents[1], Path(temp.name) / "New project")
        self.index = self.root / "5-plan/README.md"
        self.page = self.root / "5-plan/overview.html"
        guide = (SKILL / "references/research-overview.md").read_text(encoding="utf-8")
        self.sample = guide.split("```markdown\n", 1)[1].split("\n```", 1)[0]

    def data(self):
        script = self.page.read_text(encoding="utf-8").split(overview.SLOT, 1)[1]
        return json.loads(script.split("</script>", 1)[0])

    def test_starter_is_empty_and_portable(self):
        overview.build(self.root, check=True)
        self.assertEqual(self.data()["en"]["nodes"], [])
        self.assertEqual(overview.render(self.index), self.page.read_text(encoding="utf-8"))
        self.page.unlink()
        overview.build(self.root)
        self.assertEqual(self.page.read_bytes(), overview.TEMPLATE.read_bytes())

    def test_example_is_current_in_all_languages(self):
        overview.build(EXAMPLE, check=True)
        editions = overview.read_index(EXAMPLE / "5-plan/README.md")
        self.assertEqual(set(editions), {"en", "ja", "zh-CN"})
        for edition in editions.values():
            records = {n["id"]: n for n in edition["nodes"]}
            self.assertEqual(edition["current"], "E3")
            self.assertEqual(records["P2"]["parents"], ["E1"])
            self.assertEqual(records["E2"]["parents"], ["P2"])
            self.assertEqual(records["P3"]["parents"], ["E2"])
            self.assertEqual(records["E3"]["table"][-1][1], "15 / 20")

    def test_documented_sample_detects_stale_output_without_writing(self):
        self.index.write_text(self.sample, encoding="utf-8")
        before = self.page.read_bytes()
        with self.assertRaisesRegex(ValueError, "stale"):
            overview.build(self.root, check=True)
        self.assertEqual(self.page.read_bytes(), before)
        overview.build(self.root)
        self.assertEqual(self.data()["en"]["current"], "E1")
        self.assertEqual(self.data()["en"]["nodes"][-1]["table"][-1][-1], "300 ms")
        overview.build(self.root, check=True)

    def test_multiple_attempts_can_feed_a_revised_plan(self):
        tail = """
### E2 · Second test
*2026-07-03 · P1 · Checked*
Repeat with a control.
- A new fixture
- Same decision
> Keep both methods?
[Result](progress.md)

### P2 · Revisit the comparison
*2026-07-04 · E1, E2 · Draft*
A new draft only.
- Keep both methods
- Wait for approval
> Approve the next test?
[Draft](plan.md)
"""
        updated = self.sample.replace("en E1 -->", "en P2 -->").replace(
            "<!-- /overview -->", tail + "<!-- /overview -->")
        self.index.write_text(updated, encoding="utf-8")
        overview.build(self.root)
        data = self.data()["en"]
        self.assertEqual(data["current"], "P2")
        self.assertEqual([n["id"] for n in data["nodes"] if n["parents"] == ["P1"]], ["E1", "E2"])
        self.assertEqual(data["nodes"][-1]["parents"], ["E1", "E2"])

    def test_versions_and_purpose_survive_each_translation(self):
        editions = overview.read_index(EXAMPLE / "5-plan/README.md")
        for edition in editions.values():
            labels = {n["id"]: (n["purpose"], n["setting"]) for n in edition["nodes"]
                      if n["id"].startswith("E")}
            self.assertEqual(labels, {"E1": ("Setting", "S1"), "E2": ("Method", "S1"),
                                      "E3": ("Main", "S2")})

    def test_old_and_new_experiments_maintain_their_ids(self):
        for suffix, expected in [("", ("", "")), (" · Setting", ("Setting", "")),
                                 (" · Setting S1/S2", ("Setting", "S1/S2")),
                                 (" · Main S3", ("Main", "S3"))]:
            with self.subTest(suffix=suffix):
                self.index.write_text(self.sample.replace(" · Method S1*", suffix + "*"), encoding="utf-8")
                overview.build(self.root)
                item = self.data()["en"]["nodes"][-1]
                self.assertEqual((item["id"], item["parents"]), ("E1", ["P1"]))
                self.assertEqual((item["purpose"], item["setting"]), expected)
                self.assertEqual(item["status"], "Awaiting review")

    def test_invalid_purposes_and_inconsistent_translations_preserve_page(self):
        before = self.page.read_bytes()
        translated = (EXAMPLE / "5-plan/README.md").read_text(encoding="utf-8")
        variants = [self.sample.replace(" · Method S1*", f" · {label}*")
                    for label in ("Other", "Main S0", "Setting S1/S1", "Method · Main")]
        variants.append(self.sample.replace(" · - · Agreed*", " · - · Agreed · Main*"))
        variants.extend(translated.replace(" · Main S2*", suffix, 1)
                        for suffix in (" · Method S2*", " · Main S3*", "*"))
        for variant in variants:
            self.index.write_text(variant, encoding="utf-8")
            with self.assertRaises(ValueError):
                overview.build(self.root)
            self.assertEqual(self.page.read_bytes(), before)

    def test_invalid_records_leave_the_old_view_intact(self):
        before = self.page.read_bytes()
        for old, new in [
            ("en E1 -->", "en P9 -->"),
            ("### E1 ·", "### P1 ·"),
            ("· P1 ·", "· I1 ·"),
            ("· I1 ·", "· E1 ·"),
            ("(plan.md)", "(unknown.md)"),
            ("(plan.md)", "(https://example.org)"),
            ("(plan.md)", "(../../elsewhere.md)"),
            ("(plan.md)", "(javascript:alert)"),
            ("| --- | --- | --- |", "| --- | --- |"),
        ]:
            with self.subTest(change=new), self.assertRaises(ValueError):
                self.index.write_text(self.sample.replace(old, new), encoding="utf-8")
                overview.build(self.root)
            self.assertEqual(before, self.page.read_bytes())

    def test_no_script_injection_or_overwrite_of_custom_pages(self):
        title = "Can </script><script>alert(1)</script> become markup?"
        self.index.write_text(self.sample.replace("How should we measure typical response time?", title),
                              encoding="utf-8")
        overview.build(self.root)
        self.assertEqual(self.data()["en"]["title"], title)
        self.assertNotIn(title, self.page.read_text(encoding="utf-8"))
        custom = "<h1>My own project page</h1>"
        self.page.write_text(custom, encoding="utf-8")
        with self.assertRaises(ValueError):
            overview.build(self.root)
        self.assertEqual(self.page.read_text(encoding="utf-8"), custom)


if __name__ == "__main__":
    unittest.main()
