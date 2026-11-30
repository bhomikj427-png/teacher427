# chat-pack-template/ — how exam chat files are made

A **chat file** is one Markdown file that a separate chat session reads to tutor the learner for one exam.
It is a delivery format, like the study packs, and it never overrides the five principles in `CLAUDE.md`.

| File | Role |
|---|---|
| `TEMPLATE.md` | **The only template** (learner-set 2026-11-30). Fill every `{{…}}`, delete the comments, keep the section order and the teaching rules. |
| `_superseded/` | The older "instrV2" generator prompt and CAP reference. **History only; never build from them**, and never copy from an existing subject's chat file. |

Build: read `TEMPLATE.md`, read everything the subject has (`exam-pack/`, books, study pack, assignments), write
`subjects/<…>/<subject>/chat-pack/<subject>-chat-v1.md`, with its checker script beside it. Every number is verified before it goes in.
Rank the question bank by chance × marks, going from logical (least memorisation) to memory-heavy (learner-set 2026-11-30).
Live state lives in each subject's `progress-log.md`, not here.
