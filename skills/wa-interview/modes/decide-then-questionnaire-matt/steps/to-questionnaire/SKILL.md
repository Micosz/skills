Turn a decision the user can't make alone into a Markdown **questionnaire** for one person. Interview only about the send, not the subject:
1. Who gets it? Role, expertise, relationship; what they know that the user doesn't.
2. What is needed back? Concrete decisions/facts.
3. Write `to-questionnaire-<slug>.md` in the current folder covering every item from 2. Report the path.

Structure, most important first, `##` themes if more than a handful:
- Title. **Purpose** (why, decision at stake). **From**, **To**, **How your answers will be used**
- **Context**: one paragraph
- **How to answer**: deadline, effort; partial and "I don't know" are useful
- Themes: `###` one idea per question, never compound; *Why this matters* only if it could be misread; empty `>` answer line
- **Anything else?**
