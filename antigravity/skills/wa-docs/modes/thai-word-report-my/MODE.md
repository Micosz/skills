---
name: thai-word-report-my
description: ทำรายงาน Word ภาษาไทยที่แก้ไขต่อได้ แบบหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) ใส่ตัวคั่นคำล่องหน (U+200B) ให้ตัดบรรทัดภาษาไทยสวย และตรวจให้แล้ว
---

## ภาษา
- คุยกับผู้ใช้เป็นภาษาไทยเสมอ และเขียนเนื้อหารายงานเป็นภาษาไทย เว้นแต่ผู้ใช้ขอภาษาอื่น
- ชื่อไฟล์ คำสั่ง และศัพท์เทคนิคใช้ภาษาอังกฤษได้
- ตอนคิดหรือทำงานภายในใช้ภาษาอะไรก็ได้

## เตรียมเครื่องมือ
- ต้องมี Python ที่มี `python-docx` และ `lxml` ถ้าไม่มี ให้สร้าง venv แยก (เช่นในโฟลเดอร์ชั่วคราว) แล้วติดตั้งในนั้น ห้ามติดตั้งลง Python ของระบบ
- ต้องมี Node ที่ `Intl.Segmenter.supportedLocalesOf(['th'])` คืนค่า `th` แล้วส่ง path ของ node ผ่าน `--node`
- สคริปต์อยู่ที่ `~/.gemini/config/plugins/wa/skills/wa-docs/modes/thai-word-report-my/scripts/` ตัวอย่างอยู่ที่ `~/.gemini/config/plugins/wa/skills/wa-docs/modes/thai-word-report-my/examples/` (มี `sample-content.json` ใช้ทดสอบ)
- บันทึกไฟล์ผลลัพธ์ในโฟลเดอร์ของงานผู้ใช้ ห้ามบันทึกไว้ในโฟลเดอร์ skill

# Word Report

Create the requested Word file from the user's topic, notes or attachment. The user only needs to say, for example, **“/wa-docs โหมด thai-word-report-my ทำเอกสารเรื่องการค้นหาห้องเรียนให้หน่อย”**. Choose the layout from the wording. Keep the title and sections relevant to the current work. Accept any explicit layout override.

## The invisible character

The character between these Thai words is literal U+200B: `ค้นหา​ข้อมูล`. In the Word files it belongs in its own text run. Only that invisible run uses Arial, Word’s no-proofing flag, and the Thai language tag. The visible Thai text keeps its own font and emphasis. Insert breaks at Thai word boundaries within prose, lists and text cells. Preserve visible spaces, punctuation, URLs and numbers. Word’s **Home → Paragraph → ¶** lets the reader inspect nonprinting marks. Their on-screen glyph depends on the Word version.

**Every delivery goes through the saved-DOCX check**, including work created by another document tool or from a user template. Counting occurrences alone misses unmarked paragraphs. The check looks for missing dictionary boundaries, inline or incorrectly styled markers, and duplicates. A single Thai word or English-only text can validly have zero breaks.

## New document

Use workspace Python with `python-docx` and `lxml` plus Node with Thai ICU support. Prepare a UTF-8 JSON plan from the user's content yourself. Use [the builder](scripts/create_report.py); it finishes and verifies the written Word package before publishing it. If a docx/Documents skill is available, use it to render the pages for a visual check (install TH SarabunPSK for faithful line breaks); otherwise skip rendering and say so.

```json
{"title":"คู่มือค้นหาห้องเรียน","blocks":[["h1","จุดเริ่มต้น"],["p","การค้นหาข้อมูลห้องเรียนเริ่มจากชื่ออาคารและหมายเลขห้อง"]]}
```

```sh
"<python>" -B "~/.gemini/config/plugins/wa/skills/wa-docs/modes/thai-word-report-my/scripts/create_report.py" content.json "รายงาน.docx" --node "<node>"
```

- **Ordinary report or “แบบ CS301”** uses the [one-column reference layout](assets/starter.docx). It has 2.54 cm margins, 16 pt TH SarabunPSK, direct Thai Distributed body alignment, a 1.27 cm first-line indent, and 9 pt before and after body paragraphs. Set `cover: true` for a chapter report that calls for a separate cover. A short note can start directly with the title and body.
- **“Paper”, “บทความวิจัย”, “แบบ X-AMR” or “แบบ CS374”** uses `--profile paper` and the [article layout](assets/paper.docx). Title, supplied byline, abstract and keywords occupy the full width. The main text then flows into two columns with a 0.635 cm gap. The 16 pt opening body uses a 235-twip first-line indent. Paragraphs use the reference’s Thai Distributed choice and Justify fallback. The abstract uses its own full-width paragraph style.
- Optional plan fields include `authors` (name or list), `details`, `subtitle`, `abstract` (text or paragraphs) and `keywords`. Use blocks `h1`, `h2`, `h3`, `p`, `item`, `caption`, `ref`, `["table", [[...], [...]]]` and `["image","/path/image.png","caption"]`. Do not invent authors, results, or missing metadata to fill these positions.
- For two columns in an ordinary report, add `--columns 2`. Short prose can start the right column at a chosen `["column"]`. Use `["section",1,"continuous"]` for a wide figure or table and `["section",2,"continuous"]` to return to columns. `["page"]` starts a new page. For geometry and manual breaks from another DOCX, inspect with `--inspect-layout file.docx`, generate with `--layout-from file.docx`, and place `["next"]` at corresponding boundaries. For full-fidelity covers, automatic contents, or specialized page furniture, clone the supplied template with the docx skill and finish the resulting file below.

## Existing DOCX, cloned template or another Word generator

When the request concerns **just inserting the invisible character**, preserve the supplied layout, fonts and visible text. Give the finalizer the actual saved draft and a new destination. It supports ordinary left-aligned paragraphs as well as justified prose and table cells. It preserves fields, hyperlinks, tabs, line breaks and section geometry. Use [the alignment tool](scripts/format_thai.py) first only when changing existing paragraph alignment is also requested; inspect `--list` and target those paragraphs.

```sh
"<python>" -B "~/.gemini/config/plugins/wa/skills/wa-docs/modes/thai-word-report-my/scripts/finish_word.py" draft.docx "พร้อมส่ง.docx" --node "<node>"
"<python>" -B "~/.gemini/config/plugins/wa/skills/wa-docs/modes/thai-word-report-my/scripts/finish_word.py" "พร้อมส่ง.docx" --check --node "<node>"
```

The [finalizer](scripts/finish_word.py) reopens the package, checks the original visible text, and checks literal U+200B positions with the [Thai segmenter](scripts/word_breaks.cjs). A correct final file reports `missing=0 malformed=0 duplicates=0`. If a later edit or conversion rewrites the DOCX, check that exact file again. Return the editable DOCX and, when the user asks about this character, the verified marker count. Rendered PDFs show the printed layout; they cannot validate invisible Word characters.
