"""Domain guides (skills/work/references/domains): routing, file shape and the ECC inventory."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

import check_ecc_merge as E
from _harness import SCRIPTS, UltCase

sys.path.insert(0, SCRIPTS)
from ultlib import route as R  # noqa: E402

PLUGIN = Path(SCRIPTS).parent
REFS = PLUGIN / "skills" / "work" / "references"
GUIDES = REFS / "domains"
CASES = PLUGIN / "tests" / "data" / "domains_dev.jsonl"
DEFAULTS = PLUGIN / "shared" / "defaults.md"
TICKED = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.md)`")


def domains() -> list[dict]:
    return [m for m in R.load_modules() if m["kind"] == "domain"]


def decide(task: str) -> dict:
    return R.decide(task, root=None, use_deps=False, lessons_on=False)


class DomainRouting(UltCase):
    def test_every_case_picks_its_domain_and_plain_tasks_pick_none(self):
        cases = [json.loads(x) for x in CASES.read_text(encoding="utf-8").splitlines() if x.strip()]
        for c in cases:
            with self.subTest(task=c["task"]):
                got = decide(c["task"])["domains"]
                self.assertLessEqual(len(got), R.MAX_DOMAINS)
                if c["domains"]:
                    self.assertTrue(set(c["domains"]) <= set(got), got)
                else:
                    self.assertEqual(got, [])
        self.assertEqual({d for c in cases for d in c["domains"]}, {m["id"] for m in domains()},
                         "every domain has at least one case")

    def test_guide_is_added_to_the_route_and_shown(self):
        d = decide("The Django order list page makes 300 queries, fix the N+1")
        self.assertEqual(d["domains"], ["python"])
        self.assertIn("domains/python.md", d["read"])
        self.assertGreater(len(d["read"]), 1, "the route's own guide stays")
        self.assertIn("domain: python", R.format_text(d).splitlines()[0])

    def test_a_field_that_is_not_code_loads_only_its_own_guide(self):
        self.assertEqual(decide("Set the safety stock for our top 50 items")["read"], ["domains/supply-chain.md"])

    def test_small_and_fast_work_loads_no_guide(self):
        self.assertEqual(decide("Rename foo to bar in utils.py")["domains"], [])
        self.assertEqual(decide("fast: Add a pagination helper to the FastAPI items router")["domains"], [])

    def test_project_files_name_the_language_only_when_the_task_does_not(self):
        self.write("go.mod", "module x\n")
        task = "Add a daily summary job that stores its result"
        self.assertEqual(R.decide(task, root=self.root, lessons_on=False)["domains"], ["go"])
        self.assertEqual(R.decide(task + " in Laravel", root=self.root, lessons_on=False)["domains"], ["php-laravel"])
        self.assertEqual(R.decide("Explain how sign-in works", root=self.root, lessons_on=False)["domains"], [])

    def test_unseen_prompts_find_a_guide_or_the_index(self):
        """Prompts written after the keywords and never tuned against: 17/26 direct, 24/26 with the index pointer."""
        rows = [json.loads(x) for x in (CASES.parent / "domains_holdout.jsonl").read_text(encoding="utf-8").splitlines()]
        rows = [r for r in rows if r["domains"]]
        got = [R.decide(r["task"], None, False, False) for r in rows]
        direct = [r["domains"][0] in d["domains"] for r, d in zip(rows, got)]
        either = [ok or "domains/index.md" in R.format_text(d) for ok, d in zip(direct, got)]
        self.assertGreaterEqual(sum(direct), 17)
        self.assertGreaterEqual(sum(either), 24)

    def test_guides_print_on_a_windows_code_page(self):
        env = {**self.env(), "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}
        cp = subprocess.run([sys.executable, self.ULT, "route", "Our Quarkus app blocks the event loop, fix it", "--cat"],
                            cwd=str(self.root), env=env, capture_output=True, timeout=60)
        self.assertEqual(cp.returncode, 0, cp.stderr[-300:])
        self.assertIn("# Java, Spring Boot and Quarkus", cp.stdout.decode("utf-8"))

    def test_a_domain_never_turns_the_security_overlay_off(self):
        d = decide("Add drug interaction alerts and a login role check to the prescription form")
        self.assertIn("healthcare", d["domains"])
        self.assertTrue(d["overlay"])


class DomainGuides(unittest.TestCase):
    def test_registry_and_files_match(self):
        on_disk = {p.stem for p in GUIDES.glob("*.md")} - {"index", "later"}
        self.assertEqual(on_disk, {m["id"] for m in domains()})
        for m in domains():
            self.assertEqual(m["read"], [f"domains/{m['id']}.md"])
        listed = set(re.findall(r"^- `([a-z0-9-]+\.md)`:", (GUIDES / "index.md").read_text(encoding="utf-8"), re.M))
        self.assertEqual(listed, {f"{x}.md" for x in on_disk})

    def test_guides_are_short_and_say_when_to_read_them(self):
        for p in sorted(GUIDES.glob("*.md")):
            text = p.read_text(encoding="utf-8")
            with self.subTest(guide=p.name):
                self.assertLessEqual(len(text.encode()), 5 * 1024)
                self.assertTrue(text.startswith("# "))
                self.assertTrue(text.split("\n")[2].startswith("Read "))

    def test_links_between_guides_resolve(self):
        for p in sorted(GUIDES.glob("*.md")):
            for ref in TICKED.findall(p.read_text(encoding="utf-8")):
                if ref.startswith("../"):
                    with self.subTest(guide=p.name, ref=ref):
                        self.assertTrue((p.parent / ref).resolve().is_file())


class ShortAnswers(unittest.TestCase):
    """The answer style reaches every skill and agent, and never hides a warning."""

    def test_defaults_keep_the_safety_exceptions(self):
        text = DEFAULTS.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Shared defaults"))
        for need in ("ADHD-friendly", "at most 5", "Never cut", "failed or skipped", "cannot be undone"):
            self.assertIn(need, text)

    def test_every_skill_and_agent_points_to_the_style(self):
        files = sorted((PLUGIN / "skills").glob("*/SKILL.md")) + sorted((PLUGIN / "agents").glob("*.md"))
        self.assertGreater(len(files), 25)
        for f in files:
            with self.subTest(file=f"{f.parent.name}/{f.name}"):
                self.assertIn("Answer style:", f.read_text(encoding="utf-8"))


@unittest.skipUnless(E.DOC.is_file(), "docs/ecc-merge.md ships with the repository, not the plugin")
class EccInventory(unittest.TestCase):
    def test_every_source_item_has_one_row(self):
        self.assertEqual(E.check(), [])


if __name__ == "__main__":
    unittest.main()
