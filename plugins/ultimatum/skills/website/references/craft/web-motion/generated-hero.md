# A generated hero: images, then the transition

Read when the user wants the hero made with an AI image and video tool (Google Flow with Veo, or another one that can make a clip from a first and a last frame): key images first, then a clip that moves from one image to the next, then a hero that plays as the visitor scrolls (`scroll-hero.md`).

## Who does what

- **The user** generates, in their own account, after saying yes to the tool and its cost. Generation is paid (credits or a plan) and each try costs again. Never sign in, buy credits or press generate for them.
- **You** write the plan and the prompts, check the plan, prepare the clips they bring back with `ult webmedia prep`, build the page and check it. `ult webmedia` calls no network service.

Tool names, modes, clip lengths, prices and terms change often. What follows was true in general when it was written; check the tool's own screens and terms before relying on any detail, and say in the report what you checked.

## 1. Decide if it is worth it

Good fit: a product or brand with a strong visual idea (a material, a place, a transformation) and a page kind that allows a moving hero. Poor fit: anything that needs real product shots, real people, real places or exact text and logos. Generators invent detail, and a fake product photo is a false claim. When in doubt, a still image or the real product wins.

## 2. Write the plan

`web/hero/plan.json` (any path inside the project):

```json
{
  "name": "hero",
  "aspect": "16:9",
  "look": "Soft morning light, muted teal and sand palette, 35 mm lens, shallow depth of field, fine film grain",
  "frames": [
    {"id": "a", "prompt": "A closed paper notebook on a pale wooden desk, seen from above, a coffee cup at the edge", "file": "frames/a.png"},
    {"id": "b", "prompt": "The same notebook open, its pages folding up into a small paper city with streets and towers", "file": "frames/b.png"},
    {"id": "c", "prompt": "The paper city lit from inside at dusk, tiny windows glowing, the desk now in shadow", "file": "frames/c.png"}
  ],
  "transitions": [
    {"from": "a", "to": "b", "seconds": 8, "prompt": "Slow push in as the cover lifts and the pages rise and fold into buildings", "file": "clips/a-b.mp4"},
    {"from": "b", "to": "c", "seconds": 8, "prompt": "Camera holds while daylight fades and the windows light up one by one", "file": "clips/b-c.mp4"}
  ],
  "alt": "A notebook on a desk unfolds into a small paper city that lights up at dusk.",
  "ai_label": true,
  "people": "none"
}
```

- **Frames** are the key images, in scroll order. Two is the minimum; three or four tell a small story. Each transition goes from one frame to the next, so the end of one clip is the start of the next and the scroll never jumps.
- **Look** is one sentence shared by every prompt: light, palette, lens, texture. It is what keeps the frames looking like one world.
- **Seconds:** keep each clip between 2 and 8 s, and the whole hero under about 24 s.
- **Alt** describes the hero in one sentence, or set `"decorative": true` when the headline already says it all.
- **People:** `"none"`, or `"consented"` only when a real, identifiable person agreed to appear. Never generate a real person, a public figure or someone's likeness without consent.
- `ai_label: true` is required; the page will say the imagery is AI-generated.

Check it:

```
ult webmedia plan web/hero/plan.json
```

Blockers (exit 1): a bad name or aspect, fewer than two frames, a missing or repeated id, a transition to a frame that does not exist, a clip outside 2 to 8 s, no alt, no AI label, no people answer, paths outside the project. Fixes: thin prompts, transitions that do not chain, no shared look, a hero over 24 s.

## 3. Prompts the user pastes

```
ult webmedia prompts web/hero/plan.json --out web/hero/prompts.md
```

Each image prompt is the look plus the frame, the aspect and "no text, no logos, no watermark". Each clip prompt names its first and last image, its length, the move, and asks for one continuous shot at a steady speed. Hand the file over and explain the order:

1. Make the images (several tries each), pick one per frame and save them under the names in the plan.
2. For each transition, use the tool's first-and-last-frame mode (in Flow this has been called Frames to Video) with the two picked images and the clip prompt.
3. Make two or three takes of each clip and pick the one whose motion is smoothest and whose last frame matches the next image best.
4. Download the clips at the highest quality offered and save them at the paths in the plan.

## 4. Prompt craft that helps scrubbing

- **One camera move per clip,** slow and steady: a push in, a pull back, a pan, an orbit. Fast or changing speed feels like a stutter when the visitor scrolls.
- **No cuts.** A cut inside a clip is a jump on the page.
- **Same framing at the joins.** The last frame of clip one and the first of clip two are the same image; keep the camera position near it at both ends.
- **No text and no logos in the picture.** Generators garble letters. Put words in HTML over the hero, where they can be read, translated and found.
- **Leave space for the headline.** Ask for a calm area (sky, desk, wall) where the text will sit, and keep busy detail out of it.

## 5. Rights and labels

- Read the tool's terms for commercial use and for the account type the user has. Some plans mark output with a visible or invisible watermark; do not remove a watermark the terms require.
- Keep the plan, the prompts and the picked takes in the project as the record of how the hero was made.
- Put a short visible note on the page, near the hero or in the footer: "Imagery generated with AI." `ult webmedia check --html` looks for it.
- Do not present generated scenes as photos of the real product, the real team or real customers.

## 6. Next

Bring the clips back and follow `scroll-hero.md`: `ult webmedia prep --plan web/hero/plan.json --out web/site/media`, then the starter, then the checks.
