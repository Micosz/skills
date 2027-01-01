# skills

skill ของ Micosz สำหรับ Claude Code ทุกคำสั่งขึ้นต้นด้วย `wa-` (和 ภาษาญี่ปุ่น แปลว่าความกลมเกลียว)


ทุกคำสั่งคุยกับผู้ใช้เป็นภาษาไทย ไม่รู้จะใช้ตัวไหน พิมพ์ `/wa-help`

## Codex

รัน `python3 tools/build_codex.py` จาก root ของ repo เพื่อสร้างชุด Codex จากแพ็กเกจ Antigravity ที่รวม dependencies ไว้แล้ว คัดลอกโฟลเดอร์ wa-* จาก `dist/codex/skills/` ไปยัง `~/.codex/skills/` และ `dist/codex/wa-resources/` ไปยัง `~/.codex/wa-resources/` สำรองของเดิมก่อนอัปเดต รวมกฎจาก `rules/micosz.md` ใน `~/.codex/AGENTS.md` โดยรักษาคำสั่งส่วนตัวเดิม เริ่มแชตใหม่แล้วพิมพ์ `$wa-help` หรือ `$wa-code review-end-to-end-my`

ถ้าแก้ต้นฉบับ ให้รัน `python3 tools/build.py` แล้ว `python3 tools/build_antigravity.py` ก่อนสร้างชุด Codex ใหม่ เอกสาร Matt Pocock ที่กู้คืนใน vendors มาจาก [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) ตาม LICENSE ที่แนบไว้

## ติดตั้ง

**ให้ AI ลงให้ (Mac และ Windows):** เปิด Claude Code ในเครื่องใหม่ แล้ววางข้อความนี้

```text
ติดตั้ง https://github.com/Micosz/skills ให้หน่อย: clone ไปที่ ~/micosz-skills (ถ้ามีแล้วให้ git pull) อ่าน install.sh แล้วรันด้วย bash บน Windows ให้ใช้ Git Bash ถ้าขาด git ให้บอกวิธีลงก่อน เสร็จแล้วตรวจว่ามี ~/.claude/micosz.md และบรรทัด @micosz.md ใน ~/.claude/CLAUDE.md และตรวจว่าบัญชี Claude ที่ล็อกอินอยู่มี skill wa-help แล้วรายงานว่ามีอะไรลงไม่สำเร็จ
```

**ลงเอง:** ต้องมี Git (Windows รันใน Git Bash)

```bash
git clone https://github.com/Micosz/skills.git ~/micosz-skills
bash ~/micosz-skills/install.sh
```

`install.sh` ติดตั้งแค่กฎส่วนตัวจาก `rules/micosz.md` โดยไม่ทับ `CLAUDE.md` เดิม รันซ้ำได้ ส่วน skill และ plugin อยู่ในบัญชี claude.ai จึงตามไปเองเมื่อล็อกอินบัญชีเดิม

**ใช้คำสั่ง `claude` ใน Terminal:** Terminal ไม่เห็น skill จากบัญชี ให้รัน `bash ~/micosz-skills/install.sh --terminal` เพื่อลง `wa-` และ plugin ในเครื่องด้วย (ต้องมี Claude Code CLI) แต่แอป Claude บนเครื่องนั้นจะแสดง skill ซ้ำสองชุด

**แก้กฎแล้ว:** แก้ `rules/micosz.md` แล้ว push จากนั้นให้แต่ละเครื่อง `git pull` และรัน `install.sh` ใหม่ repo นี้เป็น public ห้ามใส่ token รหัสผ่าน หรือข้อมูลส่วนตัว

**แก้ skill แล้ว:** ไฟล์ที่ AI อ่านเขียนเป็นอังกฤษสั้นที่สุด (ฉบับไทยเต็มอยู่ใน branch `backup/thai-full`) แก้ไฟล์ `MODE.md` ในโหมดที่ต้องการ ส่วนชื่อและคำอธิบายโหมดอยู่ใน `tools/commands.json` แล้วรัน `python3 tools/build.py && python3 tools/build_antigravity.py` เพื่อสร้างตารางโหมด รายการคำสั่ง โฟลเดอร์ `antigravity/` และ README ใหม่ แล้วสร้าง ZIP ใหม่ไปอัปโหลดทับในบัญชีตามหัวข้อ "ใช้บน claude.ai" หรือรัน `./install.sh --terminal` (สำหรับ Terminal) หรือ `./install-antigravity.sh` (สำหรับ Gemini Antigravity)

skill ของ Matt ที่ตั้งให้คนสั่งเอง (grill-me, to-spec, to-tickets ฯลฯ) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของโหมดของ matt (MIT ดู `LICENSE-mattpocock`) Hairline ไม่มี plugin จึงคัดลอก skill มาไว้ในโหมดของ hairline (MIT ดู `LICENSE-hairline`) ส่วนของ unslop, hallmark, egm, claude เป็นทางลัดไปยัง plugin ต้นทาง ไม่ได้คัดลอกไฟล์มา

## ใช้บน Gemini Antigravity

โฟลเดอร์ `antigravity/` แปลงทุกคำสั่ง ทุกโหมด และกฎส่วนตัว (`rules/micosz.md` → `antigravity/rules/AGENTS.md`) เป็น Native Global Plugin ของ **Gemini Antigravity** พร้อมรวม upstream dependencies (Matt Pocock, Google EGM, Hallmark, Unslop, Hairline และ Antigravity Setup) ไว้ใน `antigravity/vendors/` เรียบร้อย ใช้ได้ครบทั้ง 10 คำสั่ง 39 โหมดกับทุกโปรเจกต์โดยไม่ต้องมี Claude Code CLI:

```bash
git clone https://github.com/Micosz/skills.git
cd skills && ./install-antigravity.sh
```

หรือบอก Gemini Antigravity ในเครื่องนั้นว่า `"clone https://github.com/Micosz/skills.git แล้วรัน install-antigravity.sh ให้หน่อย"` จากนั้นพิมพ์ `/wa-help` หรือ `wa-help` ในแชตได้เลย

## ใช้บน claude.ai (เว็บ แอป และ Cowork)

```bash
python3 tools/build_zips.py
```

ได้ไฟล์ ZIP 10 ไฟล์ใน `dist/claude-ai/` แล้วไปที่ claude.ai → Customize → Skills → + → Create skill → Upload a skill อัปโหลดทีละไฟล์ (ต้องเปิด Settings → Capabilities → Code execution / Create and edit files ไว้ก่อน)

บน claude.ai ใช้ได้เต็มที่: `wa-interview`, `wa-learn`, `wa-help`, รายงาน Word ไทยใน `wa-docs` และการเขียน spec ใน `wa-plan` ส่วนโหมดที่ต้องใช้ plugin อื่น (Hallmark, Unslop, EGM, skill ของ Matt บางตัว) หรือ git/GitHub ให้ใช้ใน Claude Code

<!-- commands -->

มีคำสั่ง 10 ตัว พิมพ์คำสั่งตามด้วยสิ่งที่อยากทำ แล้วมันจะเลือกโหมดให้เอง เช่น `/wa-ui แก้หน้า landing ให้ดูไม่เหมือน AI ทำ`

- **แค่อยากคุยให้เรื่องชัด:** `/wa-interview`
- **อยากให้วางแผนครบจนได้ spec และ issue:** `/wa-plan`
- **Ponytail แยกไว้ต่างหาก ไม่อยู่ใน wa-:** มันเปิดตัวเองทุก session ใช้คำสั่งของมันตรงๆ เช่น `/ponytail:ponytail-review`

| คำสั่ง | ใช้ตอน |
|---|---|
| `/wa-help` | **ช่วยเหลือ:** ไม่รู้จะใช้คำสั่งไหน เล่างานที่จะทำ แล้วจะแนะนำคำสั่งและโหมดที่ตรงให้ |
| `/wa-interview` | **คุยอย่างเดียว:** ให้ Claude ซักถามเราจนเรื่องชัด ไม่เขียน spec ไม่สร้าง issue ไม่แก้โค้ด |
| `/wa-plan` | **วางแผนครบสาย:** ซักถาม แล้วเขียน spec แตกเป็น issue, ค้นคว้าก่อนวางแผน, ทำต้นแบบลองไอเดีย, คัดแยก issue |
| `/wa-arch` | **ออกแบบโครงสร้างระบบ:** เขียนเอกสารออกแบบระบบแล้วให้ AI ตัวใหม่รีวิว (EGM) ปรับโครงสร้างโค้ด และวาดแผนภาพระบบทั่วไปหรือ AWS ด้วย draw.io |
| `/wa-ui` | **หน้าตาเว็บและภาพประกอบ:** ทำเว็บอลังการ 3D และ scroll animation (ค่าเริ่มต้น) หรือแบบเรียบ แก้ รื้อ ให้คะแนนหน้าเว็บ (Hallmark, Unslop) และวาดภาพลายเส้นที่ขยับตามเมาส์ (Hairline) |
| `/wa-code` | **เขียนโค้ดและแก้บั๊ก:** เขียนโค้ดตาม issue หรือ spec จนเป็น PR แก้บั๊ก และรีวิวแผนหรือโค้ดตั้งแต่ต้นจนจบ |
| `/wa-optimize` | **ปรับโปรเจกต์:** ทำให้เร็วและเบาลง ลบโค้ดที่ไม่ใช้ ตรวจความปลอดภัยเฉพาะโฟลเดอร์ที่เสี่ยง และจัดโฟลเดอร์ วิเคราะห์ก่อนแล้วถามครั้งเดียว |
| `/wa-docs` | **เอกสาร:** รายงาน Word ภาษาไทย, README ทุกโฟลเดอร์, ตรวจเอกสารกับโค้ดว่าตรงกัน, สรุปส่งต่องาน |
| `/wa-learn` | **เรียนรู้:** ให้ Claude สอนเรื่องที่อยากรู้ หรือสร้างแบบฝึกหัด |
| `/wa-setup` | **ตั้งค่าโปรเจกต์:** ตั้ง hook กันคำสั่ง git อันตราย, ตรวจโค้ดก่อน commit, แนะนำ automation |

ถ้าอยากเจาะจงโหมด พิมพ์ชื่อโหมดต่อท้าย เช่น `/wa-ui fix-ai-look-unslop`

## เลือกโหมดของ /wa-ui ตัวไหน
- **หน้าใหม่ หรืออยากได้ 3D และ scroll animation (ค่าเริ่มต้น):** `new-page-wow-my`
- **หน้าใหม่แบบเรียบ:** `new-page-hallmark` หรือทำครบสายด้วย `new-page-full-flow-my`
- **หน้าเดิมที่ดูเหมือน AI ทำ:** `fix-ai-look-unslop` หรือทำครบสายด้วย `fix-page-full-flow-my`
- **อยากรื้อหน้าเดิมทั้งหน้า:** `rebuild-page-hallmark`
- **อยากได้ภาพลายเส้นที่ขยับตามเมาส์:** `line-art-from-idea-hairline` หรือแปลง SVG เดิมด้วย `line-art-from-svg-hairline`
- ห้ามใช้ Hallmark กับ Unslop บนหน้าเดียวกันในรอบเดียว เพราะต่างคนต่างเลือกทิศทางดีไซน์ ส่วน Hairline ใช้ร่วมกับตัวไหนก็ได้

## ศัพท์ที่เจอบ่อย

| คำ | ความหมาย |
|---|---|
| issue | งานย่อยหนึ่งชิ้นที่จดไว้บน GitHub ติดตามได้ว่าทำหรือยัง |
| spec | เอกสารบอกว่าต้องสร้างอะไร ทำงานยังไง |
| PR (pull request) | คำขอรวมโค้ดจาก branch ของเราเข้า branch หลัก ให้คนอื่นรีวิวก่อน |
| branch | สำเนาโค้ดแยกไว้ทำงาน ไม่กระทบตัวหลัก |
| commit | การบันทึกจุดเปลี่ยนของโค้ดหนึ่งครั้ง |
| TDD | เขียนเทสต์ก่อน แล้วค่อยเขียนโค้ดให้เทสต์ผ่าน |
| regression test | เทสต์ที่กันบั๊กเดิมไม่ให้กลับมาอีก |
| refactor | จัดโค้ดใหม่ให้อ่านง่ายขึ้น โดยไม่เปลี่ยนการทำงาน |
| subagent | AI ผู้ช่วยตัวแยกที่ Claude ส่งไปทำงานย่อย |
| token | หน่วยนับข้อความที่ AI อ่านและเขียน ยิ่งมากยิ่งแพงและช้า |
| hook | คำสั่งที่ Claude Code รันเองอัตโนมัติเมื่อเกิดเหตุการณ์ที่ตั้งไว้ |
| MCP server | ตัวเชื่อมที่ให้ Claude ใช้เครื่องมือหรือข้อมูลภายนอก |
| pre-commit | การตรวจที่รันเองทุกครั้งก่อน commit |
| typecheck | ตรวจว่าชนิดข้อมูลในโค้ดถูกต้อง (TypeScript) |
| triage | คัดแยกงานที่เข้ามาว่าจะทำ ไม่ทำ หรือต้องถามเพิ่ม |
| prototype | ต้นแบบทิ้งได้ ทำไว้ลองไอเดียเฉยๆ |
| design doc | เอกสารออกแบบระบบ เขียนก่อนเริ่มโค้ด |
| ADR | บันทึกการตัดสินใจสำคัญ ว่าเลือกอะไรเพราะอะไร |
| GLOSSARY.md | ไฟล์อภิธานศัพท์ของโปรเจกต์ |
| handoff / retro | ส่งต่องานให้ตัวถัดไป / ทบทวนว่าควรปรับอะไร |
| SVG | ไฟล์รูปแบบเวกเตอร์ ขยายเท่าไหร่ก็ไม่แตก |
| isometric | ภาพสามมิติมุมเอียงแบบแผนผัง |
| hero | ส่วนบนสุดของหน้าเว็บ มักมีภาพใหญ่กับหัวข้อหลัก |

## โหมดทั้งหมด

### /wa-help = ช่วยเหลือ

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `find-which-skill-to-use-my` | ของเรา | ไม่รู้จะใช้คำสั่งไหน เล่างานที่จะทำ แล้วมันจะแนะนำคำสั่ง wa- ที่ตรงที่สุดให้ |

### /wa-interview = คุยอย่างเดียว

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `decide-then-questionnaire-matt` | Matt Pocock | ซักถามเรื่องที่ต้องตัดสินใจ ถ้าเราตัดสินใจเองไม่ได้ จะทำเป็นแบบสอบถามไปถามคนที่ตัดสินใจได้ |
| `until-plan-clear-matt` | Matt Pocock | ซักถามเราเรื่องแผนหรือไอเดียทีละข้อ จนทุกประเด็นชัด แค่คุยอย่างเดียว ไม่สร้างไฟล์ |
| `with-glossary-matt` | Matt Pocock | ซักถามเรื่องแผนจนชัด และระหว่างคุยจะจดศัพท์ของโปรเจกต์ลง GLOSSARY.md (อภิธานศัพท์) กับบันทึกการตัดสินใจสำคัญเป็น ADR (บันทึกว่าเลือกอะไรเพราะอะไร) ไม่เขียน spec ไม่สร้าง issue |

### /wa-plan = วางแผนครบสาย

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `feature-to-spec-and-issues-matt` | Matt Pocock | วางแผนฟีเจอร์ใหม่ครบสาย: ซักถามจนชัด → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร) → แตกเป็น issue (งานย่อยบน GitHub ที่ติดตามได้) |
| `sort-new-issues-matt` | Matt Pocock | คัดแยก issue ที่เข้ามาใหม่ (triage) ว่าจะทำ ไม่ทำ หรือต้องถามเพิ่ม แล้วแตกตัวที่รับทำเป็นงานย่อย |
| `spec-issues-plus-glossary-matt` | Matt Pocock | เหมือนตัววางแผนฟีเจอร์ แต่ระหว่างซักถามจะจดศัพท์ของโปรเจกต์ลง GLOSSARY.md (อภิธานศัพท์) และบันทึกการตัดสินใจสำคัญเป็น ADR (Architecture Decision Record = บันทึกว่าเลือกอะไรเพราะอะไร) |
| `split-big-project-matt` | Matt Pocock | งานใหญ่ที่ต้องทำหลายวันหรือหลาย session: วาดแผนที่ว่ามีเรื่องอะไรต้องตัดสินใจบ้าง แล้วแตกเป็น issue |
| `topic-then-spec-matt` | Matt Pocock | ค้นข้อมูลจากแหล่งที่เชื่อถือได้พร้อมอ้างอิง → ซักถามเรื่องแผน → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร) |
| `try-idea-prototype-matt` | Matt Pocock | ซักถามเรื่องที่ยังตัดสินใจเรื่องดีไซน์ไม่ได้ แล้วทำต้นแบบทิ้งได้ (prototype) มาลองดูก่อน |

### /wa-arch = ออกแบบโครงสร้างระบบ

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `auto-review-loop-egm` | Google EGM | EGM แบบอัตโนมัติ: รีวิวแล้วแก้วนซ้ำไปเรื่อยๆ จนเอกสารออกแบบผ่าน (ใช้ token เยอะ) |
| `design-doc-egm` | Google EGM | ออกแบบระบบแบบ EGM ของ Google ครบทั้งสาย: ระดมไอเดีย → เขียนเอกสารออกแบบ (design doc) → ให้ AI ตัวใหม่ที่ไม่รู้บริบทรีวิว → แก้ตาม ถ้าเคยเริ่มไว้แล้วจะทำต่อจากขั้นที่ค้าง (EGM = Elephant-Goldfish Model ช้าง = ตัวที่รู้เรื่องเยอะ ปลาทอง = ตัวที่ไม่รู้อะไรเลย) |
| `draw-architecture-my` | ของเรา | วาดหรือแก้แผนภาพระบบทั่วไป on-premise, hybrid และ AWS เป็นไฟล์ draw.io ที่แก้ต่อได้ |
| `improve-code-structure-matt` | Matt Pocock | สแกนโค้ดหาจุดที่โครงสร้างควรปรับให้ดีขึ้น ทำรายงานเป็นหน้าเว็บ แล้วแตกจุดที่เราเลือกเป็น issue (งานย่อยบน GitHub) |
| `quick-check-egm` | Google EGM | EGM แบบย่อ 5 ขั้น สำหรับงานเล็ก เช่นแก้ spec นิดหน่อย refactor (จัดโค้ดใหม่โดยไม่เปลี่ยนการทำงาน) หรือแก้บั๊ก |

### /wa-ui = หน้าตาเว็บและภาพประกอบ

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `fix-ai-look-unslop` | Unslop | แก้หน้าเว็บเดิมที่ดูเหมือน AI ทำ (เช่นไล่สีม่วง เงาเรือง emoji เต็มไปหมด) ให้มีเอกลักษณ์ โดยไม่ต้องรื้อทั้งหน้า |
| `fix-page-full-flow-my` | ของเรา | สายแก้หน้าเว็บเดิมครบในคำสั่งเดียว: Unslop แก้หน้าที่ดูเหมือน AI ทำ → ถามว่าเอาภาพ Hairline ไหม |
| `line-art-from-idea-hairline` | Hairline | วาดภาพประกอบลายเส้นมุมมองสามมิติเอียง (isometric) ที่ขยับตามเมาส์ จากไอเดียของเรา ได้เป็นไฟล์ HTML ไฟล์เดียว เหมาะทำภาพใหญ่หน้าแรกเว็บ (hero) |
| `line-art-from-svg-hairline` | Hairline | แปลงไฟล์รูปเวกเตอร์ (SVG) ที่มีอยู่ เช่นโลโก้หรือไอคอน ให้เป็นภาพลายเส้นแบบ Hairline ที่ขยับตามเมาส์ |
| `new-page-full-flow-my` | ของเรา | สายออกแบบหน้าเว็บใหม่ครบในคำสั่งเดียว: Hallmark สร้างหน้า → ถามว่าเอาภาพ Hairline ไหม → Hallmark ตรวจซ้ำ |
| `new-page-hallmark` | Hallmark | สร้างหน้าเว็บใหม่ให้ดูเหมือนนักออกแบบทำ ไม่ใช่หน้าตาจืดๆ แบบที่ AI ชอบทำ (ใช้กับหน้าใหม่เท่านั้น) |
| `new-page-wow-my` | ของเรา | (ค่าเริ่มต้น) ทำหน้าเว็บอลังการด้วย 3D และแอนิเมชันตามการเลื่อนหน้าจอ ทั้งหน้าใหม่และเพิ่มลูกเล่นให้หน้าเดิม |
| `rebuild-page-hallmark` | Hallmark | รื้อโครงหน้าเว็บเดิมแล้วออกแบบใหม่ทั้งหน้า แต่เก็บเนื้อหาและแบรนด์ไว้เหมือนเดิม |
| `score-page-hallmark` | Hallmark | ให้คะแนนหน้าเว็บเดิมว่าดูเหมือน AI ทำตรงไหนบ้าง ได้รายงานอย่างเดียว ไม่แก้ไฟล์ |

### /wa-code = เขียนโค้ดและแก้บั๊ก

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `find-fix-bug-to-pr-matt` | Matt Pocock | หาสาเหตุบั๊กทีละขั้น แก้ แล้วเขียนเทสต์กันบั๊กกลับมา (regression test) แล้วเขียน PR |
| `issues-to-pr-matt` | Matt Pocock | เขียนโค้ดตาม issue หรือ spec แบบเขียนเทสต์ก่อน (TDD) แล้วรีวิวโค้ด แล้วเขียนคำอธิบาย PR (pull request = คำขอรวมโค้ดเข้า branch หลัก) |
| `issues-to-pr-secure-check-matt` | Matt Pocock | เขียนโค้ดตาม issue → ตรวจช่องโหว่ความปลอดภัย (security review) → เขียน PR |
| `issues-to-pr-with-setup-guide-matt` | Matt Pocock | เขียนโค้ดตาม issue → ทำสคริปต์ถามตอบ (wizard) พาเราทำขั้นตอนที่คนต้องทำเอง เช่นใส่ API key → เขียน PR |
| `review-end-to-end-my` | ของเรา | รีวิวแผน spec, PR, diff หรือโค้ดแบบ Scrutinize ตรวจความจำเป็นและไล่พฤติกรรมจริงพร้อมหลักฐาน |
| `spec-to-pr-parallel-matt` | Matt Pocock | ทำทั้ง spec ทีเดียว โดยแบ่งงานให้ AI ผู้ช่วยหลายตัว (subagent) ทำพร้อมกันบน branch เดียว แล้วเขียน PR |
| `ts-tests-to-shoehorn-matt` | Matt Pocock | เฉพาะ TypeScript: เปลี่ยนไฟล์เทสต์ที่ใช้ `as` บังคับชนิดข้อมูล (type assertion) ไปใช้ไลบรารี shoehorn ซึ่งปลอดภัยกว่า |

### /wa-docs = เอกสาร

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `check-docs-match-code-egm` | Google EGM | ตรวจว่าเอกสารออกแบบกับโค้ดจริงยังตรงกันไหม (drift = เอกสารกับโค้ดค่อยๆ เพี้ยนออกจากกัน) ได้รายงานจุดที่ไม่ตรง |
| `handoff-and-retro-matt` | Matt Pocock | สรุปงานใน session นี้เป็นเอกสารส่งต่อ (handoff) ให้ AI ตัวต่อไปทำต่อได้ แล้วทบทวน (retro) ว่าควรปรับการตั้งค่าอะไร |
| `thai-word-report-my` | ของเรา | ทำรายงาน Word ภาษาไทยที่แก้ไขต่อได้ แบบหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) ใส่ตัวคั่นคำล่องหน (U+200B) ให้ตัดบรรทัดภาษาไทยสวย และตรวจให้แล้ว |
| `write-folder-readmes-egm` | Google EGM | เขียนไฟล์ README.md (ไฟล์อธิบายว่าโฟลเดอร์นี้มีอะไร) ให้ทุกโฟลเดอร์ในส่วนของโปรเจกต์ที่เลือก |

### /wa-learn = เรียนรู้

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `make-exercises-matt` | Matt Pocock | สร้างโฟลเดอร์แบบฝึกหัด มีโจทย์ เฉลย และคำอธิบาย เหมาะกับคนทำคอร์สสอนเขียนโค้ด |
| `teach-me-a-topic-matt` | Matt Pocock | ให้ Claude สอนเรื่องที่อยากรู้ต่อเนื่องหลาย session และถ้างงตรงไหน จะอธิบายใหม่ให้ง่ายขึ้น |

### /wa-setup = ตั้งค่าโปรเจกต์

| โหมด | ของ | ทำอะไร |
|---|---|---|
| `all-git-safety-matt` | Matt Pocock | ตั้งค่าความปลอดภัยครบในคำสั่งเดียว: บล็อกคำสั่ง git อันตราย → ตั้งตรวจโค้ดก่อน commit |
| `block-risky-git-matt` | Matt Pocock | ติดตั้ง hook ให้ Claude Code ไม่ยอมรันคำสั่ง git อันตราย เช่น push, reset --hard, branch -D (คำสั่งที่ทำโค้ดหายหรือส่งขึ้นเซิร์ฟเวอร์) |
| `pre-commit-checks-matt` | Matt Pocock | ตั้งให้ทุกครั้งที่ commit จะจัดรูปแบบโค้ด (Prettier) ตรวจชนิดข้อมูล (typecheck) และรันเทสต์ก่อน ใช้ Husky กับ lint-staged |
| `suggest-automations-claude` | Anthropic | ของ Anthropic: อ่านโปรเจกต์แล้วแนะนำว่าควรเพิ่ม hook (คำสั่งที่รันเองอัตโนมัติ), subagent, skill, plugin หรือ MCP server (ตัวเชื่อมเครื่องมือภายนอก) อะไร อ่านอย่างเดียว |
