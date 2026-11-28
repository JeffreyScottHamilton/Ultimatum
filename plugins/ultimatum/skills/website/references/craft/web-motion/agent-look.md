# The calm agent-product look

Read when the site is for an AI agent, assistant or automation product and the brief asks for the clean, quiet look that recent agent products use (the user may name Manus as an example), or when an AI product's page feels noisy and over-sold.

We could not open manus.im from the build session. This file describes a direction that is common across agent products, in our own words, not that site. Match the feeling, never one company's layout, wording or brand.

## What makes it feel calm

- **The product is the hero.** A real input box (the place you type a task) sits in the middle of the first screen, with a short line above it saying what the agent does. Typing into it is the first action, or it leads to sign-up with the task kept.
- **Plenty of space and one ink.** Off-white or near-black ground, one text colour, one quiet accent used only for the main action. Hairline borders instead of shadows.
- **Plain, confident words.** One sentence of what it does and for whom. No "revolutionary", no stacked superlatives, no fake counters.
- **Show the work, not a mascot.** Proof is a replay of a real task: the request, the steps the agent took, the result. Use a recorded run from the product itself, sped up and captioned, or a still sequence of real screens.
- **A gallery of use cases.** Cards by job (research a market, plan a trip, clean a spreadsheet), each opening the replay for that task. This replaces a features grid.
- **Little motion.** The typing caret, a slow reveal of each step in a replay, and hover states. No floating orbs, no glow, no particle field.

## Page order that suits it

1. Hero: one line, the input box, two or three example tasks as chips under it.
2. A replay of one real task, start to finish.
3. Use-case gallery (6 to 9 cards).
4. How it stays safe: what it can and cannot touch, how a person approves steps, where data goes. Agent buyers look for this.
5. Pricing or waitlist.
6. Footer with privacy, terms and status.

`../pages/index.md` has the full landing order; this list adjusts it for agent products.

## Honesty rules for agent sites

- Replays must come from real runs of the real product. If a replay is staged or sped up, say so in its caption.
- Do not claim the agent did something it cannot do every time. "Can draft a report like this" beats "writes your reports".
- Name any human review or approval step plainly; buyers trust it more, not less.
- AI-generated pictures on the page get a visible note (see `generated-hero.md`).

## Checks

- The input box works with the keyboard, has a visible label (not only a placeholder) and a clear submit.
- The replay has captions and a pause control, and is a still sequence under reduced motion.
- The first screen reads in five seconds: what it is, who it is for, what to do.
