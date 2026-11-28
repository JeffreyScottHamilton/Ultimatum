# Scroll-scrubbed hero

Read when a hero video should play forward and back as the visitor scrolls (often the clips from `generated-hero.md`), or when an existing scrub hero stutters, jumps, never moves, or is heavy on phones.

A working starter lives in `../../../../../data/craft/web-motion/scroll-hero/`: `index.html`, `scroll-hero.css` and `scroll-hero.js`, with no library. Copy it into the project and change the words, the media paths and the scroll length.

## How it works

- A tall section (`--scrub-length`, 300vh by default) holds a sticky stage the height of the screen.
- How far the visitor has scrolled through the section, from 0 to 1, is turned into a time in the video, and the script seeks there once per frame. It waits for each seek to finish before starting the next, so a fast scroll does not queue up hundreds of seeks.
- The headline and button are ordinary HTML over the video, readable before the video loads and if it never does.
- Under reduced motion, or when the visitor has asked to save data, the section drops to normal height, keeps the poster, and never downloads the video.

## 1. Prepare the media

```
ult webmedia prep --plan web/hero/plan.json --out web/site/media
```

From the plan's clips, in order, it writes:
- `hero.mp4`: the joined clips, 1600 px wide, 24 fps, H.264 with a keyframe on every frame, no sound, the index at the start of the file.
- `hero-720.mp4`: the same for phones.
- `hero-poster.jpg`: the first frame, the image people see first.
- `hero-end.jpg`: the last frame, handy for the section after the hero.
- `hero.json`: a manifest with sizes, length and the plan's alt, AI label and people answer.

Options:
- `--width` and `--crf` trade sharpness for bytes.
- `--gop` is the frames between keyframes.
- `--mobile 0` skips the phone copy.
- `--frames N` also writes N WebP stills for a canvas version.
- `--webm` also writes a VP9 copy.
- Clips can be named on the command line instead of `--plan`.

**Why every frame is a keyframe.** A normal video stores a full picture only every few seconds and the changes in between. Seeking to a point between full pictures makes the browser decode from the last one, which is slow and makes the scroll stutter. With a keyframe on every frame each seek is instant. The cost is size: at `--gop 1` the file is several times larger than a normal encode, which is why the hero should stay short.

**WebM.** At one keyframe per frame, VP9 came out larger than the H.264 file in our test (14 MB against 7.9 MB for 8 s at 1600 px). Make one with `--webm` only to compare. If it is smaller, list it first as a second `<source>`.

## 2. Build the page

Use the starter's structure:

```html
<section class="scrub" data-scrub data-mobile-src="media/hero-720.mp4" style="--scrub-length: 300vh">
  <div class="scrub__stage">
    <video class="scrub__media" muted playsinline preload="auto" poster="media/hero-poster.jpg"
           aria-label="One sentence from the plan's alt">
      <source src="media/hero.mp4" type="video/mp4">
    </video>
    <div class="scrub__copy">...headline, one line, the main button...</div>
  </div>
</section>
```

- `muted` and `playsinline` are required. Without them, iPhones open the video full screen and browsers may refuse to touch it.
- Preload the poster in the head with `fetchpriority="high"`. It is usually the largest thing painted first.
- **Scroll length:** about 100vh of scrolling for every 2 to 3 s of video feels natural. Too short whips through; too long feels stuck.
- Put a short "Imagery generated with AI." note near the hero or in the footer when it is generated.
- The section after the hero can start on `hero-end.jpg`, so the story carries on.

With a library already on the page, drive the same `currentTime` from its scroll helper instead of the starter's script. `motion-recipes.md` and `anime-recipes.md` each show the few lines. Keep the starter's CSS, the reduced-motion and save-data branches, and the seek guard.

## 3. Host it so seeking works

The server must answer byte-range requests (status 206 with `Accept-Ranges: bytes`). Without them the browser cannot jump around the file, and the video stays on its first frame however far the visitor scrolls. In our own test the scrub stayed at 0 s on a plain Python `http.server` and tracked the scroll (0, 2, 4, 8 s) once the server answered ranges. Most static hosts and CDNs answer ranges. Some local dev servers and some serverless functions do not.

Check with:

```
curl -sI -H "Range: bytes=0-99" https://the-site/media/hero.mp4
```

Look for `206` and `Content-Range`.

## 4. Check it

```
ult webmedia check web/site/media/hero.json --html web/site/index.html
```

**Blockers (exit 1):**
- no MP4 or poster
- a missing file
- keyframes so far apart that scrubbing will jump
- a `<video>` without `muted` or `playsinline`
- no `prefers-reduced-motion` handling in the page or its scripts

**Fixes:**
- a file over budget: 8 MB desktop, 3 MB phone, 250 KB poster (change with `--max-mb`, `--mobile-mb`, `--poster-kb`)
- a sound track
- the index at the end of the file
- keyframes over 0.25 s apart
- no poster
- `preload="none"`
- autoplay with loop
- no `aria-label` or `aria-hidden`
- no Save-Data check
- generated media with no AI note on the page

Then look at it in a real browser (`ult-browser.mjs` at 375 and 1280 px, plus a reduced-motion run):
- **Scroll check.** Scroll to 0, a quarter, half and the end. `currentTime` should move with the scroll.
- **Visual check.**
  - The headline stays readable over every frame. Add a scrim gradient behind the text if not.
  - Nothing important is cropped on a phone, since the video covers the stage.
  - The poster shows at once.
- **Scroll on a real or throttled phone.** If it stutters, lower `--width` before anything else.

## Canvas frame sequence (the alternative)

`--frames 120` writes WebP stills, and a canvas draws the one matching the scroll. Seeking is always instant, and it works where video seeking is weak, but it downloads every frame. Use it only for short sequences (under about 150 frames), and load the frames after the first paint. The video version is lighter for anything longer.

## Phones and browsers

- iOS Safari only seeks reliably after the video has started playing once. The starter starts it and pauses it at once.
- Mobile browsers resize the viewport as their address bar hides. The stage uses `100svh`, and progress is worked out from the section's position on each frame, so it does not drift.
- Low-power mode and data saver can block video entirely. The poster and the HTML copy must stand alone.

## When not to scrub

- When the clip says nothing the headline does not. A still poster costs a fraction of the bytes.
- On pages where motion is not allowed in the hero (`../taste/motion.md`).
- When the main action must be visible without scrolling. A 300vh hero pushes everything else down, so the button sits in the sticky stage from the first screen.
