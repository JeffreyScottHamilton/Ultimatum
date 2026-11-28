# Picking a motion tool

Read when a site needs more motion than a hover state and you must choose between plain CSS, Motion, anime.js or GSAP, or when a project already has one and you are tempted to add a second.

## Start from what is there

1. If the project already ships a motion library, use it. Two libraries doing the same job double the weight and split the timing rules.
2. If it ships none, try CSS first. Add a library only for something CSS cannot do well.
3. Record the choice and the reason in the brief, one line.

## What each one is good at

**Plain CSS** (transitions, keyframes, `animation-timeline`, view transitions)
- Costs nothing to download and runs off the main thread for transform and opacity.
- Scroll-driven keyframes (`animation-timeline: view()` or `scroll()`) cover reveal-on-enter and progress bars without script, where the browser supports them. Treat them as an enhancement: the page must read the same without them.
- View transitions cover page-to-page and state-to-state crossfades.
- Weak at: sequences with many steps, springs that carry velocity, gestures, and anything that must be seeked by script.

**Motion** (the `motion` package; `motion/react` for React)
- Best fit for React and Vue apps: components declare `initial`, `animate`, `exit`, `whileHover`, `whileInView` and `layout`.
- Springs with real velocity, shared-element moves (`layoutId`) and exit animations (`AnimatePresence`) are its strengths.
- Its scroll helpers (`scroll()` and `useScroll()`) hand you progress from 0 to 1 and use the browser's own scroll timeline when it exists.
- Also has a small vanilla API (`animate`, `scroll`, `inView`, `hover`, `press`) for plain pages.

**anime.js** (v4)
- Best fit for plain pages and for SVG or text pieces: one `animate()` call, `stagger()`, timelines with labels, line drawing (`createDrawable`), path morphs (`morphTo`), split text (`splitText`) and scroll sync (`onScroll`).
- `createScope()` groups everything a component made so it can be reverted in one call, and reacts to media queries such as reduced motion.
- No component layer; in React, wrap it in an effect and revert the scope on cleanup.

**GSAP**
- Mature timelines and a large plugin set (ScrollTrigger and others). Free to use, but read its own licence and terms before shipping it, and do not mix it with another scroll library on the same page.

## Quick choice

| Need | First choice |
|---|---|
| Fade or lift sections as they enter | CSS scroll timeline, or Motion `whileInView` / anime `onScroll` as fallback |
| Video hero that plays with scroll | our starter (`scroll-hero.md`), or Motion `scroll()` / anime `onScroll` driving `currentTime` |
| React list with enter and exit | Motion `AnimatePresence` |
| Card that grows into a page | Motion `layoutId`, or a view transition |
| Logo line draw, icon morph, split headline | anime.js |
| Long scripted sequence with labels | anime.js timeline, or GSAP if already present |
| A button press or hover | CSS |

## Costs to weigh

- **Bytes.** Each library adds script the visitor must download before its effects run. Import only the functions you use, and check the bundle after.
- **Main thread.** Script-driven scroll work competes with everything else. Prefer native scroll timelines; otherwise read scroll once per frame and write only transform, opacity or `currentTime`.
- **Reduced motion.** Every tool needs an explicit path for it. Motion: `MotionConfig reducedMotion="user"` or `useReducedMotion()`. anime.js: a scope media query. CSS: `@media (prefers-reduced-motion: reduce)`.
- **Licence.** Motion and anime.js are MIT. Paid add-ons and template packs for any of these have their own terms.
