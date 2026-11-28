"""ult webmedia: hero plan checks, prompts, path boundary, page checks, and real ffmpeg prep when available."""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from _harness import SCRIPTS, UltCase

sys.path.insert(0, SCRIPTS)
from ultlib import webmedia  # noqa: E402

HAVE_FFMPEG = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
STARTER = Path(__file__).resolve().parents[1] / "data" / "craft" / "web-motion" / "scroll-hero"


def plan(**over):
    p = {"name": "hero", "aspect": "16:9", "look": "Soft morning light, muted teal palette, 35 mm lens, fine grain",
         "frames": [{"id": "a", "prompt": "A closed paper notebook on a pale wooden desk seen from above", "file": "frames/a.png"},
                    {"id": "b", "prompt": "The same notebook open, its pages folding up into a small paper city", "file": "frames/b.png"},
                    {"id": "c", "prompt": "The paper city lit from inside at dusk, tiny windows glowing warmly", "file": "frames/c.png"}],
         "transitions": [{"from": "a", "to": "b", "seconds": 2, "prompt": "Slow push in as the pages rise and fold", "file": "clips/a-b.mp4"},
                         {"from": "b", "to": "c", "seconds": 2, "prompt": "Camera holds while the daylight fades out", "file": "clips/b-c.mp4"}],
         "alt": "A notebook unfolds into a paper city.", "ai_label": True, "people": "none"}
    p.update(over)
    return p


def make_clip(path: Path, src="testsrc2", seconds=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"{src}=s=320x180:r=24", "-t", str(seconds),
                    "-pix_fmt", "yuv420p", str(path)], check=True, timeout=60)


class WebCase(UltCase):
    def put_plan(self, **over):
        p = plan(**over)
        self.write("hero/plan.json", json.dumps(p))
        return p

    def texts(self, r):
        return " ".join(x["text"] for x in json.loads(r.out)["problems"])


class TestPlan(WebCase):
    def test_good_plan_is_clean(self):
        self.put_plan()
        r = self.ult("webmedia", "plan", "hero/plan.json", "--json")
        self.assertEqual(r.code, 0, r.all)
        self.assertEqual(json.loads(r.out)["problems"], [])

    def test_blockers(self):
        p = plan(ai_label=False, people="maybe", aspect="5:4", alt="")
        p["transitions"][1]["to"] = "z"
        p["transitions"][0]["seconds"] = 30
        found = webmedia.check_plan(p, self.root, self.root / "hero")
        blockers = " ".join(m for k, m in found if k == "blocker")
        for want in ("ai_label", "people", "aspect", "alt:", "'z' is not a frame id", "between 2 and 8"):
            self.assertIn(want, blockers)
        self.put_plan(ai_label=False)
        self.assertEqual(self.ult("webmedia", "plan", "hero/plan.json").code, 1)

    def test_decorative_needs_no_alt_and_one_frame_blocks(self):
        found = webmedia.check_plan(plan(alt="", decorative=True), self.root, self.root)
        self.assertFalse([m for k, m in found if k == "blocker"])
        p = plan()
        p["frames"] = p["frames"][:1]
        self.assertIn("at least two", " ".join(m for _, m in webmedia.check_plan(p, self.root, self.root)))

    def test_fixes_for_unchained_short_and_no_look(self):
        p = plan(look="")
        p["transitions"][1]["from"] = "a"
        p["frames"][0]["prompt"] = "desk"
        fixes = " ".join(m for k, m in webmedia.check_plan(p, self.root, self.root) if k == "fix")
        for want in ("the scroll will jump", "prompt is short", "look:"):
            self.assertIn(want, fixes)

    def test_bad_json_exits_2(self):
        self.write("hero/plan.json", "{nope")
        self.assertEqual(self.ult("webmedia", "plan", "hero/plan.json").code, 2)


class TestPrompts(WebCase):
    def test_prompts_name_both_frames_and_the_look(self):
        text = webmedia.prompts(plan())
        self.assertIn("First frame: image a. Last frame: image b. 2 s.", text)
        self.assertIn("No text, no logos, no watermark", text)
        self.assertEqual(text.count("Soft morning light"), 5)

    def test_prompts_out_stays_inside(self):
        self.put_plan()
        r = self.ult("webmedia", "prompts", "hero/plan.json", "--out", "hero/prompts.md")
        self.assertEqual(r.code, 0, r.all)
        self.assertIn("## Clip b -> c", (self.root / "hero/prompts.md").read_text())
        r = self.ult("webmedia", "prompts", "hero/plan.json", "--out", "../x.md")
        self.assertEqual(r.code, 2)


class TestBoundary(WebCase):
    def test_plan_paths_outside_block(self):
        for bad in ("../x.mp4", "/etc/passwd"):
            p = plan()
            p["transitions"][0]["file"] = bad
            self.assertIn("outside the project", " ".join(m for _, m in webmedia.check_plan(p, self.root, self.root)), bad)

    def test_symlink_out_blocks(self):
        outside = self.tmp.parent / (self.tmp.name + "-outside")
        outside.mkdir()
        self.addCleanup(shutil.rmtree, outside, True)
        os.symlink(outside, self.root / "link")
        p = plan()
        p["frames"][0]["file"] = "link/a.png"
        self.assertIn("outside the project", " ".join(m for _, m in webmedia.check_plan(p, self.root, self.root)))

    def test_prep_refuses_output_outside_and_missing_clips(self):
        self.put_plan()
        r = self.ult("webmedia", "prep", "--plan", "hero/plan.json", "--out", "../media")
        self.assertEqual(r.code, 2)
        r = self.ult("webmedia", "prep", "--plan", "hero/plan.json", "--out", "site/media")
        self.assertEqual(r.code, 2)
        self.assertIn("not found", r.out)


class TestHtml(WebCase):
    MAN = {"name": "hero", "ai_label": True}

    def page(self, html):
        p = self.root / "site" / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html)
        return p

    def test_starter_page_is_clean(self):
        shutil.copytree(STARTER, self.root / "site")
        found = webmedia.check_html(self.root / "site" / "index.html", self.root, self.MAN)
        self.assertEqual(found, [])

    def test_bare_video_blocks(self):
        p = self.page('<video src="media/hero.mp4" autoplay loop preload="none"></video>')
        found = webmedia.check_html(p, self.root, self.MAN)
        blockers = " ".join(m for k, m in found if k == "blocker")
        fixes = " ".join(m for k, m in found if k == "fix")
        for want in ("muted", "playsinline", "prefers-reduced-motion"):
            self.assertIn(want, blockers)
        for want in ("poster", "preload", "autoplays and loops", "aria-label", "Save-Data", "AI-generated"):
            self.assertIn(want, fixes)

    def test_no_video_blocks(self):
        found = webmedia.check_html(self.page("<p>hi</p>"), self.root, self.MAN)
        self.assertEqual(found[0][0], "blocker")

    def test_moov_first_reads_box_order(self):
        a = self.root / "a.mp4"
        a.write_bytes((16).to_bytes(4, "big") + b"ftyp" + b"\0" * 8 + (8).to_bytes(4, "big") + b"moov")
        self.assertTrue(webmedia.moov_first(a))
        b = self.root / "b.mp4"
        b.write_bytes((16).to_bytes(4, "big") + b"ftyp" + b"\0" * 8 + (8).to_bytes(4, "big") + b"mdat"
                      + (8).to_bytes(4, "big") + b"moov")
        self.assertFalse(webmedia.moov_first(b))


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
class TestPrep(WebCase):
    def setUp(self):
        super().setUp()
        make_clip(self.root / "hero" / "clips" / "a-b.mp4", "testsrc2")
        make_clip(self.root / "hero" / "clips" / "b-c.mp4", "mandelbrot")
        self.put_plan()

    def test_prep_then_check_clean(self):
        r = self.ult("webmedia", "prep", "--plan", "hero/plan.json", "--out", "site/media", "--width", "320",
                     "--mobile", "160", "--frames", "4", timeout=300)
        self.assertEqual(r.code, 0, r.all)
        man = json.loads((self.root / "site/media/hero.json").read_text())
        self.assertEqual((man["width"], man["gop"]), (320, 1))
        self.assertAlmostEqual(man["duration"], 4.0, delta=0.2)
        self.assertTrue(man["ai_label"])
        for k in ("mp4", "mobile", "poster", "end"):
            self.assertTrue((self.root / "site/media" / man["files"][k]["path"]).is_file(), k)
        self.assertEqual(len(list((self.root / "site/media" / man["frames_dir"]).glob("*.webp"))), 4)
        mp4 = self.root / "site/media" / man["files"]["mp4"]["path"]
        self.assertTrue(webmedia.moov_first(mp4))
        self.assertFalse(webmedia.probe(mp4)["audio"])
        for f in STARTER.iterdir():
            shutil.copy(f, self.root / "site" / f.name)
        r = self.ult("webmedia", "check", "site/media/hero.json", "--html", "site/index.html", "--json", timeout=300)
        self.assertEqual(r.code, 0, r.all)
        self.assertEqual(json.loads(r.out)["problems"], [])

    def test_sparse_keyframes_block(self):
        r = self.ult("webmedia", "prep", "--plan", "hero/plan.json", "--out", "site/media", "--width", "320",
                     "--mobile", "0", "--gop", "96", timeout=300)
        self.assertEqual(r.code, 0, r.all)
        r = self.ult("webmedia", "check", "site/media/hero.json", "--json", timeout=300)
        self.assertEqual(r.code, 1, r.all)
        self.assertIn("scrubbing will jump", self.texts(r))


if __name__ == "__main__":
    unittest.main()
