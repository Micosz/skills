# Ten rules
**Do** / **Reject**.

## 01 hit: hit areas don't move
Test against rest or target pose, never what is on screen (flicker loop).
- Do: `unproj(C, sx, sy, 0)` and pick by world coordinates (Terrain); static bands on resting edges (Riffle); read a spring's `.t`, not `.x`.
- Parts at different heights or rising: one plane fails. Single row: part whose rest centre `P(…)[0]` is nearest the pointer x. Stepped: `unproj` onto each part's rest top (`z` = its height), take the nearest middle.
- Reject: oscillates under a still pointer; picks by current spring value; picks behind a raised part or reads `rest` between parts; measures DOM (`getBoundingClientRect`, `elementFromPoint`, `:hover`); own pointer listeners.

## 02 order: stagger by distance
- Do: `tset(tween, target, now, Math.abs(i - a) * step)`, step 30-60ms.
- Reject: index order; all at once when it should spread; step so long it queues.

## 03 reach: clamp
- Do: falloff with a floor (Terrain 1 -> .31 at 42% radius -> .09); `clamp` every lift, gap, lean; `fit` to the most extreme pose inside 400 × 320 at intensity 1.
- Reject: breaks, overlaps or leaves the frame at the slider's end; unclamped values.

## 04 accent: the stroke is the only highlight
- Do: `el.sil.classList.toggle("hi", active)`; dots `dot`, `dot m`, `dot off`. One bright mark at rest; it gives way to the pointer's choice. One highlight = one place, one meaning (may cover parts of one thing).
- Reject: own color, fill, opacity, gradient, filter, shadow, stroke width; two bright places; rest mark still lit; decorative bright.

## 05 rest: designed, never flat
- Do: non-zero, uneven rest values (Terrain two Gaussians; Riffle leans 12°), one bright mark. Empty state: the object is whole and composed, only its contents are missing.
- Reject: flat grid, regular row, nothing drawn; says nothing; looks unrendered.

## 06 honesty: nothing shows through
- Do: append back to front (Terrain: diagonals from the far corner); shapes that hide keep their fill (no `nf`); `dash` guides before their plate; depth changes: move the group (`a.after(b)`).
- Reject: far edge through a near solid; accidental paint order; guide across its own plate.

## 07 cost: loops sleep
- Do: all motion in `register(stage, tick)`; return `true` only while moving; `wake()` after input.
- Reject: own timer, `requestAnimationFrame` or CSS animation; always `true` unless ambient; rewriting unchanged paths (cache last value).

## 08 clock: two clocks
- Do: discrete (which) = `tween`/`tset`/`tval`, 700ms `(.32, .72, 0, 1)`; continuous (where) = `spring`/`stepS`, `k 100 · c 18 · m 1`. Keep defaults unless you can state why.
- Reject: tween on position; spring on a choice; invented constants; linear.

## 09 radius: round, then draw less
Solid = hull of two rounded rings. No vertical corners. Bright silhouette, one dim crease just inside the top.
- Do: `rings(x0, y0, x1, y1, r, b)` -> `prism(P, front, ring, inner, z0, z1)` -> `put` into `solid(parent)`. Thin plate: second line, not second solid. Flat outlines: `fillet`.
- Large round (r × S over ~20): own rings with more steps: `rrect(x0, y0, x1, y1, r, 14)`, `rrect(x0 + b, y0 + b, x1 - b, y1 - b, r - b, 14)`.
- Top smaller than foot (roof, tower): `foot`, `top`, `inner` are `rrect`s (`inner` = `top` inset b): sil `poly(hull(ringAt(P, foot, z0).concat(ringAt(P, top, z1))))`, crease `open(ringAt(P, run(inner, front), z1))`, then `put(solid(parent), { sil, crease })`.
- Mark: keep its corners, radius 0.5-2.
- Reject: twelve edges or vertical corner lines; sharp corners; inner lines as bright as the silhouette; more than silhouette, crease and a few real marks.

## 10 quiet: no words inside
- Do: `read.textContent` names the part, `rest` otherwise. Number with dots. Decoration must be real for the object.
- Exceptions: a mark as the object, its glyph as relief; a glyph built as a solid that is the whole subject.
- Reject: text, letters, digits, icons, arrows, logos otherwise; needs the read-out to be understood; read-out is a sentence.

## Frame
- viewBox 400 × 320, `fit` near (200, 166). `Cam(45, 0.5, S)`: change only `S` unless the camera is the concept.
- Reads at 240px: under ~100 solids, parts over 10 units.
- No state outside `mount`; `destroy` leaves an empty svg, nothing running: `disposer()`, return `bag.dispose`.
- Max 200 lines.
- Tour: 3-6 points on different parts in natural order, ending with `null`.
