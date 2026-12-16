# skills

skill ของ Micosz สำหรับ Claude Code ทุกคำสั่งขึ้นต้นด้วย `wa-` (和 ภาษาญี่ปุ่น แปลว่าความกลมเกลียว)

รูปแบบชื่อ: `wa-[ที่มา]-[หมวด]-[อธิบายหน้าที่]`  ไม่รู้จะใช้ตัวไหน พิมพ์ `/wa-my-help-find_the_right_wa_skill_for_my_task`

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


รูปแบบชื่อ: `wa-[ที่มา]-[หมวด]-[อธิบายหน้าที่]`

### mp = Matt Pocock (mattpocock/skills)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-mp-code-build_issues_then_make_setup_wizard_then_open_pr` | Implement issues, generate a bash wizard for the manual steps, then write the PR. |
| `/wa-mp-code-build_issues_then_open_pr` | Implement existing issues/spec (with tdd + code-review), then write the PR. |
| `/wa-mp-code-build_issues_then_security_check_then_open_pr` | Implement issues, run a security review, then write the PR. |
| `/wa-mp-code-build_whole_spec_in_parallel_then_open_pr` | Implement a whole spec with parallel subagents on one branch, then write the PR. |
| `/wa-mp-code-replace_test_type_assertions_with_shoehorn` | Migrate test files from 'as' assertions to @total-typescript/shoehorn (migrate-to-shoehorn). |
| `/wa-mp-debug-find_and_fix_bug_then_open_pr` | Diagnose and fix a bug with a regression test, then write the PR. |
| `/wa-mp-decide-interview_then_make_questionnaire_for_decider` | Grill on a decision, then turn the open question into a questionnaire for whoever decides. |
| `/wa-mp-design-find_architecture_problems_then_write_issues` | Scan the codebase for architecture improvements, then turn the chosen one into issues. |
| `/wa-mp-design-interview_then_build_throwaway_prototype` | Grill on a design question, then build a throwaway prototype to answer it. |
| `/wa-mp-issue-sort_incoming_issues_then_break_into_tasks` | Triage incoming issues, then break the accepted ones into tickets. |
| `/wa-mp-learn-scaffold_course_exercises_problems_and_solutions` | Scaffold exercise folders with problems, solutions and explainers that pass lint (scaffold-exercises). |
| `/wa-mp-learn-teach_topic_and_reexplain_when_confused` | Teach me a topic over sessions; re-explain with wait-what when I get confused. |
| `/wa-mp-plan-grill_me_until_plan_is_clear` | Interview me relentlessly about a plan until every branch is resolved (grill-me). |
| `/wa-mp-plan-interview_then_write_spec_and_issues` | Plan a new feature: grill, write a spec, then break it into issues. |
| `/wa-mp-plan-interview_with_glossary_then_write_spec_and_issues` | Like the plan pipeline, but also updates GLOSSARY.md and ADRs while grilling. |
| `/wa-mp-plan-map_multi_session_project_then_write_issues` | Map a large multi-session project, then break it into issues. |
| `/wa-mp-research-topic_then_interview_then_write_spec` | Research a topic with citations, grill on the plan, then write a spec. |
| `/wa-mp-session-summarize_for_handoff_then_retro` | Compact this session into a handoff doc, then run a retro on the agent setup. |
| `/wa-mp-setup-add_all_repo_safety_git_guardrails_and_pre_commit` | Set up git guardrail hooks for Claude, then Husky pre-commit checks. |
| `/wa-mp-setup-add_husky_pre_commit_format_typecheck_test` | Set up Husky + lint-staged pre-commit hooks for Prettier, typecheck and tests (setup-pre-commit). |
| `/wa-mp-setup-block_dangerous_git_commands_with_hooks` | Add Claude Code hooks that block git push, reset --hard, clean, branch -D and similar (git-guardrails-claude-code). |

### my = ของเราเอง

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-my-docs-build_thai_word_report_with_invisible_word_breaks` | สร้างหรือจัดรูปแบบรายงาน Word ภาษาไทยที่แก้ไขได้ มีตัวคั่นคำล่องหน U+200B ตรวจสอบแล้ว แบบรายงานหนึ่งคอลัมน์ (CS301) หรือบทความสองคอลัมน์ (CS374) |

### pt = Ponytail (DietrichGebert/ponytail)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-pt-code-turn_task_into_reviewed_github_pr` | Ponytail: turn a task into a GitHub PR, then review and fix it in rounds until clean. |
| `/wa-pt-code-write_smallest_change_that_fully_solves_task` | Ponytail mode: the smallest change that fully solves the task, keeping validation, errors, security and accessibility. |
| `/wa-pt-info-show_measured_token_and_code_savings` | Ponytail: show its measured savings in code, cost and speed. |
| `/wa-pt-info-show_ponytail_levels_and_commands` | Ponytail: quick reference for its levels, skills and commands. |
| `/wa-pt-review-audit_whole_repo_for_bugs_and_dead_code` | Ponytail: audit the whole repo for bugs, security holes, risky untested code, slow paths and what to delete. |
| `/wa-pt-review-check_a_change_for_bugs_safety_and_waste` | Ponytail: review a change for correctness, safety, load, tests, speed and unneeded lines. |
| `/wa-pt-review-list_shortcut_comments_as_debt` | Ponytail: list every shortcut: comment as a debt ledger. Changes nothing. |

### un = Unslop (heydamir/unslop)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-un-design-turn_ai_looking_ui_into_designed_interface` | Unslop: audit a vibecoded UI, pick a visual direction, and redesign it in focused passes. |

### egm = Elephant-Goldfish Model (google/elephant-goldfish-model)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-egm-design-apply_fixes_from_reviewer_reports` | EGM step 4: resolve the goldfish reviewers' deficiency reports. |
| `/wa-egm-design-brainstorm_idea_into_concepts_brief` | EGM step 1: turn a half-baked idea into a structured concepts brief. |
| `/wa-egm-design-draft_design_doc_from_brief` | EGM step 2: draft a design document section by section from the brief. |
| `/wa-egm-design-quick_5_step_egm_for_small_changes` | EGM lite: 5-step protocol for small changes, refactors and bug fixes. |
| `/wa-egm-design-review_design_doc_with_fresh_reviewers` | EGM step 3: review a design doc with zero-context goldfish reviewers. |
| `/wa-egm-design-run_review_loop_until_doc_passes` | EGM: automated multi-agent review loop until the document passes. |
| `/wa-egm-design-start_or_resume_egm_from_my_task` | Google EGM: start or resume the Elephant-Goldfish design process for a task. |
| `/wa-egm-docs-bootstrap_readme_in_every_folder` | EGM: create README.md files across a repository subtree. |
| `/wa-egm-docs-check_design_docs_match_code` | EGM: report where design documents and code have drifted apart. |

### cc = Claude Code Setup (Anthropic)

| คำสั่ง | ทำอะไร |
|---|---|
| `/wa-cc-setup-recommend_claude_code_automations_for_project` | Anthropic: analyze this codebase and recommend hooks, subagents, skills, plugins and MCP servers. |
