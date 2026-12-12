// Read a batch of run groups. Return insertion positions in Unicode code points
// so Python can preserve run styles even when there are supplementary characters.
const { readFileSync } = require("node:fs");
const mark = "\u200b";
if (!Intl.Segmenter.supportedLocalesOf(["th"]).length) {
  throw new Error("Thai dictionary segmentation requires a Node runtime with ICU.");
}
const segmenter = new Intl.Segmenter("th", { granularity: "word" });
const leftThai = /[\u0e01-\u0e3a\u0e40-\u0e4e]/u;
const rightThai = /[\u0e01-\u0e2e\u0e40-\u0e44]/u;

function newBoundaries(original) {
  const clean = original.replaceAll(mark, "");
  const existing = new Set();
  const codePoints = new Map();
  let offset = 0;
  let position = 0;
  for (const character of original) {
    if (character === mark) {
      existing.add(offset);
    } else {
      codePoints.set(offset, position);
      offset += character.length;
    }
    position++;
  }
  // Visible URLs and email addresses may themselves contain Thai words.
  const protectedSpans = [...clean.matchAll(/(?:https?:\/\/|www\.)[^\s<>]+|[\p{L}\p{M}\d._%+-]+@[\p{L}\p{M}\d.-]+\.[\p{L}\p{M}]{2,}/giu)];
  const breaks = [];
  for (const { index } of segmenter.segment(clean)) {
    if (index === 0 || existing.has(index)) continue;
    if (!leftThai.test(clean[index - 1]) || !rightThai.test(clean[index])) continue;
    if (protectedSpans.some(m => index > m.index && index < m.index + m[0].length)) continue;
    breaks.push(codePoints.get(index));
  }
  return breaks;
}

const strings = JSON.parse(readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify(strings.map(newBoundaries)));
