# Thai Word report
Topic, notes or attachment -> editable DOCX with invisible U+200B breaks at Thai word boundaries. Pick layout from wording; explicit layout wins. Never invent authors, results or metadata.

**Setup**: Python with `python-docx` + `lxml` (else a separate venv, never system Python). Node where `Intl.Segmenter.supportedLocalesOf(['th'])` returns `th`. `<mode>` = this folder's full path. Output goes in the user's folder, never here. Sample: `examples/sample-content.json`.

**U+200B**: own text run with Arial, no-proofing, Thai language tag; visible text keeps its font. Breaks in prose, lists, cells; keep spaces, punctuation, URLs, numbers. Visible in Word via Home > Paragraph > ¶.
**Every delivery must pass `finish_word.py --check` on the exact final file**, also files from other tools/templates and after any later edit. Need `missing=0 malformed=0 duplicates=0`. One word or English only can have 0 breaks. PDFs can't prove it.

## New document
Write a UTF-8 JSON plan, then build (finishes + verifies itself):
```json
{"title":"คู่มือค้นหาห้องเรียน","blocks":[["h1","จุดเริ่มต้น"],["p","การค้นหาข้อมูลห้องเรียนเริ่มจากชื่ออาคารและหมายเลขห้อง"]]}
```
```sh
"<python>" -B "<mode>/scripts/create_report.py" content.json "รายงาน.docx" --node "<node>"
```
- Ordinary / "แบบ CS301": default, 1 column (`assets/starter.docx`: 2.54 cm margins, 16 pt TH SarabunPSK, Thai Distributed, 1.27 cm indent, 9 pt spacing). `cover: true` for chapter reports needing a cover.
- "Paper" / "บทความวิจัย" / "แบบ X-AMR" / "แบบ CS374": `--profile paper`, 2 columns (`assets/paper.docx`); title, byline, abstract, keywords full width.
- Optional fields: `authors` (name/list), `details`, `subtitle`, `abstract` (text/paragraphs), `keywords`.
- Blocks: `h1 h2 h3 p item caption ref`, `["table",[[...],[...]]]`, `["image","/path.png","caption"]`, `["page"]`, `["column"]`, `["section",1,"continuous"]` (wide figure/table), `["section",2,"continuous"]` (back to columns).
- 2 columns in an ordinary report: `--columns 2`.
- Copy another DOCX's geometry: `--inspect-layout file.docx`, then `--layout-from file.docx` with `["next"]` at matching boundaries. Full covers, auto contents, special furniture: clone the template with a docx skill, then finish below.
- docx skill available: render pages for a visual check (TH SarabunPSK installed for true line breaks). Else skip and say so.

## Existing DOCX / other generator
Only inserting U+200B: keep layout, fonts, text. Save to a new file. Alignment change also asked: first `scripts/format_thai.py`, inspect `--list`, target those paragraphs.
```sh
"<python>" -B "<mode>/scripts/finish_word.py" draft.docx "พร้อมส่ง.docx" --node "<node>"
"<python>" -B "<mode>/scripts/finish_word.py" "พร้อมส่ง.docx" --check --node "<node>"
```
Return the DOCX; give the marker count if asked about the character.
