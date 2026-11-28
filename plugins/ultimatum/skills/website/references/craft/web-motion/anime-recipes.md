# anime.js recipes

Read when the project uses anime.js v4 (or a plain page needs SVG, text or sequenced motion without a framework) and you need a stagger, a timeline, scroll sync, a line draw, a morph or split text. The code is our own minimal sketch of each pattern; check names against the installed version.

v4 imports named functions: `import { animate, createTimeline, stagger, onScroll, createScope, createDrawable, morphTo, splitText } from "animejs"`. Older v3 code (`anime({ targets })`) does not run unchanged.

## Wrap everything in a scope

```js
const scope = createScope({ root: ".hero", mediaQueries: { reduce: "(prefers-reduced-motion: reduce)" } })
  .add((self) => {
    if (self.matches.reduce) return        // leave the still version in place
    animate(".hero .card", { y: [24, 0], opacity: [0, 1], delay: stagger(60) })
  })
// later, or on React unmount:
scope.revert()
```

- The scope re-runs its function when a media query changes, and `revert()` undoes every animation it made. In React, create it in `useEffect` and return `() => scope.revert()`.
- Keep the start state in a class the script adds, so text is visible when script fails.

## Stagger a grid

`delay: stagger(40, { grid: [cols, rows], from: "center" })` ripples out from the middle. Keep the total under about half a second for UI; longer only for a one-off hero moment.

## Timeline with labels

```js
const tl = createTimeline({ defaults: { duration: 500, ease: "out(3)" } })
tl.add(".title", { opacity: [0, 1], y: [16, 0] })
  .label("cards")
  .add(".card", { opacity: [0, 1], delay: stagger(50) }, "cards")
  .add(".cta", { scale: [0.96, 1], opacity: [0, 1] }, "cards+=200")
```

Positions can be a label, a label with an offset, or a relative offset such as `"-=100"` to overlap.

## Sync to scroll

```js
animate(".bar", {
  scaleX: [0, 1],
  autoplay: onScroll({ target: ".story", enter: "top top", leave: "bottom bottom", sync: true }),
})
```

- `enter` and `leave` take two words: a point on the target, then a point on the container. Read them as "when the target's top meets the container's top".
- `sync: true` ties progress straight to scroll; a number (for example `0.25`) smooths it; a string of method names (the default `"play pause"`) plays and pauses on enter and leave instead of scrubbing.
- `debug: true` draws the enter and leave lines on the page while you tune them. Remove it before shipping.
- A timeline can take the same `autoplay: onScroll(...)` to scrub a whole sequence.

## Scrubbing a video with anime.js

Read progress from the observer and set `currentTime` yourself:

```js
const video = document.querySelector(".scrub__media")
onScroll({ target: ".scrub", enter: "top top", leave: "bottom bottom",
  onUpdate: (o) => { if (video.duration) video.currentTime = o.progress * (video.duration - 0.04) } })
```

Encoding and hosting rules are in `scroll-hero.md`.

## Line draw

```js
animate(createDrawable(".logo path"), { draw: ["0 0", "0 1"], duration: 1200, ease: "inOut(2)" })
```

`draw` takes the visible start and end as fractions of the path length. Good for a logo or a single diagram line; too many drawn lines at once look busy.

## Morph one shape into another

`animate("#shape", { d: morphTo("#target") })` for paths (use `points` for polygons). Shapes with similar point counts morph cleanly; very different ones fold through odd in-between shapes, so test it.

## Split text

```js
const { chars, words, lines } = splitText(".headline", { words: true, chars: true })
animate(chars, { opacity: [0, 1], y: ["0.4em", 0], delay: stagger(18) })
```

- Splitting keeps an accessible copy of the text by default; leave that on so screen readers read words, not letters.
- One split headline per page at most. Body text stays still.

## Draggable, layout and small helpers

`createDraggable` gives a drag with release momentum and bounds. `createLayout` animates between two layouts of the same elements. `createAnimatable` suits values updated many times a second (a cursor follower). Each of these needs a keyboard or non-drag path to the same result.

## Checks before handing over

- Reduced motion: the scope query returns early and the page is complete without motion.
- `scope.revert()` runs on unmount; no listeners left behind (check by mounting twice).
- No `debug: true` left on scroll observers.
- Only the functions used are imported.
