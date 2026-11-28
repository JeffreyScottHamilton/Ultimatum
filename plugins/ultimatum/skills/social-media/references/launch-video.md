# Launch video made with code

Read this when the user wants a launch or product announcement video built from animated UI, type and logos (the kind posted on X and LinkedIn when a product ships), not cut from camera footage. For footage, use `video.md`.

No good launch video comes out of one prompt. It comes from a reference, the right tool, real parts, a storyboard the user approves, and several rounds of feedback. Work through the steps in order and stop where a step says to.

## 1. Start from a reference

Ask the user for one to three launch videos they like, saved inside the project (for example `social/refs/`). They can pick them from any gallery or feed they browse. Do not download from a platform for them.

For each reference, write down in your own words in `.ultimatum/brief.md`:
- **Pace:** run `ult video measure social/refs/<file>.mp4` and note the length, the number of cuts and the average shot length.
- **Shape:** how it opens, what it shows first, where the product appears and how it ends.
- **Motion:** how things enter (slide, scale, mask, type-on), how the camera moves over the UI, how fast the cuts come near the end.
- **Sound:** music that leads, or sound effects on each move.

Take the rhythm and the structure. Never copy the reference's footage, music, words, logo or exact look.

## 2. Pick the tool

Animation in code means every frame is exact and every change is one edit away. Two common free choices:

| Tool | Written in | Use when |
|---|---|---|
| HyperFrames (heygen-com/hyperframes, Apache-2.0) | HTML, CSS and JS | the project is a website, or there is no React; our first choice when it is installed |
| Remotion (remotion.dev) | React | the product's UI is already React and its components can be imported as they are |

- Use what the project already has. If neither is installed, ask before adding one: it changes the project's dependencies.
- Remotion has its own licence. It is free for individuals and small teams, and larger companies need a paid company licence. Check the current terms on remotion.dev before using it for a business, and tell the user what you found.
- Render with the tool's own command. If it needs ffmpeg or a browser that is missing, say so and stop.

## 3. Use real parts

Invented UI looks fake on screen. In this order:
1. **The product itself:** import its real components, styles, fonts and logo, or take screenshots and screen recordings of the running app.
2. **The project's own design tokens:** colours, type, radius and spacing from its CSS or theme file.
3. **A component library** when there is no product yet: our `data/craft/interaction-kit/` (React and Motion), or one the user names, such as 21st.dev. Check each part's licence before copying it.

Never show features, numbers, customers or logos the product does not have.

## 4. Brief the build

Fill in `${CLAUDE_PLUGIN_ROOT}/data/video/launch-prompt.md` with the user's idea, the reference notes, the tool and the parts. Save the filled copy as `social/launch/prompt.md`, then follow it yourself. If the user would rather run it in another session, give them the file.

## 5. Storyboard, then stop

Write the storyboard in the brief, one row per scene:

| # | Time | What we see | How it moves in | Words on screen | Sound |
|---|---|---|---|---|---|

- 15–45 s for a launch, 5–10 scenes.
- Hook in the first 2 s: the product or a bold line, moving at once.
- One idea per scene. Each line on screen stays up at least 1 s, about 0.3 s per word.
- The ending holds the name, the line and the call to action still for about 2 s.
- Keep text 5% in from the edges, more at the bottom and right of vertical video.

Show the table, with a still of each key scene if you can render one, and explain the idea in plain words. Then end your turn. Build nothing more until the user approves. When they approve, write "Approved storyboard" and their words under the table in the brief. Posting the finished video still needs its own yes (`publish.md`).

## 6. Render, then rounds of feedback

1. Render the first full version and tell the user it is a first version.
2. Check it yourself:
   - Run `ult video measure` on it and compare the pace with the reference notes.
   - Look at stills from the hook, from each scene and from the end.
   - Check the text is readable at phone size, nothing is cut off, no frame is blank and the motion is not jerky.
3. Ask for feedback scene by scene. Voice notes are fine: the user can dictate them, or record them and run a local speech-to-text tool. Treat what they say as a list of changes.
4. Change only what was asked, render again, and say what changed.

Plan on three to five rounds. Stop when the user is happy. If they ask for more than five, keep going, but point out anything that keeps coming back. After the last round, run `ult posts check <file> --platform <platform>` and hand over as in `publish.md`.

## Report

Report:
- the tool
- the length and number of scenes
- the reference notes you worked from
- each round and what changed in it
- anything left as it was

Never say "posted".
