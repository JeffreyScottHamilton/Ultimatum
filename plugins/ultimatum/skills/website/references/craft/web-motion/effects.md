# Showpiece effects

Read when the brief asks for a "wow" detail (a glowing card, a beam around a border, a shimmering button, a logo marquee, a counting number) or when the user points at a component gallery such as Kokonut UI or Magic UI. The table of effects with their rules is `../../../../../data/craft/web-motion/effects.csv`.

## Rules first

- **One effect per page,** and only on pages whose kind allows it (`../taste/motion.md`; tech, gaming and developer products). Two showpieces fight; the eye goes nowhere.
- **The bans still hold.** No blob or aurora gradient and no blurry glow behind the hero (`../../website/design-rules.md`). A "backlight" glow is allowed only in the narrow form below.
- **It must work still.** Under reduced motion, with script off and on a phone, the element is complete and readable. The effect only adds.
- **Cheap to draw.** Animate transform, opacity or a CSS custom property feeding a gradient; never animate `filter: blur()` over a large area or box-shadow on many cards at once.
- **Licence before copying.** Gallery sites publish components under their own terms (many are MIT, some parts are paid). Use them to learn the look, then write the effect yourself, or copy only after reading that component's licence and noting it in the project's credits.

## The effects, in our words

**Spotlight card.** A soft light follows the pointer across a card. Set `--x` and `--y` from `pointermove` and paint a `radial-gradient` at that point in a pseudo-element with low opacity. Touch: show it centred and still. Good for pricing or feature grids on tech pages.

**Border beam.** A short bright segment travels around a card's border. Use a conic gradient on a masked border layer and rotate an angle property (`@property --angle`) slowly, 4 to 8 seconds a turn. One card only (the recommended plan, the main demo).

**Shimmer button.** A thin highlight sweeps across the main button every few seconds. Animate a gradient's position, pause it on hover and under reduced motion. Never on more than one button.

**Gradient text.** A two-stop gradient clipped to a heading (`background-clip: text`). Keep contrast at AA against the page for the darkest part of the gradient, and give a solid `color` fallback. Purple-to-blue is on the banned list.

**Marquee.** A row of logos or quotes scrolls sideways forever. Duplicate the row once and translate by -50 percent in a linear loop; pause on hover and focus; under reduced motion show a still, wrapped row. Hide the duplicate from screen readers (`aria-hidden="true"`).

**Number ticker.** A figure counts up when it enters view. Count once, in under a second, and render the final number in the HTML so it is right without script. Use tabular figures so the width does not jump.

**Bento hover.** A grid of uneven tiles; the hovered tile lifts slightly and its media plays or brightens while the others dim a little. Each tile must still make sense as a still card on a phone.

**Scroll text reveal.** Words of a paragraph go from faint to full as the reader scrolls past. Use for one statement, not body copy. The words are all in the DOM and readable at full contrast under reduced motion.

**Tilt.** A card rotates a few degrees toward the pointer in 3D. Cap at 6 to 8 degrees, reset on leave, none on touch. It looks like a toy past that.

**Backlight (the allowed form).** A faint wash of a video's or image's own colours spills just past its edges, as a screen lights a dark room. Make it from the media itself: a blurred, scaled copy of the poster (or a few sampled colours) behind the frame, at low opacity, on a dark section only, not behind the hero headline. If it reads as a coloured blob, remove it.

## Reading a gallery without copying it

When the user shares a gallery link:
1. Name the effect in plain words and find it in the table.
2. Decide if the page kind allows it and which single element gets it.
3. Write it from the recipe above in the project's stack.
4. If the user wants the gallery's own code, read its licence first, keep the notice, and say so in the report.

Kokonut UI (kokonutui.com) and Magic UI (magicui.design) are React and Tailwind galleries of this kind. We could not open either site from the build session, so check their current licence pages yourself.
