# Motion recipes

Read when the project uses Motion (the `motion` package, or `motion/react` in React) and you need a reveal, a scroll-linked effect, a shared-element move, an exit, or a spring. The code below is our own minimal sketch of each pattern; check names against the installed version before shipping.

Set reduced motion once, at the top of the app, before writing any recipe:

```jsx
import { MotionConfig } from "motion/react"
<MotionConfig reducedMotion="user">{app}</MotionConfig>
```

With `"user"`, transform and layout movement is skipped for visitors who ask for less motion, while opacity and colour still change. Where a component needs its own branch, `useReducedMotion()` returns true for those visitors.

## Reveal a section once as it enters

```jsx
<motion.section
  initial={{ opacity: 0, y: 24 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, amount: 0.3 }}
  transition={{ duration: 0.5, ease: [0.22, 1, 0.36, 1] }}
/>
```

- `once` stops it replaying on every scroll back. A small lift (16 to 32 px) reads as calm; large slides read as a template.
- Plain page: `inView(".reveal", (el) => { animate(el, { opacity: 1, y: 0 }) }, { amount: 0.3 })`, with the start state in CSS.
- The text must be readable when script fails, so set the hidden start state from a class the script adds, not in the base CSS.

## Children one after another

Give the parent `variants` with `transition: { staggerChildren: 0.06 }` (or `delayChildren: stagger(0.06)` in newer versions) and give each child the same variant names. Keep the whole group under about half a second; past that, people wait for the last item.

## Scroll progress bar

```jsx
const { scrollYProgress } = useScroll()
<motion.div style={{ scaleX: scrollYProgress, transformOrigin: "0 50%" }} className="progress" />
```

## Progress through one section

```jsx
const section = useRef(null)
const { scrollYProgress: p } = useScroll({ offset: ["start start", "end end"], target: section })
const shift = useTransform(p, [0, 1], ["0%", "-15%"])   // style={{ y: shift }} on the back layer
```

- `offset` pairs say where progress is 0 and 1: the first word is a point on the target, the second a point on the viewport. `["start end", "end start"]` runs from the moment the section's top appears to when its bottom leaves.
- Parallax: move a background layer by a small fraction of the scroll (10 to 20 percent). More than that makes text drift against its image and some visitors feel ill.
- Smooth a jumpy value with `useSpring(p, { stiffness: 200, damping: 30 })`.

## Sticky scroll story

A tall wrapper (for example `height: 300vh`) holds a `position: sticky; top: 0; height: 100svh` stage. Progress through the wrapper picks which step shows: map `scrollYProgress` to an index with `useTransform`, or fade each step's opacity over its own slice of the range. Keep every step's words in the DOM so they can be read and found without scrolling.

## Scrubbing a video with Motion

Plain page:

```js
import { scroll } from "motion"
const video = document.querySelector(".scrub__media")
scroll((p) => { if (video.duration) video.currentTime = p * (video.duration - 0.04) },
       { target: document.querySelector(".scrub"), offset: ["start start", "end end"] })
```

The video must be encoded for seeking and served with byte ranges; see `scroll-hero.md`.

## Shared element (card grows into a detail view)

Give the small and large versions the same `layoutId`. Motion measures both and animates between them. Wrap the swap in `AnimatePresence` if the old one leaves. Keep text out of the stretching box (or give it its own `layout="position"`) so letters do not squash.

## Exit animations

```jsx
<AnimatePresence>
  {open && <motion.div key="panel" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 4 }} />}
</AnimatePresence>
```

Each child needs a stable `key`. Exits should be quicker than entrances (about two thirds of the time).

## Press and hover

`whileHover={{ y: -2 }}` and `whileTap={{ scale: 0.97 }}` with `transition={{ type: "spring", stiffness: 500, damping: 30 }}`. Hover must not be the only way to find anything, since phones have no hover. Plain page: `press(el, () => { ...; return () => ... })` and `hover(el, ...)` attach the same feel.

## Checks before handing over

- Under reduced motion nothing slides, scales or scrubs; content is all there.
- No layout shift as things reveal (reserve space; animate transform and opacity only).
- Scroll stays smooth on a mid-range phone (record a trace if unsure).
- Motion import is the slim one the project needs (`motion/react` or `motion`, plus `m` and `LazyMotion` where the bundle matters).
