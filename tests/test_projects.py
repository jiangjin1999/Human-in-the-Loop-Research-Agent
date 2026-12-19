"""Offline checks for the installed skill, worked examples and navigation."""

import csv
import json
import re
import shutil
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/iterate-research-project"
TEMPLATE = SKILL / "assets/project-template"
EXAMPLE = ROOT / "examples/answer-voting"
PORTFOLIO = ROOT / "examples/llm-reasoning-portfolio"
OVERVIEW = PORTFOLIO / "reasoning-overview"
PROJECTS = PORTFOLIO / "reasoning-project"
PLAN = ("README.md", "plan.md", "progress.md", "milestones.md")


def links(path):
    source = path.read_text(encoding="utf-8")
    if path.suffix == ".md":
        # Fenced examples render as code. Exercise the sample index in test_overview.
        source = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", source, flags=re.DOTALL | re.MULTILINE)
    targets = re.findall(r"\]\(([^)\s]+)\)", source)
    if path.suffix == ".html":
        # Card hrefs come from the dashboard data, which we check against the registry.
        source = re.sub(r"<script\b.*?</script>", "", source, flags=re.DOTALL)
    targets += re.findall(r'(?:href|src)="([^"]+)"', source)
    for target in targets:
        parts = urlsplit(target)
        if not parts.scheme and not parts.netloc:
            dest = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            yield dest, unquote(parts.fragment)


def anchors(path):
    body = path.read_text(encoding="utf-8")
    names = set(re.findall(r'\bid="([^"]+)"', body))
    for heading in re.findall(r"^#+ (.+)$", body, re.MULTILINE):
        names.add(re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-"))
    return names


class ResearchProjects(unittest.TestCase):
    def check_links(self, folder):
        for path in folder.rglob("*"):
            if path.suffix not in (".md", ".html") or ".git" in path.parts:
                continue
            for target, fragment in links(path):
                with self.subTest(source=path, target=target, anchor=fragment):
                    self.assertTrue(target.is_relative_to(folder), "Link leaves the package")
                    self.assertTrue(target.exists(), "Missing destination")
                    if fragment:
                        self.assertIn(fragment, anchors(target))

    def test_local_links_and_section_navigation(self):
        self.check_links(ROOT)

    def test_skills_can_be_installed_separately(self):
        for skill in (SKILL, ROOT / "skills/manage-research-portfolio"):
            with tempfile.TemporaryDirectory() as tmp:
                installed = shutil.copytree(skill, Path(tmp) / skill.name)
                self.check_links(installed)

    def test_template_can_be_copied_without_repository_or_portfolio(self):
        for variant in ("AGENTS.md", "AGENTS.zh-CN.md", "AGENTS.ja.md"):
            with tempfile.TemporaryDirectory() as tmp, self.subTest(instructions=variant):
                project = shutil.copytree(TEMPLATE, Path(tmp) / "My research")
                (project / "AGENTS.md").write_bytes((project / variant).read_bytes())
                for translation in project.glob("AGENTS.*.md"):
                    translation.unlink()
                self.check_links(project)
                self.assertTrue((project / ".gitignore").is_file())
                self.assertEqual(
                    {item.name for item in project.iterdir() if item.is_dir()},
                    {"0-projects", "1-docs", "2-data", "3-paper", "4-skills", "5-plan"},
                )
                self.assertTrue((project / "3-paper/paper-survey/README.md").is_file())
                self.assertFalse((project / "5-plan/reviews").exists())

    def test_every_project_has_one_plan_and_a_nested_survey(self):
        for project in [TEMPLATE, EXAMPLE, *sorted(p for p in PROJECTS.iterdir() if p.is_dir())]:
            with self.subTest(project=project.name):
                instructions = project / "AGENTS.md"
                self.assertEqual(instructions.read_bytes(), (TEMPLATE / "AGENTS.md").read_bytes())
                plan = project / "5-plan"
                destinations = {dest for dest, _ in links(instructions)}
                self.assertIn(project / "3-paper/paper-survey/README.md", destinations)
                for name in PLAN:
                    self.assertIn(plan / name, destinations)
                    self.assertTrue((plan / name).is_file())
                self.assertTrue((project / "3-paper/paper-survey/README.md").exists())
                self.assertFalse((project / "3-Paper_Survey").exists())
                self.assertFalse((project / "_ai/task_plan.md").exists())
                self.assertFalse((project / "_ai/progress.md").exists())

    def test_language_editions_offer_the_same_navigation(self):
        editions = {ROOT / f"README{suffix}.md" for suffix in ("", ".zh-CN", ".ja")}
        for page in editions:
            destinations = {dest for dest, _ in links(page)}
            self.assertLessEqual(editions - {page}, destinations)
            self.assertIn(SKILL / "SKILL.md", destinations)
            self.assertIn(EXAMPLE / "README.md", destinations)
            self.assertIn(EXAMPLE / "5-plan/overview.html", destinations)
            self.assertIn(EXAMPLE / "3-paper/paper-survey/README.md", destinations)
            self.assertIn(EXAMPLE / "5-plan/reviews/2026-07-02__split-vote.md", destinations)
            self.assertIn(TEMPLATE / "5-plan/plan.md", destinations)
            self.assertIn(OVERVIEW / "README.md", destinations)
            menu = [fragment for dest, fragment in links(page) if dest == page]
            self.assertEqual(menu, ["start", "review", "files", "tools", "contribute", "portfolio"])

    def test_small_test_changes_only_vote_order(self):
        pilot = EXAMPLE / "0-projects/2026-07-02__pilot"
        with (pilot / "order-check.csv").open() as source:
            rows = list(csv.DictReader(source))
        self.assertCountEqual([r["case"] for r in rows], ["split", "split", "clear", "clear"])
        for row in rows:
            votes = row["votes"]
            self.assertEqual(len(votes), 5)
            counts = Counter(votes)
            high = max(counts.values())
            first = next(label for label in votes if counts[label] == high)
            self.assertEqual(first, row["earliest"])
            self.assertEqual(first if high >= 3 else "", row["majority"])
        for case in ("clear", "split"):
            a, b = [r for r in rows if r["case"] == case]
            self.assertCountEqual(a["votes"], b["votes"])
            self.assertNotEqual(a["votes"], b["votes"])
            self.assertEqual(a["majority"], b["majority"])
            self.assertEqual(a["earliest"] == b["earliest"], case == "clear")

    def test_pilot_replays_the_approved_revision(self):
        pilot = EXAMPLE / "0-projects/2026-07-02__pilot"
        with (pilot / "answers.csv").open() as source:
            reader = csv.DictReader(source)
            self.assertNotIn("key", reader.fieldnames)
            choices = {}
            for row in reader:
                item = row["id"]
                self.assertNotIn(item, choices)
                votes = [row[f"vote{i}"] for i in range(1, 6)]
                self.assertLessEqual({row["single"], *votes}, {"A", "B", "C"})
                winner, count = Counter(votes).most_common(1)[0]
                choices[item] = row["single"], winner if count >= 3 else None

        self.assertEqual([i for i, (_, vote) in choices.items() if vote is None], ["Q13"])
        with (pilot / "key.csv").open() as source:
            keys = [(r["id"], r["key"]) for r in csv.DictReader(source)]
        self.assertCountEqual(choices.keys(), [i for i, _ in keys])
        cells = Counter()
        for item, key in keys:
            self.assertIn(key, {"A", "B", "C"})
            single, vote = choices[item]
            cells[int(single == key), int(vote == key)] += 1

        with (pilot / "counts.csv").open() as source:
            stored = {(int(a), int(b)): int(n) for a, b, n in list(csv.reader(source))[1:]}
        self.assertEqual(cells, stored)

    def test_pilot_numbers_from_disjoint_cells(self):
        with (EXAMPLE / "0-projects/2026-07-02__pilot/counts.csv").open() as stream:
            rows = [tuple(map(int, row)) for row in list(csv.reader(stream))[1:]]
        self.assertCountEqual([(a, b) for a, b, _ in rows], [(0, 0), (0, 1), (1, 0), (1, 1)])
        self.assertTrue(all(count >= 0 for _, _, count in rows))
        n = sum(count for _, _, count in rows)
        single = sum(a * count for a, _, count in rows)
        vote = sum(b * count for _, b, count in rows)
        gains = sum(count for a, b, count in rows if b > a)
        losses = sum(count for a, b, count in rows if a > b)
        self.assertEqual((n, single, vote, gains, losses), (20, 14, 15, 3, 2))
        self.assertEqual(vote - single, gains - losses)

    def test_registry_and_board_actions_agree(self):
        dashboard = (OVERVIEW / "PROJECT_DASHBOARD.html").read_text()
        registry = (PROJECTS / "README.md").read_text().splitlines()
        for file in PROJECTS.glob("*/PROJECT_BOARD.html"):
            board = json.loads(re.search(r'<script id="BOARD"[^>]*>(.*?)</script>',
                                         file.read_text(), re.DOTALL)[1])
            name = file.parent.name
            self.assertEqual(board["project"], name)
            row, = [line for line in registry if f"]({name}/README.md)" in line]
            action = board["overview"]["next"]
            self.assertEqual(row.split(" | ")[5], action)
            card = re.search(r'slug:"' + re.escape(name) + r'".*?next:"([^"]+)"',
                             dashboard, re.DOTALL)
            self.assertEqual(card[1], action)
            self.assertIn(f'page:"../reasoning-project/{name}/PROJECT_BOARD.html"', dashboard)
            if name != "_PROJECT_TEMPLATE":
                self.assertIn(action, (file.parent / "5-plan/plan.md").read_text())
                public = OVERVIEW / "public-dashboard/projects" / name / "index.html"
                self.assertIn(action, public.read_text())

    def test_public_pages_stay_within_the_reviewed_copy(self):
        public = OVERVIEW / "public-dashboard"
        self.check_links(public)
        for path in public.rglob("*.html"):
            self.assertNotIn("5-plan/reviews/", path.read_text())
            for dest, _ in links(path):
                self.assertEqual(dest.suffix, ".html")


if __name__ == "__main__":
    unittest.main()
