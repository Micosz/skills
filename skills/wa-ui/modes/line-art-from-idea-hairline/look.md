# The look
The validator reads text; this needs eyes. Do it after every change, from the user's folder:

`node <skill folder>/look.mjs <name>.js --answer x,y,z --edge x,y,z [--source <file.svg>]`

Builds, validates, takes eight pictures into `hairline-<name>-look.png`, prints items 4, 8, 9, 12. Exit 1 = rejected or 8/9/12 failed; 2 = could not run; 0 = ok. Read every line, then the sheet.
- `--answer`: world point on top of the answering part at rest (Riffle card 05: `42,28,52`). Missing = unfinished look.
- `--edge`: world point at the figure's edge for slider ends; give twice for intensity 0 and 1. Default: `--answer`.
- Both also take a viewBox `x,y`. World points survive refits; reuse them.
- `--zoom <shot>`: 3x picture `hairline-<name>-<shot>.png`. Shots: `rest answer small small-answer low high dark light`.
- `--source`: adds the drawing beside rest.
- Accepts a built `hairline-<name>.html` too.

First run installs `playwright-core` in a user cache (`HAIRLINE_LOOK_CACHE` moves it); uses Chrome or Chromium; prints the install command if neither.

**By hand**, address parameters: `?w=240`, `?at=x,y` (viewBox), `?intensity=0..1`, `?theme=light|dark`, joined with `&`. Shots: rest; `at`; `w=240`; `w=240&at`; `intensity=0&at` edge; `intensity=1&at` edge; both themes with `at`. Window at least 800 × 900; wait 1.5s after load.

## Answer yes/no; fix every no
1. **Silhouette reads at 240px**: in `small`, point to each part's telling features (`concepts.md` 2). None visible = no.
2. **Rest is a composition**: not flat, empty or regular; a bright starting point.
3. **Answer falls off or spreads** from the pointer: not all at once, not one part alone.
4. **No flicker**: `still` = yes. `moving` only in answering shots = flicker loop; in all = ambient or endless loop, or a busy machine (rerun). Also read the hit test: rest/target pose only.
5. **Bright outside, dim inside**: silhouette + one crease, no vertical or sharp corners.
6. **Nothing shows through**: no far edge or guide across a near solid or plate.
7. **One highlight**: rest mark gives way to the pointer's choice; stroke or dot, never fill.
8. **Read-out** names the right part; `rest` at rest. `rest` while answering = `--answer` or hit test misses.
9. **Inside the frame** at both slider ends, strokes included. Rest covering under a quarter = too small (examples 36%).
10. **Both themes**: nothing vanishes or has a wrong color.
11. **No words**: no letter, digit, arrow, icon, except a mark or a glyph that is the subject.
12. **Clean page**: no error line, silent console.
13. **Empty state**: small, at rest, without read-out: clear what it would hold and that it holds none?
14. **With a source**: side by side, recognizable; parts and proportions from `source.md` all there.

Unsure of weight: compare with `node <skill folder>/look.mjs <skill folder>/examples/terrain.js --answer 30,90,0`.

## Without a browser
Answer from code, citing the line: rest values (2), falloff/stagger (3), hit test (4), paint order (6). At hand-over say it was **not looked at in a browser**. Never skip or guess.
