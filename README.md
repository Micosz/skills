# skills

คำสั่ง `mp-` สำหรับ Claude Code ที่ต่อ skill จาก [mattpocock/skills](https://github.com/mattpocock/skills) เป็น pipeline

คำสั่ง `my-` คือของที่เราทำเอง ส่วน `mp-` คือตัวที่ต่อจาก skill ของ Matt Pocock ซึ่งใช้รูปแบบ `mp-[หมวด]-[สิ่งที่ทำ_คั่นด้วยขีดล่าง]` ทุกตัวมีไว้ให้พิมพ์สั่งเอง และถามก่อนไปขั้นถัดไป

## ต้องมีก่อน

skill ของ Matt ที่ตั้งให้คนสั่งเอง (เช่น grill-me, to-spec, to-tickets) Claude เรียกต่อเองไม่ได้ จึงคัดลอกเนื้อหามาไว้ใน `steps/` ของแต่ละคำสั่ง (MIT ดู `LICENSE-mattpocock`) ถ้า Matt อัปเดต ต้องดึงมาใส่ใหม่เอง ส่วน skill ที่ Claude เรียกได้ (tdd, pr, code-review, prototype, research, diagnosing-bugs, wizard, grilling) ยังต้องติดตั้ง plugin ของเขา:

```bash
claude plugin marketplace add mattpocock/skills
claude plugin install mattpocock-skills@mattpocock
```

## ติดตั้ง

แบบ plugin:

```bash
claude plugin marketplace add Micosz/skills
claude plugin install mp@micosz
```

หรือคัดลอกโฟลเดอร์ใน `skills/` ไปไว้ที่ `~/.claude/skills/`

## คำสั่งทั้งหมด

| คำสั่ง | ทำอะไร |
|---|---|
| `mp-code-build_issues_then_make_setup_wizard_then_open_pr` | Implement issues, generate a bash wizard for the manual steps, then write the PR. |
| `mp-code-build_issues_then_open_pr` | Implement existing issues/spec (with tdd + code-review), then write the PR. |
| `mp-code-build_issues_then_security_check_then_open_pr` | Implement issues, run a security review, then write the PR. |
| `mp-code-build_whole_spec_in_parallel_then_open_pr` | Implement a whole spec with parallel subagents on one branch, then write the PR. |
| `mp-code-replace_test_type_assertions_with_shoehorn` | Migrate test files from 'as' assertions to @total-typescript/shoehorn (migrate-to-shoehorn). |
| `mp-debug-find_and_fix_bug_then_open_pr` | Diagnose and fix a bug with a regression test, then write the PR. |
| `mp-decide-interview_then_make_questionnaire_for_decider` | Grill on a decision, then turn the open question into a questionnaire for whoever decides. |
| `mp-design-find_architecture_problems_then_write_issues` | Scan the codebase for architecture improvements, then turn the chosen one into issues. |
| `mp-design-interview_then_build_throwaway_prototype` | Grill on a design question, then build a throwaway prototype to answer it. |
| `mp-issue-sort_incoming_issues_then_break_into_tasks` | Triage incoming issues, then break the accepted ones into tickets. |
| `mp-learn-scaffold_course_exercises_problems_and_solutions` | Scaffold exercise folders with problems, solutions and explainers that pass lint (scaffold-exercises). |
| `mp-learn-teach_topic_and_reexplain_when_confused` | Teach me a topic over sessions; re-explain with wait-what when I get confused. |
| `mp-plan-grill_me_until_plan_is_clear` | Interview me relentlessly about a plan until every branch is resolved (grill-me). |
| `mp-plan-interview_then_write_spec_and_issues` | Plan a new feature: grill, write a spec, then break it into issues. |
| `mp-plan-interview_with_glossary_then_write_spec_and_issues` | Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. |
| `mp-plan-map_multi_session_project_then_write_issues` | Map a large multi-session project, then break it into issues. |
| `mp-research-topic_then_interview_then_write_spec` | Research a topic with citations, grill on the plan, then write a spec. |
| `mp-session-summarize_for_handoff_then_retro` | Compact this session into a handoff doc, then run a retro on the agent setup. |
| `mp-setup-add_all_repo_safety_git_guardrails_and_pre_commit` | Set up git guardrail hooks for Claude, then Husky pre-commit checks. |
| `mp-setup-add_husky_pre_commit_format_typecheck_test` | Set up Husky + lint-staged pre-commit hooks for Prettier, typecheck and tests (setup-pre-commit). |
| `mp-setup-block_dangerous_git_commands_with_hooks` | Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). |
| `my-reportbuilt` | สร้างรายงาน Word ภาษาไทย (หนึ่งคอลัมน์หรือบทความสองคอลัมน์) พร้อมตัวคั่นคำล่องหน U+200B ที่ตรวจแล้ว ต้องมี Python (python-docx, lxml) และ Node |
