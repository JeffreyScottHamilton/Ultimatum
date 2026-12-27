# Credits and license notes

Ultimatum is original work under the MIT License. It was designed after studying the projects below at the listed revisions. **No upstream source code, prose, or assets are copied or redistributed.** Ultimatum's instructions and scripts are written from scratch. Where a reference uses an identifier from a standard (OWASP ASVS requirement IDs, WSTG test IDs, CWE numbers), the identifier is cited, not the text.

Optional tools that Ultimatum can *invoke* when the user has installed them (Semgrep, Gitleaks, OSV-Scanner, Playwright, axe-core, Chrome DevTools MCP, Context7, Serena, Sentry, Supabase, Terraform) are not bundled. Their own licenses apply to their use.

Thank you to the authors and maintainers of these projects.

| Project | Revision inspected | License (at that revision) | What Ultimatum learned from it |
|---|---|---|---|
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | `6b056c848a98` | Apache-2.0 | Browser performance traces, network, console, and memory inspection (optional integration) |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `96608e078b2d` | MIT | Reuse-first, minimal-diff implementation discipline |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | `5eedffa87476` | Apache-2.0 | Repository graphs with confidence-tagged edges, queried rather than dumped (`ult map`) |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | `47c61be` | Apache-2.0 | Terse voice levels that keep every technical fact, short commit and review forms, memory-file compression, task stances |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `f6b76575f949` | MIT | Deliberate visual direction, anti-generic design rules, bounded critique gates; website craft references (page plans, heroes, sections, motion, grounds, quality gate) |
| [nutlope/hallmark](https://github.com/nutlope/hallmark) | `04977e15f3df` | MIT | Website craft references: floor and gate tiers, page shapes, hero postures, compositions, themes (craft/hallmark) |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | `1482e84` | MIT | Explanatory isometric figures: craft, shading, motion, WebGL, print and publishing (website craft references) |
| [OWASP/ASVS](https://github.com/OWASP/ASVS) | `62981c68fd06` | CC BY-SA 4.0 | Requirement chapters used as the security coverage model (IDs cited only) |
| [OWASP/wstg](https://github.com/OWASP/wstg) | `e493506b9cde` | CC BY-SA 4.0 | Test categories mapped to source-level questions (IDs cited only) |
| [WatermelonCorp/watermelon-platform](https://github.com/WatermelonCorp/watermelon-platform) | `8093ba0` | MIT | Which interaction parts a product needs and what each is for; the interaction kit (`data/craft/interaction-kit`) is new code, and its catalog points to their registry |
| [anthropics/skills](https://github.com/anthropics/skills) | `e4bb5d9` | Apache-2.0 (per-folder `LICENSE.txt`) | Skill evaluation: with/without-skill comparisons, discriminating assertions, trigger tests (skill-creator, Apache-2.0); skill, eval, MCP and web app test references (craft/anthropic-method) |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `c1c8a8c14710` | MIT | Coverage-driven audits, independent validation, three-verdict findings, ledgers |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `2bf95edb4ebd` | MIT | Website marketing guides (`skills/website/references/craft/marketing`): copy and proof, conversion, offers and pricing, search and AI answers, tracking and A/B tests, launch and email, all in our own words; `ult market` is new code |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | `c50bf8e8933e` | MPL-2.0 | Accessibility rule engine (optional), and the limits of automated a11y checks |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `715c1807e08c` | MIT | Motion and interaction craft: purpose, duration, easing, interruptibility; website motion craft references (craft/emil-motion) |
| [garrytan/gstack](https://github.com/garrytan/gstack) | `7dace1fdeabc` | MIT | Ship, review, QA, release, and post-deploy workflows; website design review and QA references (craft/design-review-qa); engineering references (craft/gstack-eng) |
| [getsentry/plugin-claude](https://github.com/getsentry/plugin-claude) | `1b082a07d1a8` | MIT | Production issue investigation from error events (optional integration) |
| [getsentry/skills](https://github.com/getsentry/skills) | `e94f22214528` | Apache-2.0 | iterate-pr: CI failure and review-feedback loop with priority triage (Apache-2.0) |
| [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | `5f6ec56cfa6f` | MIT | Secret detection and redaction (optional integration; Ultimatum uses its own small pattern set) |
| [google/osv-scanner](https://github.com/google/osv-scanner) | `02f96a40691c` | Apache-2.0 | Dependency advisory checks (optional integration) |
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) | `5e30fa5c867b` | MPL-2.0 | Terraform module design and testing practices |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `d65391149dbb` | MIT | Requirements interviews, domain modeling, prototyping, TDD, tickets, handoffs; rebuilt as `skills/work/references/craft/mattpocock/` |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | `9166133dd68a` | Apache-2.0 | Browser interaction, snapshots, sessions, screenshots |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | `3a3ef7d53c9a` | Elastic License 2.0 | Store-then-retrieve for large outputs with full-text search (ideas only; ELv2 code not used) |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `2c606141936f` | MIT stated in README; no LICENSE file, so none of its text is used | Topics only: our own guides in `work/references/craft/coding-discipline` |
| [obra/superpowers](https://github.com/obra/superpowers) | `22f0b463e7a5` | MIT | Brainstorm/plan/execute flow, subagent-driven development, worktrees, systematic debugging, verification before completion; rebuilt as `skills/work/references/craft/superpowers/` |
| [oraios/serena](https://github.com/oraios/serena) | `6e5c3776d4e6` | MIT (SolidLSP) / GPL-3.0-or-later (app) | Symbol-aware search and editing (ideas and optional MCP; GPL application code not used) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `3c5e75fa07be` | Apache-2.0 | Design critique and audit vocabulary, craft floor, detector-style anti-patterns; website craft references (audit scorecard, critique, hardening, microcopy, refine moves, adapting, native platforms, direction process) |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | `08a261a0d081` | Apache-2.0 | Command-specific output filtering with raw-output recovery and exit-code preservation |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | `692bfae4ca1b` | LGPL-2.1 | Static analysis (optional integration) |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `8ab27715521c` | MIT | Registry-aware component reuse before building new components |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | `c9be0e931b79` | MIT | Postgres/RLS checks and query performance practices |
| [trailofbits/skills](https://github.com/trailofbits/skills) | `e4dd0bb5b155` | CC BY-SA 4.0 | False-positive checks, differential review, variant analysis, patch validation, property-based testing (ideas only; CC BY-SA text not copied) |
| [uditgoenka/autoresearch](https://github.com/uditgoenka/autoresearch) | `7bddd056dfd0` | MIT | Bounded optimization loops with a correctness guard |
| [upstash/context7](https://github.com/upstash/context7) | `6e68ffcbad0e` | MIT | Version-targeted library documentation lookup (optional integration) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `1a2c79d4e6c4` | MIT stated in README; no LICENSE file, so none of its text is used | Topics only: React composition and performance priorities in `work/references/react.md`, plus our own worked fixes, measuring guide and scanner in `work/references/craft/react-performance` |
| [shadcn/ui skills docs](https://ui.shadcn.com/docs/skills) | docs page | MIT | See shadcn-ui/ui |

The full revision table and the license decisions are in `research/REVISIONS.md`. Capability-by-capability coverage is in `docs/COVERAGE-MAP.md`.

## Added for 2.0 (reviewed 2026-11-24; full list: `ult upstreams`)

| Project | Revision inspected | License | Use |
|---|---|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `3442615`, `a4fc248` | MIT (ui-styling folder is Apache-2.0) | Design tables bundled in `data/design/` with their MIT licence and changes listed in `NOTICE.md`; read by `ult design`. At `a4fc248`, the brand, design-system and ui-styling topics were rebuilt in our own words as `skills/website/references/craft/ui-ux-pro-max/` (no text, code or fonts taken). Still recommended as an optional install |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | `89c8afa` | none | Reviewed and skipped (no licence); nothing used |
| [JaimeJunr/claude-code-frontend-skills](https://github.com/JaimeJunr/claude-code-frontend-skills) | `7177def` | MIT (bundled plugins are Apache-2.0 or MIT) | Ideas for the 2.0 design and component modules; load budget, precedence and phase routing references (craft/frontend-budget) |
| [magicuidesign/magicui](https://github.com/magicuidesign/magicui) | `d13c610` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [ibelick/motion-primitives](https://github.com/ibelick/motion-primitives) | `120f64f` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [motiondivision/motion](https://github.com/motiondivision/motion) | `1fa0e14` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | `01b81be` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | `7b91435` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [midrender/revideo](https://github.com/midrender/revideo) | `b5de67a` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [Temzasse/react-modal-sheet](https://github.com/Temzasse/react-modal-sheet) | `8cee295` | MIT | Recommended as an optional install by `ult components`; not bundled |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `ca64f8b` | Apache-2.0 | Preferred Motion Graphics renderer when installed (not bundled); story, sound and visual ideas in Ultimatum's own words |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | `eb3a2b7` | MIT | Recommended as an optional install by `ult components`; not bundled |

## Added for the App Store workflow (reviewed 2026-11-27)

The `app-store` skill and `ult appstore check` are new text and code. These sources were read for topics only.

| Project | Revision inspected | License | Use |
|---|---|---|---|
| [expo/skills](https://github.com/expo/skills) | `8f2b6c0c6553` | MIT | Topics: EAS Build profiles, app versions, EAS Submit, EAS Update and store metadata (official Expo skills) |
| [CharlesWiltgen/Axiom](https://github.com/CharlesWiltgen/Axiom) | `ffafd3b3e0db` | MIT | Topics from its shipping skills: privacy manifest, review preparation, rejections, TestFlight |
| [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills) | `8d90fd121a26` | PolyForm Perimeter 1.0.0 | Topic list of its app-store-review skill compared with ours; no code or prose used |
| [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | page read 2026-11-27 | Apple terms | Section numbers cited as pointers; the skill tells readers to fetch the live text, nothing quoted |
| [App Store Connect Help](https://developer.apple.com/help/app-store-connect/) | pages read 2026-11-27 | Apple terms | Screenshot and App Preview specifications, field limits, TestFlight; facts restated and linked |
| [Expo documentation](https://docs.expo.dev/) | pages read 2026-11-27 | Expo terms | App config, eas.json, app versions, privacy manifests, EAS Submit and EAS Update; facts restated and linked |

## Added for the social media workflow (reviewed 2026-11-27)

The `social-media` skill and `ult posts` are new text and code. Platform limits were checked against these pages; facts are restated with their date, nothing is quoted.

| Source | Read | Use |
|---|---|---|
| [Pinterest pin specs](https://help.pinterest.com/en/article/review-pin-specs) | 2026-11-27 | Pin sizes and the description limit |
| [Metricool: Instagram limits](https://metricool.com/instagram-limits/) | 2026-11-27 | Instagram caption and hashtag limits (sources disagree; marked uncertain) |
| [Business Today: Instagram hashtag limit](https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19) | 2026-11-27 | Report of the five-hashtag limit (December 2025) |
| [TikTok caption length guide](https://adaptlypost.com/blog/tiktok-caption-character-limit) | 2026-11-27 | App versus API caption length |

## Added for the ECC merge and the answer style (reviewed 2026-12-27)

The guides and rules are new text; no file or passage was copied. The licence notices are kept here in full.

| Project | Revision inspected | License | Use |
|---|---|---|---|
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `88e768f59660` | MIT | Topics, checklists and known traps for the 36 domain guides in `skills/work/references/domains`; what happened to each ECC item is in the repository's `docs/ecc-merge.md` |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | `658a9d0ff51e` | MIT | Ideas for the short-answer rules in `shared/defaults.md`: next action first, short ranked lists, one next step, and when not to shorten |

ECC: MIT License, Copyright (c) 2026 Affaan Mustafa. i-have-adhd: MIT License, Copyright (c) 2026 Ayoub Ghriss. Both under these terms:

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
