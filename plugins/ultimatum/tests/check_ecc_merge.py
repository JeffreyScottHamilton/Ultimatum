"""Check docs/ecc-merge.md: one row for every ECC item, and every file it points to exists.

    python3 plugins/ultimatum/tests/check_ecc_merge.py [--ecc PATH]

`tests/data/ecc_items.txt` lists the items at the reviewed commit (kind, tab, name).
With --ecc, that list is also compared with an ECC checkout. Reads files only.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
DOC = PLUGIN.parents[1] / "docs" / "ecc-merge.md"
ITEMS = PLUGIN / "tests" / "data" / "ecc_items.txt"
RESULTS = {"merged", "covered", "left out", "user decides"}
HEADS = {"Skills": "skill", "Agents": "agent", "Commands": "command", "Rules": "rule",
         "Hook files": "hook-file", "Hooks": "hook"}
ROW = re.compile(r"^\| `([^`]+)` \| ([a-z ]+) \| (?:`([^`]+)`|-) \| (.*) \|$")


def items() -> list[tuple[str, str]]:
    lines = ITEMS.read_text(encoding="utf-8").splitlines()
    return [tuple(x.split("\t", 1)) for x in lines if x.strip()]  # type: ignore[misc]


def rows() -> list[tuple[str, str, str, str, str]]:
    out, kind = [], None
    for line in DOC.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            kind = HEADS.get(re.sub(r" \(\d+\)$", "", line[3:]))
        m = ROW.match(line)
        if m and kind:
            out.append((kind, m[1], m[2], m[3] or "", m[4]))
    return out


def scan(ecc: Path) -> list[tuple[str, str]]:
    out = [("skill", p.parent.name) for p in ecc.glob("skills/*/SKILL.md")]
    out += [("agent", p.stem) for p in ecc.glob("agents/*.md")]
    out += [("command", p.stem) for p in ecc.glob("commands/*.md")]
    for kind, folder in (("rule", "rules"), ("hook-file", "hooks")):
        base = ecc / folder
        out += [(kind, p.relative_to(base).as_posix()) for p in base.rglob("*") if p.is_file()]
    meta = json.loads((ecc / "hooks" / "hooks.metadata.json").read_text(encoding="utf-8"))
    out += [("hook", h["id"]) for group in meta["entries"].values() for h in group]
    return out


def check(ecc: Path | None = None) -> list[str]:
    want, got = Counter(items()), rows()
    have = Counter((k, n) for k, n, *_ in got)
    bad = [f"no row: {k} {n}" for k, n in sorted(want - have)]
    bad += [f"extra or repeated row: {k} {n}" for k, n in sorted(have - want)]
    for kind, name, result, where, note in got:
        if result not in RESULTS:
            bad.append(f"unknown result '{result}': {kind} {name}")
        if result in {"merged", "covered"} and not (PLUGIN / where).is_file():
            bad.append(f"missing file for {kind} {name}: {where or 'none named'}")
        if result in {"left out", "user decides"} and not note.strip():
            bad.append(f"no reason given: {kind} {name}")
    if ecc:
        real = Counter(scan(ecc))
        bad += [f"in ECC, not in the list: {k} {n}" for k, n in sorted(real - want)]
        bad += [f"in the list, not in ECC: {k} {n}" for k, n in sorted(want - real)]
    return bad


def main(argv: list[str]) -> int:
    ecc = Path(argv[argv.index("--ecc") + 1]) if "--ecc" in argv else None
    bad = check(ecc)
    print("\n".join(bad) if bad else f"ok: {len(items())} items, {len(rows())} rows")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
