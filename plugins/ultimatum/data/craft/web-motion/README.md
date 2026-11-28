# Web motion craft data

Lookup tables and a starter for the website craft files in `skills/website/references/craft/web-motion/`. Each row is a short pointer; the rules and reasons live in the file a row names. Where a table and its file disagree, the file wins. On marketing pages the house rules in `craft/taste/motion.md` and `website/design-rules.md` win over both.

Written in our own words from reading the MIT-licensed source of Motion (motiondivision/motion, commit 6390e6d) and anime.js (juliangarnier/anime, commit 01b81be). No source text or code is copied.

## Files and columns

| File | Columns |
|---|---|
| `libraries.csv` | `job`, `tool`, `url` (https), `use_when`, `skip_when`, `file` |
| `effects.csv` | `effect`, `allowed_on`, `how`, `still_version`, `limit`, `file` |
| `scroll-hero/` | `index.html`, `scroll-hero.css`, `scroll-hero.js`: a no-library scroll-scrubbed video hero |

- `file` columns are relative to `references/craft/web-motion/`.
- UTF-8, comma-separated, a header row, no empty cells (a missing value is written `none`). `tests/test_craft_web_motion.py` checks this.
- URLs could not be opened from the build session (its network refused the hosts), so they are unchecked; open each once before relying on it.

## The scroll-hero starter

Copy the folder into the site, put the files from `ult webmedia prep` in `media/`, and change the words, the `aria-label` and `--scrub-length`. It was checked in Chromium at 375 and 1280 px against a server that answers byte ranges: the video time followed the scroll, and under reduced motion the section dropped to one screen with the poster and loaded no video. `scroll-hero.md` explains each part.
