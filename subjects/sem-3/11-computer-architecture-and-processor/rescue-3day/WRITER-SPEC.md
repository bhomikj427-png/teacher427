# Teaching-layer spec (writers + reviewers) — read SPEC.md first

You turn FROZEN content (`frozen/*.md`) into one day file `src/content/dayN.md` for the PDF builder.
The reader: a student who FAILED this exam, studies ALONE, nobody to ask. Strong Digital Electronics, CAP novice.
If he cannot follow a sentence, the sentence failed — not him.

## Hard rules
1. **Never change content.** Every frozen question text and every frozen answer (everything between `**Answer**` and
   `**End**`) is pasted **verbatim** (same characters; only surrounding whitespace may differ). `work/leak_check.py`
   enforces this — a single altered character fails the build. If you think a frozen item is wrong or unclear, do NOT fix
   it: list it under "FLAGS FOR CAPTAIN" in your final reply.
2. Teaching prose you add may only restate frozen facts in plainer words + connect them to DE. No new facts, numbers,
   methods or alternative methods. Never teach a shortcut that differs from the frozen method.
3. Every term is defined in plain words the first time it appears (then the source's definition, from frozen). No
   undefined abbreviation, ever.
4. Real symbols (←, ′, ⊕, T₀, D₇). Stacked fractions only as a display line `$$\frac{a}{b}$$`. No other TeX.

## Builder syntax (tools/study_pack_build.py)
`[[fig:name|caption|w=60]]` figure · `[[map:A > B > C|here=2]]` flow map · boxes: `:::q Title` … `:::` (question),
`:::key` (method/rule to memorise), `:::trap` (common mistake), `:::note`, `:::check` · `<!--ANSWERS-->` … `<!--/ANSWERS-->`
answers block (starts a new page). First line of the file = `# title`. Markdown tables OK. Code blocks OK.

## Day file shape
1. `# Day N — <title>` + a 3-line "today" box: topics, hours (sum of topic budgets ≈ 4–4.5 h), what to do with misses.
2. **Day 1 only — "How to use these three PDFs"** (one page): the 3-day plan table (day → topics → exam sections/marks
   they cover → hours); the routine: (a) read a topic's build-up, (b) do the worked example yourself first with the
   solution covered, then compare, (c) solve every "Test" question on paper WITHOUT looking, (d) check against the
   answers at the back, (e) write every miss in a misses list and redo it before the next day; Day 2 and Day 3 open with a
   test on the previous day — do it closed-book, timed; Day 3 ends with a full 3-hour unseen paper under exam conditions.
   The exam layout (A 20 / B 32 / C 16 / D 12, no calculator) and the rule "write answers the way the worked solutions
   do — this professor marks the method". Then the **trunk** page: one sentence ("a computer = registers + memory joined by
   a bus; a control unit runs each instruction as clocked register transfers"), a map of how all 3 days hang off it,
   and the **DE → CAP bridge table** (DE part he knows → what it becomes in CAP → which exam questions it unlocks).
3. **Day 2 / Day 3 only — "Opening test"** first: the previous day's `opener` questions, with a time limit
   (≈ 2 min per mark), answers at the back.
4. Per topic, in frozen order:
   - `## <topic>` + `[[map:…|here=k]]` showing where it sits + "⏱ budget: N min".
   - **Try first** `:::q` — one short question he can attempt from DE knowledge or a guess, BEFORE the build-up
     (pick a frozen test/teach question or a plain prediction; if it is a frozen question it must be verbatim).
   - **Build-up**: small steps, one idea each: DE bridge → the new idea in plain words → the definition (verbatim from
     frozen, tagged "(as the book/slides put it)") → figure where frozen lists one. Register/term definitions in tables
     where there are many.
   - `:::key` **Method** — the frozen method steps, numbered, verbatim.
   - **Worked example** — the `teach` question in a `:::q` box, then "Cover the solution and try it", then the frozen answer.
   - `:::trap` boxes — mistakes that cost marks (from frozen notes / the method rules; never invented facts).
   - **Test yourself** — every `test` question of the topic in `:::q` boxes, each headed `Test D1-T4-03 · 8 marks · (from ETE 2026 B2)`;
     answers NOT here.
5. `<!--ANSWERS-->` `## Answers` — every test (and opening-test) answer, same headings, verbatim frozen answers. `<!--/ANSWERS-->`
6. **Day 3 only**, after its topics and their answers: `# Final test` page with instructions (3 h, closed book, no calculator,
   do it in one sitting), all D3-TEST questions in exam layout, then a separate `<!--ANSWERS-->` "Final test answers +
   marking guide" block.
7. Opener questions of THIS day's topics are NOT shown in this day (they belong to the next day's opening test).

## Tone
Short sentences. Direct. No praise, no filler, no "In this section we will". Every sentence must teach or instruct.
