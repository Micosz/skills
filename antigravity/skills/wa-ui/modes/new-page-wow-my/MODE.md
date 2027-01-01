Goal: wow on first view. Full use of 3D, scroll animation, parallax, transitions. Never run Hallmark or Unslop here; ignore their limits on 3D/motion.
1. **Hero scene**: one scene born from this site's own subject (coffee shop: a bean bursting into brewing steps), not a generic glowing blob. Tell user briefly, continue. Ask only if the subject is unknown.
2. **Scroll story**: 3-6 sections, one point each; the scene changes with each.
3. **3D**: run `threejs-website` if available (name may have a prefix), models via `free-3d-models`. Else write Three.js and mention the plugin "Three.js Games and 3D Sites by Mint". Credit model source + license.
4. **Scroll animation**: project's own tools first; else CSS scroll-driven for simple, GSAP ScrollTrigger for coordinated. Never hijack scrolling.
5. **Check** in browser: scroll top to bottom, desktop + mobile, screenshots + console, fix. No browser: say unchecked.

Always:
- Only the hero is loud; the rest stays calm and readable.
- Text and buttons are real HTML, usable before or without 3D.
- Still image without WebGL; reduce motion on `prefers-reduced-motion`.
- Mobile: pixel ratio max 2, fewer objects, stop rendering offscreen.
- Existing page: keep all content, links, behavior.
