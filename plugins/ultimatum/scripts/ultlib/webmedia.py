"""`ult webmedia`: plan generated hero media, then make it ready for a scroll-scrubbed website hero.

  ult webmedia plan PLAN.json                   check a hero plan: frames, transitions, alt text, AI label
  ult webmedia prompts PLAN.json                paste-ready prompts for the image and the transition clips
  ult webmedia prep --plan PLAN.json --out DIR  join the clips, encode for scrubbing, poster, end frame, manifest
  ult webmedia prep CLIP... --out DIR           the same from clips named on the command line
  ult webmedia check DIR/NAME.json [--html F]   sizes, keyframe spacing, faststart, audio; the page's video tag

Generation itself (Google Flow, Veo or any other tool) happens in the user's own account, on their yes:
nothing here calls a network service. Standard library only; prep and check need ffmpeg and ffprobe.
All media paths stay inside the project (--root).
"""
from __future__ import annotations

import json
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from ultlib.video import EditError, _inside, _out_path, _run, _tools, probe

ASPECTS = {"16:9": (16, 9), "9:16": (9, 16), "1:1": (1, 1), "4:3": (4, 3), "21:9": (21, 9)}
NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")
PEOPLE = ("none", "consented")
DEFAULTS = {"max_mb": 8.0, "mobile_mb": 3.0, "poster_kb": 250.0, "scrub_gap": 0.25, "clip_max": 8.0}


def _load_json(path: Path) -> dict:
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise EditError(f"{path}: not found") from None
    except json.JSONDecodeError as e:
        raise EditError(f"{path}: not valid JSON ({e.msg}, line {e.lineno})") from e
    if not isinstance(d, dict):
        raise EditError(f"{path}: expected a JSON object")
    return d


# ---------- plan ----------

def check_plan(plan: dict, root: Path, base: Path, clip_max: float = DEFAULTS["clip_max"]) -> list[tuple[str, str]]:
    """Blockers stop generation; fixes are worth doing first. Missing files are fine until prep."""
    found: list[tuple[str, str]] = []
    add = lambda k, m: found.append((k, m))  # noqa: E731
    name = plan.get("name", "hero")
    if not isinstance(name, str) or not NAME.match(name):
        add("blocker", f"name {name!r}: use lower-case letters, digits and dashes")
    if plan.get("aspect") not in ASPECTS:
        add("blocker", f"aspect {plan.get('aspect')!r}: pick one of {', '.join(ASPECTS)}")
    frames = plan.get("frames")
    if not isinstance(frames, list) or len(frames) < 2:
        add("blocker", "frames: a transition needs at least two key images")
        frames = frames if isinstance(frames, list) else []
    ids = []
    for i, f in enumerate(frames):
        if not isinstance(f, dict) or not isinstance(f.get("id"), str) or not f["id"]:
            add("blocker", f"frames[{i}]: needs an id")
            continue
        if f["id"] in ids:
            add("blocker", f"frame {f['id']}: id used twice")
        ids.append(f["id"])
        if len(str(f.get("prompt", ""))) < 40:
            add("fix", f"frame {f['id']}: the prompt is short; name the subject, setting, light and lens")
        _check_path(f, "file", root, base, add, f"frame {f['id']}")
    trans = plan.get("transitions")
    if not isinstance(trans, list) or not trans:
        add("blocker", "transitions: list at least one clip from one frame to the next")
        trans = []
    prev = None
    for i, t in enumerate(trans):
        label = f"transitions[{i}]"
        if not isinstance(t, dict):
            add("blocker", f"{label}: expected an object")
            continue
        a, b = t.get("from"), t.get("to")
        for end, v in (("from", a), ("to", b)):
            if v not in ids:
                add("blocker", f"{label}: {end} {v!r} is not a frame id")
        if a == b and a is not None:
            add("blocker", f"{label}: from and to are the same frame")
        if prev is not None and a != prev:
            add("fix", f"{label}: starts at {a!r} but the last clip ended at {prev!r}; the scroll will jump")
        prev = b
        secs = t.get("seconds", 8)
        if not isinstance(secs, (int, float)) or not 2 <= secs <= clip_max:
            add("blocker", f"{label}: seconds {secs!r}: keep each clip between 2 and {clip_max:g} s")
        if len(str(t.get("prompt", ""))) < 30:
            add("fix", f"{label}: describe the camera move and what changes between the two frames")
        _check_path(t, "file", root, base, add, label)
    if not str(plan.get("look", "")).strip():
        add("fix", "look: one shared sentence (light, colour, lens, texture) keeps the frames matching")
    if not str(plan.get("alt", "")).strip() and plan.get("decorative") is not True:
        add("blocker", "alt: describe the hero in one sentence, or set decorative: true if the text says it all")
    if plan.get("ai_label") is not True:
        add("blocker", "ai_label: set true; generated media is labelled where the site's users would expect it")
    if plan.get("people") not in PEOPLE:
        add("blocker", "people: say 'none', or 'consented' when a real person agreed to appear")
    total = sum(t.get("seconds", 8) for t in trans if isinstance(t, dict) and isinstance(t.get("seconds", 8), (int, float)))
    if total > 24:
        add("fix", f"{total:g} s of clips: a hero longer than about 24 s gets heavy; cut a transition")
    return found


def _check_path(item: dict, key: str, root: Path, base: Path, add, label: str) -> None:
    if key not in item:
        return
    try:
        _inside(root, base, item[key])
    except EditError as e:
        add("blocker", f"{label}: {e}")


def _print(title: str, found, as_json: bool, extra=None) -> int:
    blockers = sum(1 for k, _ in found if k == "blocker")
    if as_json:
        print(json.dumps(dict(extra or {}, problems=[{"kind": k, "text": m} for k, m in found]), indent=2))
    else:
        print(f"{title}: {blockers} blockers, {len(found) - blockers} fixes")
        for k, m in found:
            print(f"  {k}: {m}")
    return blockers


def cmd_plan(args) -> int:
    root, path = Path(args.root).resolve(), Path(args.plan).resolve()
    try:
        plan = _load_json(path)
    except EditError as e:
        print(f"webmedia plan: {e}")
        return 2
    found = check_plan(plan, root, path.parent)
    n = len(plan.get("transitions") or [])
    return 1 if _print(f"webmedia plan ({n} clips)", found, args.json) else 0


def prompts(plan: dict) -> str:
    look = str(plan.get("look", "")).strip().rstrip(".")
    aspect = plan.get("aspect", "16:9")
    out = [f"# Prompts for {plan.get('name', 'hero')} ({aspect})", "",
           "Generate the images first, pick one of each, then make each clip from its two images.", ""]
    for f in plan.get("frames") or []:
        out += [f"## Image {f.get('id')}  ->  save as {f.get('file', '(set file in the plan)')}", "",
                ". ".join(p for p in (look, str(f.get("prompt", "")).strip().rstrip(".")) if p)
                + f". {aspect} frame. No text, no logos, no watermark.", ""]
    for t in plan.get("transitions") or []:
        out += [f"## Clip {t.get('from')} -> {t.get('to')}  ->  save as {t.get('file', '(set file in the plan)')}", "",
                f"First frame: image {t.get('from')}. Last frame: image {t.get('to')}. {t.get('seconds', 8)} s.",
                ". ".join(p for p in (str(t.get("prompt", "")).strip().rstrip("."), look) if p)
                + ". One continuous shot, no cuts, steady speed, no text, no sound needed.", ""]
    return "\n".join(out)


def cmd_prompts(args) -> int:
    try:
        plan = _load_json(Path(args.plan))
    except EditError as e:
        print(f"webmedia prompts: {e}")
        return 2
    text = prompts(plan)
    if args.out:
        root = Path(args.root).resolve()
        try:
            p = _out_path(root, args.out)
        except EditError as e:
            print(f"webmedia prompts: {e}")
            return 2
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        print(f"webmedia prompts: wrote {args.out}")
    else:
        print(text)
    return 0


# ---------- prep ----------

def _even(n: float) -> int:
    return max(2, int(round(n / 2)) * 2)


def prep(clips: list[Path], out_dir: Path, name: str, width: int, fps: int, gop: int, crf: int,
         mobile: int, frames: int, webm: bool, meta: dict | None = None) -> dict:
    ff, _fp = _tools()
    out_dir.mkdir(parents=True, exist_ok=True)
    first = probe(clips[0])
    if not first.get("width") or not first.get("height"):
        raise EditError(f"{clips[0]}: no video stream")
    height = _even(width * first["height"] / first["width"])
    width = _even(width)
    norm = f"fps={fps},scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,format=yuv420p"
    graph = ";".join(f"[{i}:v]{norm}[v{i}]" for i in range(len(clips)))
    graph += ";" + "".join(f"[v{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0[out]"
    x264 = ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-g", str(gop), "-keyint_min", str(gop),
            "-sc_threshold", "0", "-bf", "0", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an"]
    files: dict = {}
    with tempfile.TemporaryDirectory() as tmp:
        master = Path(tmp) / "master.mp4"
        cmd = [ff, "-v", "error", "-y"]
        for c in clips:
            cmd += ["-i", str(c)]
        _run(cmd + ["-filter_complex", graph, "-map", "[out]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                    "-pix_fmt", "yuv420p", "-an", str(master)])
        mp4 = out_dir / f"{name}.mp4"
        _run([ff, "-v", "error", "-y", "-i", str(master)] + x264 + [str(mp4)])
        files["mp4"] = mp4
        if webm:
            w = out_dir / f"{name}.webm"
            _run([ff, "-v", "error", "-y", "-i", str(master), "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", str(crf + 8),
                  "-g", str(gop), "-keyint_min", str(gop), "-row-mt", "1", "-deadline", "good", "-cpu-used", "4",
                  "-pix_fmt", "yuv420p", "-an", str(w)])
            files["webm"] = w
        if mobile and mobile < width:
            m = out_dir / f"{name}-{mobile}.mp4"
            _run([ff, "-v", "error", "-y", "-i", str(master), "-vf", f"scale={_even(mobile)}:-2"] + x264 + [str(m)])
            files["mobile"] = m
        info = probe(mp4)
        poster, end = out_dir / f"{name}-poster.jpg", out_dir / f"{name}-end.jpg"
        _run([ff, "-v", "error", "-y", "-i", str(master), "-frames:v", "1", "-q:v", "4", str(poster)])
        _run([ff, "-v", "error", "-y", "-sseof", "-0.1", "-i", str(master), "-frames:v", "1", "-update", "1",
              "-q:v", "4", str(end)])
        files["poster"], files["end"] = poster, end
        seq = []
        if frames:
            fdir = out_dir / f"{name}-frames"
            fdir.mkdir(exist_ok=True)
            for old in fdir.glob("*.webp"):
                old.unlink()
            rate = frames / max(info["duration"], 0.1)
            _run([ff, "-v", "error", "-y", "-i", str(master), "-vf", f"fps={rate:.5f}", "-frames:v", str(frames),
                  "-c:v", "libwebp", "-quality", "72", str(fdir / "%04d.webp")])
            seq = sorted(fdir.glob("*.webp"))
    man = {"name": name, "width": width, "height": height, "fps": fps, "gop": gop,
           "duration": round(info["duration"], 3), "files": {}, "frames": [p.name for p in seq]}
    for k, p in files.items():
        man["files"][k] = {"path": p.name, "bytes": p.stat().st_size}
    if seq:
        man["frames_dir"] = seq[0].parent.name
        man["frames_bytes"] = sum(p.stat().st_size for p in seq)
    for k in ("alt", "decorative", "ai_label", "people"):
        if meta and k in meta:
            man[k] = meta[k]
    (out_dir / f"{name}.json").write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")
    return man


def cmd_prep(args) -> int:
    root = Path(args.root).resolve()
    try:
        meta, clips = None, []
        if args.plan:
            pp = Path(args.plan).resolve()
            meta = _load_json(pp)
            blockers = [m for k, m in check_plan(meta, root, pp.parent) if k == "blocker"]
            if blockers:
                print("webmedia prep: fix the plan first (ult webmedia plan)")
                for m in blockers:
                    print(f"  blocker: {m}")
                return 1
            for t in meta["transitions"]:
                if "file" not in t:
                    raise EditError(f"clip {t.get('from')} -> {t.get('to')}: set file in the plan")
                clips.append(_inside(root, pp.parent, t["file"]))
        for c in args.clips:
            clips.append(_inside(root, Path.cwd(), c))
        if not clips:
            raise EditError("name the clips, or pass --plan")
        for c in clips:
            if not c.is_file():
                raise EditError(f"{c}: file not found (generate it first, then save it there)")
        name = args.name or (meta or {}).get("name") or "hero"
        if not NAME.match(name):
            raise EditError(f"name {name!r}: use lower-case letters, digits and dashes")
        out_dir = _out_path(root, args.out)
        man = prep(clips, out_dir, name, args.width, args.fps, args.gop, args.crf, args.mobile, args.frames,
                   args.webm, meta)
    except (EditError, FileNotFoundError) as e:
        print(f"webmedia prep: {e}")
        return 2
    sizes = ", ".join(f"{k} {v['bytes'] / 1e6:.2f} MB" for k, v in man["files"].items())
    print(f"webmedia prep: {len(clips)} clips -> {man['width']}x{man['height']}, {man['duration']:.1f} s, "
          f"keyframe every {man['gop']} frames. {sizes}.")
    print(f"Next: ult webmedia check {Path(args.out) / (name + '.json')} --html <page>")
    return 0


# ---------- check ----------

def keyframe_times(path: Path) -> list[float]:
    _ff, fp = _tools()
    r = _run([fp, "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries",
              "frame=pts_time,best_effort_timestamp_time", "-of", "json", str(path)], timeout=300)
    times = []
    for f in json.loads(r.stdout or "{}").get("frames", []):
        t = f.get("pts_time", f.get("best_effort_timestamp_time"))
        if t not in (None, "N/A"):
            times.append(float(t))
    return sorted(times)


def moov_first(path: Path) -> bool | None:
    """True when the index (moov) comes before the media (mdat), so playback can start before the download ends."""
    with open(path, "rb") as fh:
        pos = 0
        while True:
            head = fh.read(8)
            if len(head) < 8:
                return None
            size, kind = struct.unpack(">I4s", head)
            if size == 1:
                size = struct.unpack(">Q", fh.read(8))[0]
            if kind == b"moov":
                return True
            if kind == b"mdat":
                return False
            if size < 8:
                return None
            pos += size
            fh.seek(pos)


def check_media(man: dict, base: Path, limits: dict) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    add = lambda k, m: found.append((k, m))  # noqa: E731
    files = man.get("files") or {}
    for need in ("mp4", "poster"):
        if need not in files:
            add("blocker", f"no {need} in the manifest; run ult webmedia prep")
    for k, v in files.items():
        p = base / v.get("path", "")
        if not p.is_file():
            add("blocker", f"{k}: {v.get('path')} not found")
            continue
        size = p.stat().st_size
        if k in ("mp4", "webm") and size > limits["max_mb"] * 1e6:
            add("fix", f"{k} is {size / 1e6:.1f} MB (budget {limits['max_mb']:g}); lower --width or raise --crf")
        if k == "mobile" and size > limits["mobile_mb"] * 1e6:
            add("fix", f"mobile file is {size / 1e6:.1f} MB (budget {limits['mobile_mb']:g}); phones pay for it")
        if k in ("poster", "end") and size > limits["poster_kb"] * 1e3:
            add("fix", f"{k} image is {size / 1e3:.0f} KB (budget {limits['poster_kb']:g}); it is the first paint")
        if k in ("mp4", "mobile", "webm"):
            info = probe(p)
            if info["audio"]:
                add("fix", f"{k} has a sound track; a muted hero should not carry one (prep strips it)")
            times = keyframe_times(p)
            ends = times + [info["duration"]]
            gap = max((b - a for a, b in zip(ends, ends[1:])), default=info["duration"])
            if gap > max(1.0, limits["scrub_gap"] * 4):
                add("blocker", f"{k}: keyframes {gap:.2f} s apart; scrubbing will jump. Re-run prep with a small --gop")
            elif gap > limits["scrub_gap"] + 1e-6:
                add("fix", f"{k}: keyframes up to {gap:.2f} s apart; scrubbing may stutter (--gop 1 is smoothest)")
            if k != "webm" and moov_first(p) is False:
                add("fix", f"{k}: index at the end of the file; encode with -movflags +faststart")
    if man.get("ai_label") is not True:
        add("fix", "the manifest does not record ai_label; prep from the plan, or note it by hand")
    return found


TAG = re.compile(r"<video\b([^>]*)>", re.I | re.S)
ATTR = re.compile(r"""([a-zA-Z_:-]+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s>]+))?""")


def _attrs(s: str) -> dict:
    return {m.group(1).lower(): (m.group(2) or "").strip("\"'") for m in ATTR.finditer(s)}


def check_html(page: Path, root: Path, man: dict) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    add = lambda k, m: found.append((k, m))  # noqa: E731
    html = page.read_text(encoding="utf-8", errors="replace")
    text = html
    for ref in re.findall(r"""(?:src|href)\s*=\s*["']([^"'#?]+\.(?:js|mjs|css))["']""", html, re.I):
        if re.match(r"^[a-z]+:", ref) or ref.startswith("//"):
            continue
        try:
            p = _inside(root, page.parent, ref.lstrip("/") if ref.startswith("/") else ref)
        except EditError:
            continue
        if p.is_file():
            text += "\n" + p.read_text(encoding="utf-8", errors="replace")
    name = str(man.get("name", ""))
    tags = [(_attrs(m.group(1)), html[m.start():m.end() + 600]) for m in TAG.finditer(html)]
    if not tags:
        add("blocker", f"{page.name}: no <video> tag found")
        return found
    v = next((a for a, near in tags if name and name in near), tags[0][0])
    for need, why in (("muted", "browsers only start silent video without a tap"),
                      ("playsinline", "iPhones open video full screen without it"),
                      ("poster", "the poster is what people see first and what reduced motion keeps")):
        if need not in v:
            add("blocker" if need != "poster" else "fix", f"<video> has no {need}: {why}")
    if v.get("preload") == "none":
        add("fix", "<video preload=\"none\"> cannot scrub until it loads; use metadata or auto")
    if "autoplay" in v and "loop" in v:
        add("fix", "<video> both autoplays and loops; a scrubbed hero is driven by scroll instead")
    if "aria-label" not in v and v.get("aria-hidden") != "true" and "title" not in v:
        add("fix", "<video> has no aria-label; describe it, or set aria-hidden=\"true\" when the text says it all")
    if "prefers-reduced-motion" not in text:
        add("blocker", "nothing checks prefers-reduced-motion; show the poster instead of the scrub when it is set")
    if "saveData" not in text and "save-data" not in text.lower():
        add("fix", "no Save-Data check; consider the poster only when the visitor asked to save data")
    if man.get("ai_label") is True and not re.search(r"\bAI\b|generated", re.sub(r"<[^>]+>", " ", html)):
        add("fix", "the media is AI-generated but the page says so nowhere; add a short note where it fits")
    return found


def cmd_check(args) -> int:
    root = Path(args.root).resolve()
    try:
        mp = _inside(root, Path.cwd(), args.manifest)
        man = _load_json(mp)
        limits = dict(DEFAULTS, max_mb=args.max_mb, mobile_mb=args.mobile_mb, poster_kb=args.poster_kb)
        found = check_media(man, mp.parent, limits)
        if args.html:
            page = _inside(root, Path.cwd(), args.html)
            if not page.is_file():
                raise EditError(f"{args.html}: not found")
            found += check_html(page, root, man)
    except (EditError, FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"webmedia check: {e}")
        return 2
    title = f"webmedia check ({man.get('name')}, {man.get('width')}x{man.get('height')}, {man.get('duration')} s)"
    return 1 if _print(title, found, args.json) else 0


def register(sub):
    p = sub.add_parser("webmedia", help="plan generated hero media and prepare it for a scroll-scrubbed site hero")
    p.add_argument("--root", default=".", help="project folder; media must stay inside it")
    s = p.add_subparsers(dest="webmedia_cmd", required=True)
    c = s.add_parser("plan", help="check a hero plan before anything is generated")
    c.add_argument("plan")
    c.add_argument("--json", action="store_true")
    c.set_defaults(func=cmd_plan)
    c = s.add_parser("prompts", help="paste-ready prompts for the images and the transition clips")
    c.add_argument("plan")
    c.add_argument("--out")
    c.set_defaults(func=cmd_prompts)
    c = s.add_parser("prep", help="join and encode clips for scrubbing; poster, end frame, manifest")
    c.add_argument("clips", nargs="*")
    c.add_argument("--plan")
    c.add_argument("--out", required=True, help="output folder inside the project")
    c.add_argument("--name")
    c.add_argument("--width", type=int, default=1600)
    c.add_argument("--fps", type=int, default=24)
    c.add_argument("--gop", type=int, default=1, help="frames between keyframes; 1 scrubs smoothest")
    c.add_argument("--crf", type=int, default=26)
    c.add_argument("--mobile", type=int, default=720, help="width of a phone copy; 0 for none")
    c.add_argument("--frames", type=int, default=0, help="also write N WebP frames for a canvas sequence")
    c.add_argument("--webm", action="store_true", help="also a VP9 copy; often larger than the MP4 at --gop 1")
    c.set_defaults(func=cmd_prep)
    c = s.add_parser("check", help="check prepared media and, with --html, the page that shows it")
    c.add_argument("manifest")
    c.add_argument("--html")
    c.add_argument("--max-mb", type=float, default=DEFAULTS["max_mb"])
    c.add_argument("--mobile-mb", type=float, default=DEFAULTS["mobile_mb"])
    c.add_argument("--poster-kb", type=float, default=DEFAULTS["poster_kb"])
    c.add_argument("--json", action="store_true")
    c.set_defaults(func=cmd_check)
