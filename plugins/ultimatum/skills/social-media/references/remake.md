# Remaking a video that works

Read this when the user pastes a TikTok, Instagram, Facebook or YouTube Shorts link and says "replicate this", "make one like this" or "remake this for my product". The goal is new videos that use the same proven idea for the user's product. It is never a copy of the original.

The flow: **link → breakdown → three new versions → price and a yes → clips → edit → feel check.**

## 1. Get what you can see

- **The link.** Note the platform, the creator's handle, the caption and the view count with today's date. A Composio lookup for that platform's posts may read the caption and counts; check that one exists first. Say the price before you run it and the cost after. If there's no tool, ask the user to read the numbers off the post.
- **The picture.** Do not download the video from the platform for the user. Ask for one of two things: a copy they are allowed to keep for reference, saved inside the project, or a plain description of each shot (screenshots help).
- **With a file**, measure the pace. This writes a draft recipe you can reuse for the edit (`references/styles.md`, "Make it feel like this"):
  ```
  ult video measure social/ref/remake1.mp4 --recipe-out social/styles/remake1.json --id remake1 --base meme-cuts
  ```

## 2. Break it down

Write `social/remake/<name>.md` with one row per shot:

| # | Seconds | What happens | Framing and camera | Text on screen | Sound |
|---|---|---|---|---|---|

Under the table, name these parts in one line each:

- **Hook:** what grabs people in the first two seconds, and its type (a shock, a fall or near miss, a question, "watch this", a before shot).
- **Problem:** the moment of pain or worry the viewer recognises.
- **Reveal:** when the product appears and what it does on screen.
- **Proof:** the after shot, or the reaction.
- **Ask:** where the viewer is sent next.
- **Why it works:** one sentence.

Use your own words. Don't copy the original's script, captions or on-screen text.

## 3. Write three new versions

Keep the structure and hook type. Change everything a viewer would recognise: the people, the place, the angle, the words. Make each version reach a different group, for example a parent, a pet owner and a commuter. For every shot, write:

- **A still prompt** for the first frame (Higgsfield Soul). Give the subject, setting, light, lens and mood, and the product exactly as it looks on the supplier page.
- **A motion prompt** that animates that frame (Higgsfield Seedance image to video). Give the action, the camera move and the length (most shots take 2 to 5 seconds).
- **The on-screen text and the sound cue**, written fresh.

Rules for the prompts:

- No real people, celebrities, creators or look-alikes. No brand logos except the user's own.
- A staged moment, such as a near fall or a spill, must not be passed off as real customer footage. Write no fake reviews and no fake "I bought this" testimonials.
- Show only what the product really does. If the supplier page doesn't show it, the clip doesn't claim it.

Show the user all three versions as text first. Let them pick, cut or change shots before anything is generated.

## 4. Price, then generate

- Count the paid calls (stills plus clips), look up the current price per call, and give the total. **Wait for a yes.** Clips have cost up to about $2 to $2.50 each when checked.
- Generate stills first and show them. Animate only the stills the user keeps.
- Check status with the free status call. Never repeat a paid call to retry it. If one fails, say so and ask.
- Save every clip inside the project under `social/media/` with its prompt next to it.

## 5. Edit and check

Put the clips together with `ult video` (`references/video.md`): cut to the breakdown's timings, add the new on-screen text and licensed music, and set the style to the recipe from step 1 (or `meme-cuts`). Render, then run `ult video feel`. Label the post as AI-made where the platform asks (`references/platforms.md`), and mark it `ai_generated` in `social/plan.json` so `ult posts plan` checks the label.

Then go back to `references/ecommerce.md`, steps 5 and 6, to post, test and read the numbers. A remake that gets views but no visits needs a new hook, not more copies.
