# skills

skill ของ Micosz สำหรับ Claude Code ทุกคำสั่งขึ้นต้นด้วย `wa-` (和 ภาษาญี่ปุ่น แปลว่าความกลมเกลียว)

รูปแบบชื่อ: `wa-[ใช้ทำอะไร]-[ทำอะไร]-[เจ้าของ]` ชื่อเจ้าของอยู่ท้ายสุด ถ้าเมนูตัดชื่อ จะโดนตัดแค่ชื่อเจ้าของ ไม่รู้จะใช้ตัวไหน พิมพ์ `/wa-help-find-which-skill-to-use-my`

ทุกคำสั่งคุยกับผู้ใช้เป็นภาษาไทย

## ติดตั้ง

```bash
claude plugin marketplace add Micosz/skills
claude plugin install wa@micosz
```

คำสั่งที่ใช้ skill ของคนอื่น ต้องติดตั้ง plugin ต้นทางด้วย:

```bash
claude plugin install mattpocock-skills@micosz   # wa-*-matt
claude plugin install ponytail@micosz            # wa-*-ponytail
claude plugin install unslop@micosz              # wa-*-unslop
claude plugin install egm@micosz                 # wa-*-egm
claude plugin marketplace add Nutlope/hallmark && claude plugin install hallmark@hallmark   # wa-*-hallmark
claude plugin install claude-code-setup@anthropic-plugin-directory   # wa-*-claude
```

skill ของ Matt ที่ตั้งให้คนสั่งเอง (grill-me, to-spec, to-tickets ฯลฯ) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของคำสั่งของ matt (MIT ดู `LICENSE-mattpocock`) Hairline ไม่มี plugin จึงคัดลอก skill มาไว้ในคำสั่งของ hairline (MIT ดู `LICENSE-hairline`) ส่วนของ ponytail, unslop, hallmark, egm, claude เป็นทางลัดไปยัง plugin ต้นทาง ไม่ได้คัดลอกไฟล์มา


## เลือกเครื่องมือหน้าตาเว็บ (wa-ui) ตัวไหน

- **หน้าใหม่:** `/wa-ui-new-page-hallmark` หรือทำครบทั้งสายด้วย `/wa-ui-new-page-full-flow-my`
- **หน้าเดิมที่ดูเหมือน AI ทำ:** `/wa-ui-fix-ai-look-unslop` หรือทำครบทั้งสายด้วย `/wa-ui-fix-page-full-flow-my`
- **อยากรื้อหน้าเดิมทั้งหน้า:** `/wa-ui-rebuild-page-hallmark`
- **อยากได้ภาพประกอบเส้นที่ขยับตามเมาส์:** `/wa-ui-line-art-from-idea-hairline` หรือแปลง SVG เดิมด้วย `/wa-ui-line-art-from-svg-hairline`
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

### wa-help = ช่วยเหลือ / ดูข้อมูล

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-help-find-which-skill-to-use-my` | ของเรา | ไม่รู้จะใช้คำสั่งไหน เล่างานที่จะทำ แล้วมันจะแนะนำคำสั่ง wa- ที่ตรงที่สุดให้ |
| `/wa-help-show-commands-ponytail` | Ponytail | ดูสรุปวิธีใช้ Ponytail ว่ามีระดับ (lite, full, ultra) และคำสั่งอะไรบ้าง |
| `/wa-help-show-token-savings-ponytail` | Ponytail | ดูผลทดสอบว่า Ponytail ช่วยลดโค้ด ลดค่าใช้จ่าย (token = หน่วยนับข้อความที่ AI อ่านและเขียน ยิ่งมากยิ่งแพง) และเร็วขึ้นแค่ไหน |

### wa-plan = วางแผน

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-plan-ask-me-until-plan-clear-matt` | Matt Pocock | ให้ Claude ซักถามเราเรื่องแผนงานทีละข้อ จนทุกประเด็นชัด ก่อนเริ่มลงมือ |
| `/wa-plan-feature-to-spec-and-issues-matt` | Matt Pocock | วางแผนฟีเจอร์ใหม่ครบสาย: ซักถามจนชัด → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร) → แตกเป็น issue (งานย่อยบน GitHub ที่ติดตามได้) |
| `/wa-plan-spec-issues-plus-glossary-matt` | Matt Pocock | เหมือนตัววางแผนฟีเจอร์ แต่ระหว่างซักถามจะจดศัพท์ของโปรเจกต์ลง GLOSSARY.md (อภิธานศัพท์) และบันทึกการตัดสินใจสำคัญเป็น ADR (Architecture Decision Record = บันทึกว่าเลือกอะไรเพราะอะไร) |
| `/wa-plan-split-big-project-matt` | Matt Pocock | งานใหญ่ที่ต้องทำหลายวันหรือหลาย session: วาดแผนที่ว่ามีเรื่องอะไรต้องตัดสินใจบ้าง แล้วแตกเป็น issue |
| `/wa-plan-try-idea-prototype-matt` | Matt Pocock | ซักถามเรื่องที่ยังตัดสินใจเรื่องดีไซน์ไม่ได้ แล้วทำต้นแบบทิ้งได้ (prototype) มาลองดูก่อน |

### wa-decide = ตัดสินใจ

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-decide-make-questionnaire-matt` | Matt Pocock | ซักถามเรื่องที่ต้องตัดสินใจ แล้วถ้าเราตัดสินใจเองไม่ได้ จะทำเป็นแบบสอบถามไปถามคนที่ตัดสินใจได้ |

### wa-research = ค้นคว้า

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-research-topic-then-spec-matt` | Matt Pocock | ค้นข้อมูลจากแหล่งที่เชื่อถือได้พร้อมอ้างอิง → ซักถามเรื่องแผน → เขียน spec (เอกสารบอกว่าต้องสร้างอะไร) |

### wa-ui = หน้าตาเว็บและภาพประกอบ

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-ui-fix-ai-look-unslop` | Unslop | แก้หน้าเว็บเดิมที่ดูเหมือน AI ทำ (เช่นไล่สีม่วง เงาเรือง emoji เต็มไปหมด) ให้มีเอกลักษณ์ โดยไม่ต้องรื้อทั้งหน้า |
| `/wa-ui-fix-page-full-flow-my` | ของเรา | สายแก้หน้าเว็บเดิมครบในคำสั่งเดียว: Unslop แก้หน้าที่ดูเหมือน AI ทำ → ถามว่าเอาภาพ Hairline ไหม |
| `/wa-ui-line-art-from-idea-hairline` | Hairline | วาดภาพประกอบลายเส้นมุมมองสามมิติเอียง (isometric) ที่ขยับตามเมาส์ จากไอเดียของเรา ได้เป็นไฟล์ HTML ไฟล์เดียว เหมาะทำภาพใหญ่หน้าแรกเว็บ (hero) |
| `/wa-ui-line-art-from-svg-hairline` | Hairline | แปลงไฟล์รูปเวกเตอร์ (SVG) ที่มีอยู่ เช่นโลโก้หรือไอคอน ให้เป็นภาพลายเส้นแบบ Hairline ที่ขยับตามเมาส์ |
| `/wa-ui-new-page-full-flow-my` | ของเรา | สายออกแบบหน้าเว็บใหม่ครบในคำสั่งเดียว: Hallmark สร้างหน้า → ถามว่าเอาภาพ Hairline ไหม → Hallmark ตรวจซ้ำ |
| `/wa-ui-new-page-hallmark` | Hallmark | สร้างหน้าเว็บใหม่ให้ดูเหมือนนักออกแบบทำ ไม่ใช่หน้าตาจืดๆ แบบที่ AI ชอบทำ (ใช้กับหน้าใหม่เท่านั้น) |
| `/wa-ui-rebuild-page-hallmark` | Hallmark | รื้อโครงหน้าเว็บเดิมแล้วออกแบบใหม่ทั้งหน้า แต่เก็บเนื้อหาและแบรนด์ไว้เหมือนเดิม |
| `/wa-ui-score-page-hallmark` | Hallmark | ให้คะแนนหน้าเว็บเดิมว่าดูเหมือน AI ทำตรงไหนบ้าง ได้รายงานอย่างเดียว ไม่แก้ไฟล์ |

### wa-arch = ออกแบบโครงสร้างระบบ (architecture)

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-arch-auto-review-loop-egm` | Google EGM | EGM แบบอัตโนมัติ: รีวิวแล้วแก้วนซ้ำไปเรื่อยๆ จนเอกสารออกแบบผ่าน (ใช้ token เยอะ) |
| `/wa-arch-design-doc-egm` | Google EGM | ออกแบบระบบแบบ EGM ของ Google ครบทั้งสาย: ระดมไอเดีย → เขียนเอกสารออกแบบ (design doc) → ให้ AI ตัวใหม่ที่ไม่รู้บริบทรีวิว → แก้ตาม ถ้าเคยเริ่มไว้แล้วจะทำต่อจากขั้นที่ค้าง (EGM = Elephant-Goldfish Model ช้าง = ตัวที่รู้เรื่องเยอะ ปลาทอง = ตัวที่ไม่รู้อะไรเลย) |
| `/wa-arch-improve-code-structure-matt` | Matt Pocock | สแกนโค้ดหาจุดที่โครงสร้างควรปรับให้ดีขึ้น ทำรายงานเป็นหน้าเว็บ แล้วแตกจุดที่เราเลือกเป็น issue (งานย่อยบน GitHub) |
| `/wa-arch-quick-check-egm` | Google EGM | EGM แบบย่อ 5 ขั้น สำหรับงานเล็ก เช่นแก้ spec นิดหน่อย refactor (จัดโค้ดใหม่โดยไม่เปลี่ยนการทำงาน) หรือแก้บั๊ก |

### wa-code = เขียนโค้ด

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-code-issues-to-pr-matt` | Matt Pocock | เขียนโค้ดตาม issue หรือ spec แบบเขียนเทสต์ก่อน (TDD) แล้วรีวิวโค้ด แล้วเขียนคำอธิบาย PR (pull request = คำขอรวมโค้ดเข้า branch หลัก) |
| `/wa-code-issues-to-pr-secure-check-matt` | Matt Pocock | เขียนโค้ดตาม issue → ตรวจช่องโหว่ความปลอดภัย (security review) → เขียน PR |
| `/wa-code-issues-to-pr-with-setup-guide-matt` | Matt Pocock | เขียนโค้ดตาม issue → ทำสคริปต์ถามตอบ (wizard) พาเราทำขั้นตอนที่คนต้องทำเอง เช่นใส่ API key → เขียน PR |
| `/wa-code-spec-to-pr-parallel-matt` | Matt Pocock | ทำทั้ง spec ทีเดียว โดยแบ่งงานให้ AI ผู้ช่วยหลายตัว (subagent) ทำพร้อมกันบน branch เดียว แล้วเขียน PR |
| `/wa-code-task-to-reviewed-pr-ponytail` | Ponytail | รับงานหนึ่งชิ้น → สร้าง branch → เขียนโค้ดและเทสต์ → เปิด PR บน GitHub → รีวิวและแก้วนซ้ำจนสะอาด (สูงสุด 10 รอบ) |
| `/wa-code-ts-tests-to-shoehorn-matt` | Matt Pocock | เฉพาะ TypeScript: เปลี่ยนไฟล์เทสต์ที่ใช้ `as` บังคับชนิดข้อมูล (type assertion) ไปใช้ไลบรารี shoehorn ซึ่งปลอดภัยกว่า |
| `/wa-code-write-least-code-ponytail` | Ponytail | โหมดเขียนโค้ดให้น้อยที่สุดที่ยังแก้ปัญหาได้ครบ แต่ยังเก็บการตรวจข้อมูล การจัดการ error และความปลอดภัยไว้ ช่วยประหยัด token |

### wa-debug = แก้บั๊ก

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-debug-find-fix-bug-to-pr-matt` | Matt Pocock | หาสาเหตุบั๊กทีละขั้น แก้ แล้วเขียนเทสต์กันบั๊กกลับมา (regression test) แล้วเขียน PR |

### wa-review = รีวิวโค้ด

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-review-list-shortcuts-ponytail` | Ponytail | ลิสต์ทุกจุดที่ Ponytail ทำแบบลัดไว้ก่อน (comment ที่ขึ้นต้นด้วย shortcut:) เป็นรายการหนี้ทางเทคนิคที่ต้องกลับมาทำ ไม่แก้ไฟล์ |
| `/wa-review-my-changes-ponytail` | Ponytail | รีวิวโค้ดที่เพิ่งแก้: ถูกไหม ปลอดภัยไหม รับคนใช้เยอะไหวไหม มีเทสต์ไหม เร็วพอไหม และมีบรรทัดที่ไม่จำเป็นไหม |
| `/wa-review-whole-repo-ponytail` | Ponytail | ตรวจทั้งโปรเจกต์: บั๊ก ช่องโหว่ จุดที่พังเมื่อคนใช้เยอะ โค้ดเสี่ยงที่ไม่มีเทสต์ จุดที่ช้า และโค้ดที่ลบทิ้งได้ ได้รายงานอย่างเดียว |

### wa-issue = จัดการ issue

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-issue-sort-new-issues-matt` | Matt Pocock | คัดแยก issue ที่เข้ามาใหม่ (triage) ว่าจะทำ ไม่ทำ หรือต้องถามเพิ่ม แล้วแตกตัวที่รับทำเป็นงานย่อย |

### wa-docs = เอกสาร

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-docs-check-docs-match-code-egm` | Google EGM | ตรวจว่าเอกสารออกแบบกับโค้ดจริงยังตรงกันไหม (drift = เอกสารกับโค้ดค่อยๆ เพี้ยนออกจากกัน) ได้รายงานจุดที่ไม่ตรง |
| `/wa-docs-thai-word-report-my` | ของเรา | ทำรายงาน Word ภาษาไทยที่แก้ไขต่อได้ แบบหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) ใส่ตัวคั่นคำล่องหน (U+200B) ให้ตัดบรรทัดภาษาไทยสวย และตรวจให้แล้ว |
| `/wa-docs-write-folder-readmes-egm` | Google EGM | เขียนไฟล์ README.md (ไฟล์อธิบายว่าโฟลเดอร์นี้มีอะไร) ให้ทุกโฟลเดอร์ในส่วนของโปรเจกต์ที่เลือก |

### wa-learn = เรียนรู้

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-learn-make-exercises-matt` | Matt Pocock | สร้างโฟลเดอร์แบบฝึกหัด มีโจทย์ เฉลย และคำอธิบาย เหมาะกับคนทำคอร์สสอนเขียนโค้ด |
| `/wa-learn-teach-me-a-topic-matt` | Matt Pocock | ให้ Claude สอนเรื่องที่อยากรู้ต่อเนื่องหลาย session และถ้างงตรงไหน จะอธิบายใหม่ให้ง่ายขึ้น |

### wa-session = จัดการ session

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-session-handoff-and-retro-matt` | Matt Pocock | สรุปงานใน session นี้เป็นเอกสารส่งต่อ (handoff) ให้ AI ตัวต่อไปทำต่อได้ แล้วทบทวน (retro) ว่าควรปรับการตั้งค่าอะไร |

### wa-setup = ตั้งค่าโปรเจกต์

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-setup-all-git-safety-matt` | Matt Pocock | ตั้งค่าความปลอดภัยครบในคำสั่งเดียว: บล็อกคำสั่ง git อันตราย → ตั้งตรวจโค้ดก่อน commit |
| `/wa-setup-block-risky-git-matt` | Matt Pocock | ติดตั้ง hook ให้ Claude Code ไม่ยอมรันคำสั่ง git อันตราย เช่น push, reset --hard, branch -D (คำสั่งที่ทำโค้ดหายหรือส่งขึ้นเซิร์ฟเวอร์) |
| `/wa-setup-pre-commit-checks-matt` | Matt Pocock | ตั้งให้ทุกครั้งที่ commit จะจัดรูปแบบโค้ด (Prettier) ตรวจชนิดข้อมูล (typecheck) และรันเทสต์ก่อน ใช้ Husky กับ lint-staged |
| `/wa-setup-suggest-automations-claude` | Anthropic | ของ Anthropic: อ่านโปรเจกต์แล้วแนะนำว่าควรเพิ่ม hook (คำสั่งที่รันเองอัตโนมัติ), subagent, skill, plugin หรือ MCP server (ตัวเชื่อมเครื่องมือภายนอก) อะไร อ่านอย่างเดียว |
