<!-- Adapted from lucasmarkes/hairline skills/hairline-create (MIT, see LICENSE-hairline) -->
# Hairline figure
One isometric line drawing of rounded solids, single stroke, answering the pointer, shipped as one HTML file. Bar: `examples/terrain.js`, `examples/riffle.js`.
You write only the figure. Never edit, copy or rewrite `kernel.js` or `bench.html`. Files named here are in this folder; output goes in the user's folder: run the scripts from there.

## 0. Source (only with an `.svg`)
`node read.mjs <file.svg>`, then read `source.md` and answer it. Every concept keeps that object and its parts.

## 1. Concept
Read `concepts.md`. Offer 2-3, one line each: **Name.** Object. What the pointer does. What the read-out says. Tour stops. Wait for a pick. Skip if object + gesture are given. Nobody to ask: strongest rest pose, say which. With a source, vary only the gesture, or form and read-out if the gesture is given.

## 2. Build
1. Read `rules.md`. Breaking one = unfinished.
2. Read only the index comment at the top of `kernel.js` (to `var HL`).
3. Read the nearer example: `terrain.js` (continuous field) or `riffle.js` (discrete items).
4. Write `<name>.js` like it: take from `HL`, `mount({ stage, svg, read }, value)` returns `{ set, destroy }`, end with `hairline({ name, means, rules, range, tour, mount })`.
   - `name`: lowercase, hyphens
   - `means`: one sentence, max 140 chars, shown under the stage
   - `rules`: rule numbers it leans on
   - `range`: slider's number at 0, 0.5 (default), 1, one direction; `value` is in these units
   - `tour`: 3-6 literal viewBox `[x, y]` points or `null` (leave), at least one point. The figure never plays itself.
5. `node build.mjs <name>.js` writes `hairline-<name>.html` (`look.mjs` does too). No Node: copy `bench.html`, put `kernel.js` at `/*KERNEL*/` and the figure at `/*FIGURE*/` by file operation.

## 3. Check
1. `node look.mjs <name>.js --answer x,y,z --edge x,y,z` (+ `--source <file.svg>`), points in world coordinates. Fix and rerun until exit 0.
2. Read `look.md`, then the sheet `hairline-<name>-look.png`; answer its questions; fix, back to 1.

No browser: `node validate.mjs hairline-<name>.html` after each build + "Without a browser" in `look.md`. No Node: answer the check list at the top of `validate.mjs` from your code.
Never hand over a rejected page or claim a look you didn't do.

## 4. Hand over
Publish as an artifact if possible, else give the file path. One line each: metaphor + gesture; rules; tour stops; what is unverified. Ask the user to press play (or `?play=1`) and say if the lap tells the story; nobody to ask: say the tour was not judged.

## 5. Adjust
Edit only `<name>.js`, rerun `look.mjs`, read the sheet again.

## Traps
- Label, digit or letter in the drawing: use geometry; names go to `read.textContent`
- Color, fill, glow: switch one stroke `sil` -> `hi`
- Timer, `requestAnimationFrame`, CSS animation: `register(stage, tick)` with springs/tweens
- Hit test on what is drawn now: use rest/target pose
- Twelve-edge box: `prism`, silhouette + one crease
- Plain rounded block: give it its telling features
- Flat, empty or symmetric rest: compose it
- Mark stamped on a box: build the mark as the object
- Kernel or bench edit: fix the figure
- Tour of every part: three different answers, then leave
- Second idea: cut
- Traced SVG path or kept decoration: rebuild 2-3 parts as solids
