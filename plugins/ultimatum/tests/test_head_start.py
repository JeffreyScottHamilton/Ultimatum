"""The head-start skill: one daily "Head Start" scheduled task, exact minute, no duplicates."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1] / "skills" / "head-start"


class HeadStartSkill(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        cls.steps = (SKILL_DIR / "steps.md").read_text(encoding="utf-8")
        cls.both = cls.skill + cls.steps

    def test_frontmatter_and_size(self):
        front = re.match(r"---\n(.*?)\n---\n", self.skill, re.S).group(1)
        self.assertIn("name: head-start", front)
        self.assertIn("disable-model-invocation: true", front)
        self.assertLessEqual(len(self.skill.encode()), 1536)
        self.assertLessEqual(len(self.steps.encode()), 16 * 1024)
        self.assertIn("skills/head-start/steps.md", self.skill)

    def test_exact_prompt_name_and_schedule_shape(self):
        self.assertIn('"Reply with only the single word: Ready. Use no tools."', self.steps)
        self.assertIn('"Head Start"', self.steps)
        self.assertIn("CRON_TZ=<zone> <start minute> <start hour, 0-23> * * *", self.steps)
        self.assertIn("CRON_TZ=America/Chicago 30 5 * * *", self.steps)

    def test_defaults_and_math(self):
        self.assertIn("default 10:30 am", self.steps)
        self.assertIn("10:30 resets → 5:30 starts", self.steps)
        self.assertIn("3:15 → 22:15 the day before", self.steps)
        self.assertIn("minus 5 hours, modulo 24", self.steps)

    def test_no_duplicate_and_no_jitter(self):
        for word in ("list_triggers", "update_trigger", "create_trigger", "Never create a second one",
                     "Keep the exact minute", "create_new_session_on_fire`: true", "`connectors`: []"):
            with self.subTest(word=word):
                self.assertIn(word, self.steps)
        self.assertIn("Never shift or jitter the minute", self.skill)

    def test_off_and_status(self):
        self.assertIn("## Pause", self.steps)
        self.assertIn("`enabled: false`", self.steps)
        self.assertIn("## Status", self.steps)
        self.assertIn("next run", self.steps)
        self.assertIn("Change nothing.", self.steps)

    def test_offline_only(self):
        for bad in ("http://", "curl ", "pip install", "npm install"):
            self.assertNotIn(bad, self.both)


def _start(reset_h: int, reset_m: int) -> tuple[int, int]:
    """Reference for the rule the skill states: 5 hours earlier, wrapped, same minute."""
    return (reset_h - 5) % 24, reset_m


class StartTimeRule(unittest.TestCase):
    def test_examples_in_steps_match_the_rule(self):
        self.assertEqual(_start(10, 30), (5, 30))
        self.assertEqual(_start(9, 45), (4, 45))
        self.assertEqual(_start(3, 15), (22, 15))


if __name__ == "__main__":
    unittest.main()
