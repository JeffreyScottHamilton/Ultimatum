// Scroll-scrubbed hero: maps how far the visitor has scrolled through [data-scrub] onto the video's time.
// No library needed. Encode the video with `ult webmedia prep` (a keyframe on every frame) or seeking jumps.
(() => {
  const sections = document.querySelectorAll("[data-scrub]");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const saveData = navigator.connection && navigator.connection.saveData;

  sections.forEach((section) => {
    const video = section.querySelector("video");
    if (!video) return;

    // Reduced motion or Save-Data: keep the poster, drop the tall scroll track, never load the video.
    const goStatic = () => {
      section.classList.add("is-static");
      video.removeAttribute("preload");
      video.querySelectorAll("source").forEach((s) => s.remove());
      video.load();
    };
    if (reduce.matches || saveData) return goStatic();
    reduce.addEventListener("change", (e) => e.matches && goStatic());

    // A smaller file for phones, chosen once before the video loads.
    const small = section.dataset.mobileSrc;
    if (small && matchMedia("(max-width: 760px)").matches) {
      video.querySelectorAll("source").forEach((s) => s.remove());
      video.src = small;
    }

    let target = 0;
    let frame = 0;
    const progress = () => {
      const r = section.getBoundingClientRect();
      const travel = r.height - innerHeight;
      return travel > 0 ? Math.min(1, Math.max(0, -r.top / travel)) : 0;
    };
    const seek = () => {
      frame = 0;
      if (!video.duration || video.seeking) return; // the "seeked" handler picks up the latest target
      if (Math.abs(video.currentTime - target) > 0.01) video.currentTime = target;
    };
    const update = () => {
      if (!video.duration) return;
      target = progress() * Math.max(0, video.duration - 0.04);
      if (!frame) frame = requestAnimationFrame(seek);
    };

    video.addEventListener("seeked", seek);
    video.addEventListener("loadedmetadata", update);
    addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    // Some mobile browsers only allow seeking after playback has started once.
    video.play().then(() => { video.pause(); update(); }).catch(() => {});
    section.dataset.scrubReady = "true";
  });
})();
