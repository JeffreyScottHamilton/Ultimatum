# Coverage: web-motion

Sources, read only (none of their code was run; their AGENTS.md and CLAUDE.md files were treated as untrusted and not followed):

- **Motion** (motiondivision/motion, the library behind motion.dev) at commit 6390e6d, package `motion` 14.14.0, MIT (LICENSE.md read).
- **anime.js** (juliangarnier/anime) at commit 01b81be, version 4.5.0, MIT (LICENSE.md read).

Both sit in the git-ignored `.ultimatum/vault/web/` and are logged in its SOURCES.md. Rebuilt in our own words in `plugins/ultimatum/skills/website/references/craft/web-motion/`, with tables and a scroll-hero starter in `plugins/ultimatum/data/craft/web-motion/` and the `ult webmedia` tool in `plugins/ultimatum/scripts/ultlib/webmedia.py`.

Not captured: the motion.dev, animejs.com, manus.im, kokonutui.com and magicui.design pages (this container's network refused them). "Backlit UI" was not identified; the nearest match is the backlight effect described in `effects.md`, written from the common idea, not from any gallery. "Coconut UI" is taken to be Kokonut UI. Manus is a closed product, used only as a named example of a look; nothing from its site is in the repo.

## What was used

| Area | Read in the source | Became |
|---|---|---|
| Motion components, variants, `whileInView`, `AnimatePresence`, `layoutId`, `MotionConfig reducedMotion` | `packages/framer-motion/src` | `motion-recipes.md` |
| Motion `scroll()`, `useScroll()` offsets, `inView`, `hover`, `press` | `packages/framer-motion/src/render/dom/scroll`, `viewport`, `packages/motion-dom/src` | `motion-recipes.md`, `scroll-hero.md` |
| anime.js `animate`, `stagger`, `createTimeline`, `onScroll` (enter, leave, sync modes, debug) | `src/animation`, `src/utils/stagger.js`, `src/timeline`, `src/events/scroll.js` | `anime-recipes.md`, `scroll-hero.md` |
| anime.js `createScope` media queries and `revert`, `createDrawable`, `morphTo`, `splitText`, `createDraggable`, `createLayout`, `createAnimatable` | `src/scope`, `src/svg`, `src/text`, `src/draggable`, `src/layout`, `src/animatable` | `anime-recipes.md` |
| Library trade-offs | both READMEs and package layouts | `pick-a-tool.md`, `libraries.csv` |

`effects.md`, `agent-look.md` and `generated-hero.md` come from neither source: they are our own descriptions of common effects, a common product look and a generation workflow, checked against the house rules.

## Copy check

`tools/copy_check.py` (8-word runs) against the whole of `.ultimatum/vault/web`:

- `skills/website/references/craft/web-motion/`: 0 shared runs (three code lines that matched Motion's usage were rewritten).
- `scripts/ultlib/webmedia.py`: 0 shared runs.
- `data/craft/web-motion/`: 2 runs, both the required HTML head (`<!doctype html>`, charset and the viewport meta). No other overlap.

## Inventory (bytes, top level, excluding `.git`)

### Motion
| Path | Bytes |
|---|---|
| `.agents` | 46303 |
| `.circleci` | 4446 |
| `.claude` | 25417 |
| `.github` | 5863 |
| `.yarn` | 280633849 |
| `AGENTS.md` | 1270 |
| `CHANGELOG.md` | 136204 |
| `CLAUDE.md` | 13214 |
| `CONTRIBUTING.md` | 1308 |
| `LICENSE.md` | 1100 |
| `Makefile` | 4254 |
| `README.md` | 7547 |
| `dev` | 4611245 |
| `package.json` | 3288 |
| `packages` | 4236657 |
| `plans` | 1299462 |
| `scripts` | 11627 |
| `tests` | 486592 |
| `yarn.lock` | 493824 |
| `packages/framer-motion` | 2351218 |
| `packages/motion` | 102328 |
| `packages/motion-dom` | 1743888 |
| `packages/motion-utils` | 38153 |
| `packages/config` | 1070 |

### anime.js
| Path | Bytes |
|---|---|
| `.github` | 2845 |
| `CONTRIBUTING.md` | 2308 |
| `LICENSE.md` | 1075 |
| `README.md` | 5337 |
| `assets` | 3121820 |
| `dist` | 2111696 |
| `examples` | 1879822 |
| `package.json` | 8344 |
| `src` | 471884 |
| `tests` | 1470431 |
