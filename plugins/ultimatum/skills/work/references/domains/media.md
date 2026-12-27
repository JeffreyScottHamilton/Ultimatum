# Video, animation and recorded demos

Read when making a screen demo, a Manim or Remotion animation, an edited video, or checking Blender motion. Short social videos: the `social-media` workflow (`references/video.md`, `launch-video.md`), which wins on overlap.

## Any video

1. One viewer, one message, one action, target length and shape. 2. Script and storyboard approved before rendering. 3. Low-quality sample first. 4. Final render. 5. Watch it from start to end, with and without sound.

Keep sources untouched. Record the origin and licence of each clip, font and track. Generated footage or voice costs money and needs the user's yes, and a disclosure where the platform asks.

## Style from references

Measure what can be measured: shot lengths, cuts per minute, palette, type sizes, movement, sound level. Write it as rules with a "never" list, then apply to new footage. Take the method, not the frames, characters or logos. Do not reuse one clip to fill time; say what is missing. An edit list for other editors must use exact frame counts.

## Screen demos

Walk through the flow once and list selectors, then rehearse, then record with Playwright. Use invented data. Move the pointer visibly, pause after each result, type at human speed, and show a caption per step. Fail the run if an element is missing.

## Manim

One idea per scene, short names, objects placed relative to each other. Render with `-ql` until the timing is right, then `-qh`. Transform an object rather than replacing it, so the eye can follow.

## Remotion

- All motion comes from `useCurrentFrame()` with `interpolate` (clamped) or `spring`. No CSS animation, timers or unseeded random values: they break rendering.
- Use its own image, video and audio components, `delayRender` for loading, and sequence offsets for timing. Calculate duration from the media.
- Check its licence terms for company use.

## Blender

Look at numbers as well as pictures: object and bone transforms at chosen frames, foot contact, speed between frames, constraints and the active action. Inspect a copy and never save over the original. Read `.blend` files from strangers with script auto-run disabled.

## Finish

Check resolution, frame rate, audio level, captions, first frame, last frame, and that the file plays in a normal player.
