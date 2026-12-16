# skills

skill ของ Micosz สำหรับ Claude Code ทุกคำสั่งขึ้นต้นด้วย `wa-` (和 ภาษาญี่ปุ่น แปลว่าความกลมเกลียว)

รูปแบบชื่อ: `wa-[ใช้ทำอะไร]-[เจ้าของ]-[สิ่งที่ทำ]` ไม่เกิน 28 ตัวอักษร เช่นพิมพ์ `/wa-design` จะเห็นเครื่องมือออกแบบของทุกเจ้า ไม่รู้จะใช้ตัวไหน พิมพ์ `/wa-help-my-find-skill`

ทุกคำสั่งคุยกับผู้ใช้เป็นภาษาไทย

## ติดตั้ง

```bash
claude plugin marketplace add Micosz/skills
claude plugin install wa@micosz
```

คำสั่งที่ใช้ skill ของคนอื่น ต้องติดตั้ง plugin ต้นทางด้วย:

```bash
claude plugin install mattpocock-skills@micosz   # wa-*-matt-
claude plugin install ponytail@micosz            # wa-*-ponytail-
claude plugin install unslop@micosz              # wa-*-unslop-
claude plugin install egm@micosz                 # wa-*-egm-
claude plugin marketplace add Nutlope/hallmark && claude plugin install hallmark@hallmark   # wa-*-hallmark-
claude plugin install claude-code-setup@anthropic-plugin-directory   # wa-*-claude-
```

skill ของ Matt ที่ตั้งให้คนสั่งเอง (grill-me, to-spec, to-tickets ฯลฯ) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของคำสั่งของ matt (MIT ดู `LICENSE-mattpocock`) Hairline ไม่มี plugin จึงคัดลอก skill มาไว้ในคำสั่งของ hairline (MIT ดู `LICENSE-hairline`) ส่วนของ ponytail, unslop, hallmark, egm, claude เป็นทางลัดไปยัง plugin ต้นทาง ไม่ได้คัดลอกไฟล์มา


## เลือกเครื่องมือดีไซน์ตัวไหน

- **หน้าใหม่:** `/wa-design-hallmark-build` หรือทำครบทั้งสายด้วย `/wa-design-my-new-page`
- **หน้าเดิมที่ดูเหมือน AI ทำ:** `/wa-design-unslop-fix-ui` หรือทำครบทั้งสายด้วย `/wa-design-my-fix-page`
- **อยากรื้อหน้าเดิมทั้งหน้า:** `/wa-design-hallmark-redesign`
- **อยากได้ภาพประกอบเส้นที่ขยับตามเมาส์:** `/wa-design-hairline-create` หรือแปลง SVG เดิมด้วย `/wa-design-hairline-adopt`
- ห้ามใช้ Hallmark กับ Unslop บนหน้าเดียวกันในรอบเดียว เพราะต่างคนต่างเลือกทิศทางดีไซน์ ส่วน Hairline ใช้ร่วมกับตัวไหนก็ได้

### wa-help = ช่วยเหลือ / ดูข้อมูล

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-help-my-find-skill` | ของเรา | ตัวช่วยเลือกคำสั่ง wa- ที่เหมาะกับงาน เล่าว่าจะทำอะไร แล้วจะแนะนำคำสั่งที่ตรงที่สุด |
| `/wa-help-ponytail-help` | Ponytail | Ponytail: quick reference for its levels, skills and commands. |
| `/wa-help-ponytail-savings` | Ponytail | Ponytail: show its measured savings in code, cost and speed. |

### wa-plan = วางแผน

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-plan-matt-big-project` | Matt Pocock | Map a large multi-session project, then break it into issues. |
| `/wa-plan-matt-grill` | Matt Pocock | Interview me relentlessly about a plan until every branch is resolved (grill-me). |
| `/wa-plan-matt-spec-glossary` | Matt Pocock | Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. |
| `/wa-plan-matt-spec-issues` | Matt Pocock | Plan a new feature: grill, write a spec, then break it into issues. |

### wa-decide = ตัดสินใจ

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-decide-matt-questionnaire` | Matt Pocock | Grill on a decision, then turn the open question into a questionnaire for whoever decides. |

### wa-research = ค้นคว้า

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-research-matt-spec` | Matt Pocock | Research a topic with citations, grill on the plan, then write a spec. |

### wa-design = ออกแบบ (UI, ดีไซน์ระบบ)

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-design-egm-1-brainstorm` | Google EGM | EGM step 1: turn a half-baked idea into a structured concepts brief. |
| `/wa-design-egm-2-draft` | Google EGM | EGM step 2: draft a design document section by section from the brief. |
| `/wa-design-egm-3-review` | Google EGM | EGM step 3: review a design doc with zero-context goldfish reviewers. |
| `/wa-design-egm-4-resolve` | Google EGM | EGM step 4: resolve the goldfish reviewers' deficiency reports. |
| `/wa-design-egm-lite` | Google EGM | EGM lite: 5-step protocol for small changes, refactors and bug fixes. |
| `/wa-design-egm-review-loop` | Google EGM | EGM: automated multi-agent review loop until the document passes. |
| `/wa-design-egm-start` | Google EGM | Google EGM: start or resume the Elephant-Goldfish design process for a task. |
| `/wa-design-hairline-adopt` | Hairline | Hairline: turn an existing SVG (icon, logo, illustration) into an isometric line figure that reacts to the pointer. |
| `/wa-design-hairline-create` | Hairline | Hairline: draw one isometric line figure that reacts to the pointer, as a single self-contained HTML file (e.g. a hero illustration). Also takes an .svg to rebuild. |
| `/wa-design-hallmark-audit` | Hallmark | Hallmark: score an existing page against its anti-slop gates. Report only. |
| `/wa-design-hallmark-build` | Hallmark | Hallmark: build a NEW page or site that looks designed, not AI-generated (dealt direction, slop gates). |
| `/wa-design-hallmark-redesign` | Hallmark | Hallmark: throw out an existing page's structure and rebuild it with a new direction, keeping copy and brand. |
| `/wa-design-matt-architecture` | Matt Pocock | Scan the codebase for architecture improvements, then turn the chosen one into issues. |
| `/wa-design-matt-prototype` | Matt Pocock | Grill on a design question, then build a throwaway prototype to answer it. |
| `/wa-design-my-fix-page` | ของเรา | Design pipeline for an EXISTING page: Unslop fixes the AI look, then optionally adds a Hairline figure. |
| `/wa-design-my-new-page` | ของเรา | Design pipeline for a NEW page: Hallmark builds it, then optionally a Hairline hero figure that matches. |
| `/wa-design-unslop-fix-ui` | Unslop | Unslop: audit a vibecoded UI, pick a visual direction, and redesign it in focused passes. |

### wa-code = เขียนโค้ด

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-code-matt-build-pr` | Matt Pocock | Implement existing issues/spec (with tdd + code-review), then write the PR. |
| `/wa-code-matt-parallel-pr` | Matt Pocock | Implement a whole spec with parallel subagents on one branch, then write the PR. |
| `/wa-code-matt-secure-pr` | Matt Pocock | Implement issues, run a security review, then write the PR. |
| `/wa-code-matt-shoehorn` | Matt Pocock | Migrate test files from 'as' assertions to @total-typescript/shoehorn (migrate-to-shoehorn). |
| `/wa-code-matt-wizard-pr` | Matt Pocock | Implement issues, generate a bash wizard for the manual steps, then write the PR. |
| `/wa-code-ponytail-minimal` | Ponytail | Ponytail mode: the smallest change that fully solves the task, keeping validation, errors, security and accessibility. |
| `/wa-code-ponytail-task-to-pr` | Ponytail | Ponytail: turn a task into a GitHub PR, then review and fix it in rounds until clean. |

### wa-debug = แก้บั๊ก

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-debug-matt-fix-bug-pr` | Matt Pocock | Diagnose and fix a bug with a regression test, then write the PR. |

### wa-review = รีวิวโค้ด

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-review-ponytail-audit` | Ponytail | Ponytail: audit the whole repo for bugs, security holes, risky untested code, slow paths and what to delete. |
| `/wa-review-ponytail-change` | Ponytail | Ponytail: review a change for correctness, safety, load, tests, speed and unneeded lines. |
| `/wa-review-ponytail-debt` | Ponytail | Ponytail: list every shortcut: comment as a debt ledger. Changes nothing. |

### wa-issue = จัดการ issue

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-issue-matt-triage` | Matt Pocock | Triage incoming issues, then break the accepted ones into tickets. |

### wa-docs = เอกสาร

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-docs-egm-drift-check` | Google EGM | EGM: report where design documents and code have drifted apart. |
| `/wa-docs-egm-readme-bootstrap` | Google EGM | EGM: create README.md files across a repository subtree. |
| `/wa-docs-my-thai-report` | ของเรา | สร้างหรือจัดรูปแบบรายงาน Word ภาษาไทยที่แก้ไขได้ มีตัวคั่นคำล่องหน U+200B ตรวจสอบแล้ว แบบรายงานหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) |

### wa-learn = เรียนรู้

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-learn-matt-exercises` | Matt Pocock | Scaffold exercise folders with problems, solutions and explainers that pass lint (scaffold-exercises). |
| `/wa-learn-matt-teach` | Matt Pocock | Teach me a topic over sessions; re-explain with wait-what when I get confused. |

### wa-session = จัดการ session

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-session-matt-handoff` | Matt Pocock | Compact this session into a handoff doc, then run a retro on the agent setup. |

### wa-setup = ตั้งค่าโปรเจกต์

| คำสั่ง | ของ | ทำอะไร |
|---|---|---|
| `/wa-setup-claude-recommend` | Anthropic | Anthropic: analyze this codebase and recommend hooks, subagents, skills, plugins and MCP servers. |
| `/wa-setup-matt-all-safety` | Matt Pocock | Set up git guardrail hooks for Claude, then Husky pre-commit checks. |
| `/wa-setup-matt-git-guard` | Matt Pocock | Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). |
| `/wa-setup-matt-pre-commit` | Matt Pocock | Set up Husky + lint-staged pre-commit hooks for Prettier, typecheck and tests (setup-pre-commit). |
