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
        self.tree = guide.split("```text\n", 1)[1].split("\n```", 1)[0]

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

    def test_method_tree_uses_existing_approvals_and_shared_attempts(self):
        editions = overview.read_index(EXAMPLE / "5-plan/README.md")
        for edition in editions.values():
            routes = {r["id"]: r for r in edition["routes"]}
            self.assertEqual(edition["focus"], "M3")
            self.assertEqual(edition["current"], "E3")
            self.assertEqual(routes["R1"]["parent"], "I1")
            self.assertEqual(routes["R2"]["parent"], "I1")
            self.assertEqual(routes["M4"]["parent"], "M3")
            self.assertEqual(routes["M4"]["refs"], ["P1", "E1", "E3"])
            self.assertIn("E2", routes["M1"]["refs"])
            self.assertIn("E2", routes["M2"]["refs"])
            self.assertEqual(sum(n["id"] == "E2" for n in edition["nodes"]), 1)

    def test_optional_tree_keeps_original_records_and_escapes_text(self):
        self.index.write_text(self.sample, encoding="utf-8")
        overview.build(self.root)
        before = self.data()["en"]
        self.assertNotIn("routes", before)
        title = "Rate </script><script>alert(1)</script>"
        tree = self.tree.replace("en M3 -->", "en - -->").replace("Average all ten responses", title)
        self.index.write_text(self.sample + "\n\n" + tree, encoding="utf-8")
        overview.build(self.root)
        after = self.data()["en"]
        self.assertEqual(after["focus"], "-")
        self.assertEqual(after["current"], before["current"])
        self.assertEqual(after["nodes"], before["nodes"])
        self.assertEqual(after["routes"][0]["title"], title)
        self.assertNotIn(title, self.page.read_text(encoding="utf-8"))

    def test_route_and_step_titles_can_include_a_middle_dot(self):
        tree = self.tree.replace("Average all ten responses", "A · Mean · All ten").replace(
            "Check one exception", "Check · One exception")
        self.index.write_text(self.sample + "\n" + tree, encoding="utf-8")
        overview.build(self.root)
        route, step = self.data()["en"]["routes"][:2]
        self.assertEqual(route["title"], "A · Mean · All ten")
        self.assertEqual(route["status"], "Ruled out")
        self.assertEqual(step["title"], "Check · One exception")
        self.assertEqual(step["refs"], ["E1"])

    def test_invalid_routes_preserve_last_good_view(self):
        self.index.write_text(self.sample + "\n\n" + self.tree, encoding="utf-8")
        overview.build(self.root)
        before = self.page.read_bytes()
        for old, new in [
            ("en M3 -->", "en M42 -->"), ("en M3 -->", "ja M3 -->"),
            ("R1 · I1", "R1 · P1"), ("R2 · I1", "R1 · I1"),
            ("M1 · R1", "M1 · M1"), ("M1 · R1", "M1 · R3"),
            ("M1 · R1", "M1 · I1"), ("P1, E1", "P1, I1"),
            ("P1, E1", "P1, E77"), ("P1, E1", "E1, E1"),
            ("<!-- /routes -->", ""), ("> Why did", "Why did"),
        ]:
            with self.subTest(change=new):
                self.assertIn(old, self.tree)
                self.index.write_text(self.sample + "\n" + self.tree.replace(old, new), encoding="utf-8")
                with self.assertRaises(ValueError):
                    overview.build(self.root)
                self.assertEqual(self.page.read_bytes(), before)

    def test_tree_translations_must_link_the_same_records(self):
        shutil.copytree(EXAMPLE, self.root, dirs_exist_ok=True)
        translated = (EXAMPLE / "5-plan/README.md").read_text(encoding="utf-8")
        for old, new in [("routes en M3", "routes en M4"), ("M4 · M3", "M4 · R2"),
                         ("P1, E1, E3", "P1, E3")]:
            self.index.write_text(translated.replace(old, new, 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Translations"):
                overview.build(self.root)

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
