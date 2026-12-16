# skills

skill ของ Micosz สำหรับ Claude Code ทุกคำสั่งขึ้นต้นด้วย `wa-` (和 ภาษาญี่ปุ่น แปลว่าความกลมเกลียว)

รูปแบบชื่อ: `wa-[ที่มา]-[หมวด]-[สิ่งที่ทำ 1-3 คำ]` ไม่เกิน 28 ตัวอักษร ให้เมนูแสดงชื่อครบ คำอธิบายเต็มอยู่ในตารางด้านล่าง  ไม่รู้จะใช้ตัวไหน พิมพ์ `/wa-my-help-find-skill`

ทุกคำสั่งคุยกับผู้ใช้เป็นภาษาไทย

## ติดตั้ง

```bash
claude plugin marketplace add Micosz/skills
claude plugin install wa@micosz
```

คำสั่งที่ใช้ skill ของคนอื่น ต้องติดตั้ง plugin ต้นทางด้วย:

```bash
claude plugin install mattpocock-skills@micosz   # wa-mp-
claude plugin install ponytail@micosz            # wa-pt-
claude plugin install unslop@micosz              # wa-un-
claude plugin install egm@micosz                 # wa-egm-
claude plugin marketplace add Nutlope/hallmark && claude plugin install hallmark@hallmark   # wa-hm-
claude plugin install claude-code-setup@anthropic-plugin-directory   # wa-cc-
```

skill ของ Matt ที่ตั้งให้คนสั่งเอง (grill-me, to-spec, to-tickets ฯลฯ) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของคำสั่ง wa-mp- (MIT ดู `LICENSE-mattpocock`) Hairline ไม่มี plugin จึงคัดลอก skill มาไว้ใน wa-hl- (MIT ดู `LICENSE-hairline`) ส่วน wa-pt-, wa-un-, wa-hm-, wa-egm-, wa-cc- เป็นทางลัดไปยัง plugin ต้นทาง ไม่ได้คัดลอกไฟล์มา

## เลือกเครื่องมือดีไซน์ตัวไหน

- **หน้าใหม่:** `/wa-hm-design-build` หรือทำครบทั้งสายด้วย `/wa-my-design-new-page`
- **หน้าเดิมที่ดูเหมือน AI ทำ:** `/wa-un-design-unslop-ui` หรือทำครบทั้งสายด้วย `/wa-my-design-fix-page`
- **อยากรื้อหน้าเดิมทั้งหน้า:** `/wa-hm-design-redesign`
- **อยากได้ภาพประกอบเส้นที่ขยับตามเมาส์:** `/wa-hl-design-create` หรือแปลง SVG เดิมด้วย `/wa-hl-design-adopt`
- ห้ามใช้ Hallmark กับ Unslop บนหน้าเดียวกันในรอบเดียว เพราะต่างคนต่างเลือกทิศทางดีไซน์ ส่วน Hairline ใช้ร่วมกับตัวไหนก็ได้

### my = ของเราเอง (รวมถึงตัวที่ต่อหลาย skill)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-my-design-fix-page` | Design pipeline for an EXISTING page: Unslop fixes the AI look, then optionally adds a Hairline figure. |
| `/wa-my-design-new-page` | Design pipeline for a NEW page: Hallmark builds it, then optionally a Hairline hero figure that matches. |
| `/wa-my-docs-thai-report` | สร้างหรือจัดรูปแบบรายงาน Word ภาษาไทยที่แก้ไขได้ มีตัวคั่นคำล่องหน U+200B ตรวจสอบแล้ว แบบรายงานหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) |
| `/wa-my-help-find-skill` | ตัวช่วยเลือกคำสั่ง wa- ที่เหมาะกับงาน เล่าว่าจะทำอะไร แล้วจะแนะนำคำสั่งที่ตรงที่สุด |

### mp = Matt Pocock (mattpocock/skills)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-mp-code-build-pr` | Implement existing issues/spec (with tdd + code-review), then write the PR. |
| `/wa-mp-code-parallel-pr` | Implement a whole spec with parallel subagents on one branch, then write the PR. |
| `/wa-mp-code-secure-pr` | Implement issues, run a security review, then write the PR. |
| `/wa-mp-code-shoehorn` | Migrate test files from 'as' assertions to @total-typescript/shoehorn (migrate-to-shoehorn). |
| `/wa-mp-code-wizard-pr` | Implement issues, generate a bash wizard for the manual steps, then write the PR. |
| `/wa-mp-debug-fix-bug-pr` | Diagnose and fix a bug with a regression test, then write the PR. |
| `/wa-mp-decide-questionnaire` | Grill on a decision, then turn the open question into a questionnaire for whoever decides. |
| `/wa-mp-design-architecture` | Scan the codebase for architecture improvements, then turn the chosen one into issues. |
| `/wa-mp-design-prototype` | Grill on a design question, then build a throwaway prototype to answer it. |
| `/wa-mp-issue-triage` | Triage incoming issues, then break the accepted ones into tickets. |
| `/wa-mp-learn-exercises` | Scaffold exercise folders with problems, solutions and explainers that pass lint (scaffold-exercises). |
| `/wa-mp-learn-teach` | Teach me a topic over sessions; re-explain with wait-what when I get confused. |
| `/wa-mp-plan-big-project` | Map a large multi-session project, then break it into issues. |
| `/wa-mp-plan-grill` | Interview me relentlessly about a plan until every branch is resolved (grill-me). |
| `/wa-mp-plan-spec-glossary` | Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. |
| `/wa-mp-plan-spec-issues` | Plan a new feature: grill, write a spec, then break it into issues. |
| `/wa-mp-research-spec` | Research a topic with citations, grill on the plan, then write a spec. |
| `/wa-mp-session-handoff-retro` | Compact this session into a handoff doc, then run a retro on the agent setup. |
| `/wa-mp-setup-all-safety` | Set up git guardrail hooks for Claude, then Husky pre-commit checks. |
| `/wa-mp-setup-git-guard` | Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). |
| `/wa-mp-setup-pre-commit` | Set up Husky + lint-staged pre-commit hooks for Prettier, typecheck and tests (setup-pre-commit). |

### pt = Ponytail (DietrichGebert/ponytail)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-pt-code-smallest-change` | Ponytail mode: the smallest change that fully solves the task, keeping validation, errors, security and accessibility. |
| `/wa-pt-code-task-to-pr` | Ponytail: turn a task into a GitHub PR, then review and fix it in rounds until clean. |
| `/wa-pt-info-help` | Ponytail: quick reference for its levels, skills and commands. |
| `/wa-pt-info-savings` | Ponytail: show its measured savings in code, cost and speed. |
| `/wa-pt-review-change` | Ponytail: review a change for correctness, safety, load, tests, speed and unneeded lines. |
| `/wa-pt-review-debt` | Ponytail: list every shortcut: comment as a debt ledger. Changes nothing. |
| `/wa-pt-review-repo-audit` | Ponytail: audit the whole repo for bugs, security holes, risky untested code, slow paths and what to delete. |

### un = Unslop (heydamir/unslop)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-un-design-unslop-ui` | Unslop: audit a vibecoded UI, pick a visual direction, and redesign it in focused passes. |

### hm = Hallmark (Nutlope/hallmark)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-hm-design-audit` | Hallmark: score an existing page against its anti-slop gates. Report only. |
| `/wa-hm-design-build` | Hallmark: build a NEW page or site that looks designed, not AI-generated (dealt direction, slop gates). |
| `/wa-hm-design-redesign` | Hallmark: throw out an existing page's structure and rebuild it with a new direction, keeping copy and brand. |

### hl = Hairline (lucasmarkes/hairline)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-hl-design-adopt` | Hairline: turn an existing SVG (icon, logo, illustration) into an isometric line figure that reacts to the pointer. |
| `/wa-hl-design-create` | Hairline: draw one isometric line figure that reacts to the pointer, as a single self-contained HTML file (e.g. a hero illustration). Also takes an .svg to rebuild. |

### egm = Elephant-Goldfish Model (google/elephant-goldfish-model)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-egm-design-1-brainstorm` | EGM step 1: turn a half-baked idea into a structured concepts brief. |
| `/wa-egm-design-2-draft` | EGM step 2: draft a design document section by section from the brief. |
| `/wa-egm-design-3-review` | EGM step 3: review a design doc with zero-context goldfish reviewers. |
| `/wa-egm-design-4-resolve` | EGM step 4: resolve the goldfish reviewers' deficiency reports. |
| `/wa-egm-design-lite` | EGM lite: 5-step protocol for small changes, refactors and bug fixes. |
| `/wa-egm-design-review-loop` | EGM: automated multi-agent review loop until the document passes. |
| `/wa-egm-design-start` | Google EGM: start or resume the Elephant-Goldfish design process for a task. |
| `/wa-egm-docs-drift-check` | EGM: report where design documents and code have drifted apart. |
| `/wa-egm-docs-readme-bootstrap` | EGM: create README.md files across a repository subtree. |

### cc = Claude Code Setup (Anthropic)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-cc-setup-recommend` | Anthropic: analyze this codebase and recommend hooks, subagents, skills, plugins and MCP servers. |
