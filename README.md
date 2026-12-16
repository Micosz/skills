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
claude plugin install claude-code-setup@anthropic-plugin-directory   # wa-cc-
```

skill ของ Matt ที่ตั้งให้คนสั่งเอง (grill-me, to-spec, to-tickets ฯลฯ) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของคำสั่ง wa-mp- (MIT ดู `LICENSE-mattpocock`) ส่วน wa-pt-, wa-un-, wa-egm-, wa-cc- เป็นทางลัดไปยัง plugin ต้นทาง ไม่ได้คัดลอกไฟล์มา


รูปแบบชื่อ: `wa-[ที่มา]-[หมวด]-[สิ่งที่ทำ 1-3 คำ]` ไม่เกิน 28 ตัวอักษร ให้เมนูแสดงชื่อครบ คำอธิบายเต็มอยู่ในตารางด้านล่าง

### mp = Matt Pocock (mattpocock/skills)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-mp-code-wizard-pr` | Implement issues, generate a bash wizard for the manual steps, then write the PR. |
| `/wa-mp-code-build-pr` | Implement existing issues/spec (with tdd + code-review), then write the PR. |
| `/wa-mp-code-secure-pr` | Implement issues, run a security review, then write the PR. |
| `/wa-mp-code-parallel-pr` | Implement a whole spec with parallel subagents on one branch, then write the PR. |
| `/wa-mp-code-shoehorn` | Migrate test files from 'as' assertions to @total-typescript/shoehorn (migrate-to-shoehorn). |
| `/wa-mp-debug-fix-bug-pr` | Diagnose and fix a bug with a regression test, then write the PR. |
| `/wa-mp-decide-questionnaire` | Grill on a decision, then turn the open question into a questionnaire for whoever decides. |
| `/wa-mp-design-architecture` | Scan the codebase for architecture improvements, then turn the chosen one into issues. |
| `/wa-mp-design-prototype` | Grill on a design question, then build a throwaway prototype to answer it. |
| `/wa-mp-issue-triage` | Triage incoming issues, then break the accepted ones into tickets. |
| `/wa-mp-learn-exercises` | Scaffold exercise folders with problems, solutions and explainers that pass lint (scaffold-exercises). |
| `/wa-mp-learn-teach` | Teach me a topic over sessions; re-explain with wait-what when I get confused. |
| `/wa-mp-plan-grill` | Interview me relentlessly about a plan until every branch is resolved (grill-me). |
| `/wa-mp-plan-spec-issues` | Plan a new feature: grill, write a spec, then break it into issues. |
| `/wa-mp-plan-spec-glossary` | Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. |
| `/wa-mp-plan-big-project` | Map a large multi-session project, then break it into issues. |
| `/wa-mp-research-spec` | Research a topic with citations, grill on the plan, then write a spec. |
| `/wa-mp-session-handoff-retro` | Compact this session into a handoff doc, then run a retro on the agent setup. |
| `/wa-mp-setup-all-safety` | Set up git guardrail hooks for Claude, then Husky pre-commit checks. |
| `/wa-mp-setup-pre-commit` | Set up Husky + lint-staged pre-commit hooks for Prettier, typecheck and tests (setup-pre-commit). |
| `/wa-mp-setup-git-guard` | Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). |

### my = ของเราเอง

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-my-docs-thai-report` | สร้างหรือจัดรูปแบบรายงาน Word ภาษาไทยที่แก้ไขได้ มีตัวคั่นคำล่องหน U+200B ตรวจสอบแล้ว แบบรายงานหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) |

### pt = Ponytail (DietrichGebert/ponytail)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-pt-code-task-to-pr` | Ponytail: turn a task into a GitHub PR, then review and fix it in rounds until clean. |
| `/wa-pt-code-smallest-change` | Ponytail mode: the smallest change that fully solves the task, keeping validation, errors, security and accessibility. |
| `/wa-pt-info-savings` | Ponytail: show its measured savings in code, cost and speed. |
| `/wa-pt-info-help` | Ponytail: quick reference for its levels, skills and commands. |
| `/wa-pt-review-repo-audit` | Ponytail: audit the whole repo for bugs, security holes, risky untested code, slow paths and what to delete. |
| `/wa-pt-review-change` | Ponytail: review a change for correctness, safety, load, tests, speed and unneeded lines. |
| `/wa-pt-review-debt` | Ponytail: list every shortcut: comment as a debt ledger. Changes nothing. |

### un = Unslop (heydamir/unslop)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-un-design-unslop-ui` | Unslop: audit a vibecoded UI, pick a visual direction, and redesign it in focused passes. |

### egm = Elephant-Goldfish Model (google/elephant-goldfish-model)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-egm-design-4-resolve` | EGM step 4: resolve the goldfish reviewers' deficiency reports. |
| `/wa-egm-design-1-brainstorm` | EGM step 1: turn a half-baked idea into a structured concepts brief. |
| `/wa-egm-design-2-draft` | EGM step 2: draft a design document section by section from the brief. |
| `/wa-egm-design-lite` | EGM lite: 5-step protocol for small changes, refactors and bug fixes. |
| `/wa-egm-design-3-review` | EGM step 3: review a design doc with zero-context goldfish reviewers. |
| `/wa-egm-design-review-loop` | EGM: automated multi-agent review loop until the document passes. |
| `/wa-egm-design-start` | Google EGM: start or resume the Elephant-Goldfish design process for a task. |
| `/wa-egm-docs-readme-bootstrap` | EGM: create README.md files across a repository subtree. |
| `/wa-egm-docs-drift-check` | EGM: report where design documents and code have drifted apart. |

### cc = Claude Code Setup (Anthropic)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-cc-setup-recommend` | Anthropic: analyze this codebase and recommend hooks, subagents, skills, plugins and MCP servers. |
