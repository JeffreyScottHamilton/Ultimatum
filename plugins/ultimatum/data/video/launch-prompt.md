# Launch video brief

Fill in every `{{ }}`. Leave a line out only if it does not apply. Then follow it from the top.

## The job

Make a {{length, e.g. 30}}-second launch video for {{product name}}: {{one sentence on what it does and for whom}}.
It goes on {{platform}} at {{1920x1080 | 1080x1920 | 1080x1350}}, {{30 | 60}} fps.
The one thing a viewer should remember: {{the line or feature}}.
The ending shows: {{name, line, call to action, URL}}.

## References

The user picked these to match the feel, not the content:
{{for each: file path, length, cuts, average shot length, how it opens, how the product appears, how it ends, motion notes, sound}}

Match their rhythm and structure. Do not copy their footage, music, words, logos or look.

## Tool and parts

- Build with {{HyperFrames | Remotion}}, which is already installed in {{folder}}. Render with `{{render command}}`.
- Real parts, in this order: {{paths to the product's components, screenshots or recordings}}; tokens from {{theme file}}; library parts only from {{library or none}}.
- Fonts: {{fonts}}. Colours: {{tokens}}. Logo: {{file}}.
- Show only what the product really does. Mark anything missing as `[[PLACEHOLDER: …]]` and keep going.

## Story

{{the user's idea for the flow, in their words}}

Shape it as: a hook in the first 2 s, a build of one idea per scene with cuts getting closer together, a reveal on the strongest beat, then the ending held still for about 2 s.

## Motion rules

- Everything moves with a purpose: it shows where to look or what changed.
- Use eased entrances, never linear. Keep moves between 200 and 600 ms; let a camera pan over the UI take longer.
- Enter and leave in the same direction the eye reads.
- Never move more than two things at once.
- Every line of text stays up at least 1 s, about 0.3 s per word, 5% in from the edges.
- No stock "AI" visuals (glowing brains, circuit boards, floating code), no lens flares, no gradients that are not in the brand.

## Sound

{{music file and licence | sound effects only | silent with captions}}. Cut on the beat where there is music. Loudness around -14 LUFS.

## Steps

1. Write the storyboard table (scene, time, what we see, how it moves in, words, sound), with a still per key scene if you can render one.
2. Stop and show it. Build nothing more until the user approves.
3. Build and render version 1. Check its pace against the references, look at stills of every scene and check the text reads at phone size.
4. Ask for feedback scene by scene, change only what was asked, render again and say what changed. Repeat until the user is happy.
