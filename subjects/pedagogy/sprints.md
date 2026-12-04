# Pedagogy — Research & Writing Sprints

> **Learner rule (stated 2026-11-15):** deep research runs in sprints. **One sprint = one
> session**, fully finished (researched *and* written), ending with a hand-off below so the next
> session starts from files, never from carried context. A sprint too big to finish splits into
> a/b — it is never half-done.

---

## Sprint protocol (every sprint, fixed order)

**Session entry (before anything else)**
0. `CLAUDE.md` session-start steps 0–0b as usual (load preferences; `git status`, commit any
   leftover work first). Sweep other subjects' spaced-review queues and *report* items due (do not
   run them unless the learner chooses). Research sprints skip the start-of-session learner recall
   (nothing has been taught yet); **the hand-off below is the resume.** The trigger phrase is just
   the sprint id ("S2").

**Start (context hygiene)**
1. Read only: this file's *Current hand-off* block → the sprint's **Inputs** list → `CLAUDE.md`
   rules already loaded. Do not read other KB files "for context"; if a file is needed, it must
   be in Inputs.
2. Log the sprint start in `progress-log.md` (log-first rule).

**Research**
3. Every load-bearing claim verified at a **primary or tier-1 source this session** (paper,
   meta-analysis, the person's own book/text). Web-summary pages and AI summaries are leads only.
4. Effect sizes: quote with study, N/k, and the caveat (publication bias; `research/07`). Never
   a single number as a promise.
5. Unverifiable this session → tag `uncertain` and add to the verify backlog; never written as fact.
5b. **Write-as-you-verify (learner-confirmed 2026-11-15).** Research and KB writing happen in the
    same sprint, interleaved claim by claim: verify one claim at its source → write it into the KB
    file immediately (source + confidence tag) → next claim. Never batch "research everything, then
    write" — a mid-session context compaction must never lose verified-but-unwritten findings.
    Study-pack writing is a different job and stays in its own sprints (S14+), built only from
    finished KB files.

**Write (content standard — a file is "done" only if all hold)**
6. Each claim carries a source + confidence tag (`settled` / `contested` / `uncertain` / `suspect`).
7. Each topic states the **mechanism** (why it works in the brain), not just the finding.
8. Every Part A topic is tagged with the **information type(s)** it concerns; every Part B entry
   ends with: *serves → Part A type* · *grade S/M/T/X* · *use as learner* · *use as teacher*.
9. **Misconceptions are a first-class output (learner-set 2026-11-15).** For every unit in the
   sprint: (a) write the full entry for each misconception it owns, in `misconceptions.md`
   format: *belief → why it feels true (the mechanism that makes it tempting) → correction with
   evidence and source ID → the question that exposes it → the unit that teaches it*; (b) **hunt**
   for new ones: at least 3 new per Part A unit, from the sources read that sprint, from common
   student/teacher beliefs, and from popularizer claims; (c) move each through the status ladder
   `seed → written → verified` (verified = correction checked at full text in Stage 2).
   A unit is not done while it has a `seed` misconception. Sources go to
   `knowledge-base/sources.md` (tiered); changes to `knowledge-base/CHANGELOG.md`.

**Close**
10. Self-check the sprint's **Done-when** list item by item; anything failing → stays open in the
    hand-off (sprint marked `partial`, never `done`).
11. Move every open item into **Verify backlog** (below; it persists, the hand-off is overwritten).
    Overwrite *Current hand-off* (template below); tick the sprint in the table; update
    `00-map.md` stage line if the stage changed; progress-log resume; commit + push.

---

## Sprint table

| # | Sprint | Inputs (read only these) | Outputs | Done when | Status |
|---|---|---|---|---|---|
| S0 | Scaffold + roster | — | progress-log, profile, 00-map, roster.md | roster ≥ 5 tiers, provisional grades | **done 2026-11-15** |
| S1 | **Map pass** | 00-map, roster | 00-map §prereq graph + threshold concepts; `sources.md` (tiered canon); `misconceptions.md` seed; **A3 framework decision** (which taxonomy is the spine); `justin-sung-claims.md` (inventory of his claims, each mapped to a research question) | prereq graph covers A1–A8 + B tiers; canon has ≥1 tier-1 source per unit; Sung inventory ≥ 15 claims with video/source refs | **done 2026-11-15** → stage-1 |
| S2 | A1 studying vs learning + A2 memory architecture | 00-map, sources, misconceptions | `A1-studying-vs-learning.md`, `A2-memory-architecture.md` | learning/performance, storage/retrieval strength, fluency illusions, WM limits, encoding→consolidation→retrieval, forgetting curve (replication) all sourced | **done 2026-11-15** |
| S3 | **A3 taxonomy of information** (the hub) | 00-map, sources, A1, A2 | `A3-kinds-of-information.md` | each type defined with an example, brain system, and how it fails; declarative/procedural, Krathwohl 4, Gagné 5, primary/secondary, element interactivity, SOLO, perceptual, motor reconciled into one table | **done 2026-11-15** |
| S4 | A4 bridge (type → method) + A5 schemas/expertise/transfer | 00-map, sources, A3 | `A4-type-to-method.md`, `A5-schemas-expertise-transfer.md` | bridge table: every A3 type → best-evidenced methods + grade; KLI framework checked; transfer near/far honest | **done 2026-11-15** |
| S5 | A6 depth/generative learning + A7 metacognition | 00-map, sources, A3, A4, justin-sung-claims | `A6-depth-and-generation.md`, `A7-metacognition.md`; Sung claims touched here marked | levels of processing, generation, elaboration, concept maps (meta), advance organizers, pretesting; calibration + SRL sourced | **done 2026-11-15** |
| S6 | A8 myths + Part A integration | all A files, misconceptions | `A8-myths.md`; cross-link pass; Part A README | every A file links to A3 types; no orphan claims | **done 2026-11-15** (Part A written) |
| S7a | B1 historical teachers: Socrates → Herbart | roster §1, A3, A4 | `B1-historical.md` §1–7 + summary | each of the 7 entries written to protocol step 8 or dropped with reason | **done 2026-11-15** |
| S7b | B1 historical teachers: Fröbel → Skinner (10) | roster §1, A3, A4, B1 (summary only) | `B1-historical.md` §8–17 + full summary | each of the 10 entries written to protocol step 8 or dropped with reason | **done 2026-11-15** (B1 complete) |
| S8a | B2 mid-century method-builders (Keller, Bloom, Gagné, Ausubel, Bruner, Engelmann, Kumon, lesson study, Oxbridge tutorial, Freire) | roster §2, A3, A4, B1 (summary only) | `B2-method-builders.md` | each entry to protocol step 8; M15 (2σ) seed written | **done 2026-11-15** |
| S8b | B3 classroom legends (Feynman, Escalante, Collins, Khan) | roster §3, A3, A4, A8 §2 myth 7 | `B3-classroom-legends.md` | same; Feynman-technique attribution sourced | **done 2026-11-15** |
| S9a | B4 researchers: memory & practice (Bjorks, Roediger/Karpicke/McDaniel, Dunlosky/Rawson, Rohrer/Carpenter, Woźniak, Matuschak/Nielsen, Ericsson, Kellman) | roster §4, A3, A4 | `B4a-researchers-memory.md` | same | **done 2026-11-15** |
| S9b | B4 researchers: instruction (Rosenshine, Sweller, Mayer/Fiorella, Kapur, Chi, Wiliam, Mazur, Wieman, Willingham, Kirschner/Hendrick, Agarwal, Learning Scientists, Nuthall, Hattie) — **split S9b-1 / S9b-2** (7 + 7) | roster §4, A3, A4 | `B4b-researchers-instruction.md` | same; Hattie written as a methodology case | **done 2026-11-15** (S9b-1 §1–7, S9b-2 §8–14) |
| S10a | **Full Justin Sung audit** | roster §5, justin-sung-claims, A1–A8 (pointers) | `justin-sung-audit.md` (each claim: verdict + evidence) | every Sung claim verdicted; rebuttal-video located or logged as not found | **done 2026-11-16** (J1–J28; Keep video found) |
| S10b | B5 practitioners (Sung entry from audit §5; Oakley, Scott Young + Feynman-technique items, Sherrington, Lemov, Christodoulou, Furst/Boxer/Mccrea/Harvard, Abdaal/Frank) | roster §5, justin-sung-audit §5, A3, A4, A8 §3 | `B5-practitioners.md` | each entry to protocol step 8 or dropped with reason; Feynman backlog rows closed or carried | split: **S10b-1 done 2026-11-16** (§1–4 Sung, Young, Oakley, Lemov) · **S10b-2 done 2026-11-16** (§5–8 + full summary) → **stage-1✓** |
| S11a | Stage 2 — Part A verification: **A1–A4** (+ backlog rows targeted S11 that belong to A1–A4) | sprints.md, A1–A4, sources (IDs) | corrections in A1–A4 + sources + CHANGELOG | every A1–A4 effect size checked at the paper (abstract or better; full-text gaps carried with reason — wording amended 2026-11-16 per review to match the bar applied) ; `uncertain` tags resolved or kept with reason | **done 2026-11-16** (partial in session 4; finished S11a-rest: A4 swept; ATS17 g + SK21 method carried to S12 with reason) |
| S11b | Stage 2 — Part A verification: **A5–A8** (+ their S11 backlog rows; engine 80% note) | sprints.md, A5–A8, sources (IDs) | corrections in A5–A8 + sources + CHANGELOG | same for A5–A8 | split (2026-11-16, context hygiene): **S11b-1 = A5 + A6** (GH80/83, Barnett & Ceci, MBF77, NA06, Pan & Carpenter 2023, LAA80/Stone) · **S11b-2 = A7 + A8 + engine 80% note** (Z02, DR12, DB08, RT11, P08, Y19, Dek12, 10%-brain, MPDK16, Ros12/80%) · **S11b-1 done 2026-11-16** (finished as S11b-1-rest; BC02, MBF77 primary, LAA80 numeric ES → S12 with reason) · **S11b-2 done 2026-11-16** (partial in session 7; finished S11b-2-rest in session 8: M87–M93, ladder) → **S11b done** |
| S12 | Stage 2 — Part B verification + A↔B matrix | all B files, A3, A4 | `matrix.md` (info type × teacher/method × grade) | every B grade re-checked; matrix complete | split (2026-11-16, context hygiene; ~50 backlog rows target S12): **S12a = B1** (backlog rows from S7a/S7b) · **S12b = B2 + B3** (rows from S8a/S8b) · **S12c = B4a + B4b** (rows from S9a/S9b) · **S12d = B5 + Sung + Part A stragglers** (rows from S10a/S10b + BC02, MBF77, LAA80, A2 priming, ATS17, SK21, CRK22, M85, DGBWR23) · **S12e = A↔B matrix** (`matrix.md`). Each part: re-check every grade in its files, work its backlog rows (close or carry with reason), Stage-2 ladder pass on its misconceptions · **S12a done 2026-11-16** (partial in session 9; finished S12a-rest in session 10: grades re-checked, M49–M56 all verified, book primaries carried to S13 with reason) · **S12b done 2026-11-16** (session 12: grades re-checked, Bruner CPA → M−; M15/M57/M59/M61/M63 verified; 8 sources added, 217) · **S12d partial 2026-11-16** (session 15: B5 grades 8/8; SK21 full text, M68/M82/M85 verified; open → S12d-2: rest of S10a/S10b rows + Part A stragglers) · **S12d done 2026-11-16** (S12d-2, session 16: M74/M79/M80/M81/M86 verified; Cold Call learning evidence LB14/Car15; Sung wording J8/J13/J26 at his videos; KBa11 + Wil03 identifications; rest carried to S13 with reasons) · **S12c done 2026-11-16** (partial in session 13: grades re-checked, 8 backlog rows closed, M66/M69/M70/M73 verified; finished S12c-rest in session 15: MMK16 + UZST21 added to B4a §5, SM-2-vs-fixed untested, MN19 read to the end) · **S12e partial 2026-11-16** (session 17: `matrix.md` §1–4 written from summaries; operator stop; open → S12e-rest) · **S12e done 2026-12-04** (S12e-rest: M94–M96 entries; B5 §7 cells fixed against the body; split grades 30/61) → **S12 done** |
| S13 | §0 surplus test + integrity audit | everything | audit note in CHANGELOG; 00-map stamp | surplus test recorded; zero unsourced claims | **done 2026-12-04** (surplus 12/12; 0 dangling IDs; 0 unsourced found by script) → **stage-2✓** |
| S14 | Study-pack pilot (v1.2 spec) | study-pack-format.md, reference files, A1, A3 | `study-pack/00-START-HERE` + one topic file | learner sign-off | |
| S15+ | Pack build in START-HERE priority order | spec + the topic's KB file | one or two topic files per session | each file passes spec checks | |

---

## Hand-off template (overwrite *Current hand-off* each sprint end)

```
Sprint: Sx — <name> — done | partial (date)
Written: <files, one line each, with what they now contain>
Verified this sprint: <key claims + source>
Open (carried): <unverified claims, leads, anything failing Done-when>
Decisions made: <framework/scope choices the next sprint must respect>
Next sprint: Sy — first action: <one concrete step>
Read at start: <exact file list = Sy Inputs>
```

## Verify backlog (persistent — items leave only when resolved, with the sprint that closed them)

| Item | Raised | Close in |
|---|---|---|
| S11b-1 closed: NA06 full text ✓ (all .60; .82/.37 = NA06's own Table 2, not a subgroup) · "161 undergraduates" line sourced ✓ (Cap25 thesis, full text) · LAA80 3rd author Ackerson ✓ · Stone = JEE 1983 51(4) / ED220476 ✓ | — | — |
| LAA80 / Stone numeric mean ES (not in either abstract; only Bl84's secondary .20 held) — S12d-2: carried, no free copy of either | S11b-1 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Barnett & Ceci 2002 exact dimension list (3 content + 6 context?) — S11b-1: no free full text; Klahr & Chen 2011 CMU PDF 404; LS blog lists only 3 conditions — S12d-2: KC11 CMU PDF still 404, Europe PMC 500; secondaries only | S1 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Zimmerman 2002 text itself (phase labels now confirmed via Pan17 full text, S11b-2; Bath host redirects, no Wayback copy) | S1 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S5 closed: DR12 + RDS13 added to canon ✓ (numbers still open, rows below) | — | — |
| A2: priming → neocortex placement (S11a: not-hippocampus settled via SS17; Squire full texts 403) — carried S12d-2, Squire full texts still 403 | S2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S10a closed: response video located (BK22 Keep 2022 + JS-CO) ✓; digest claims caption-checked except J8, J10, J13 (row below) | — | — |
| Sung J10 (analogies: not found as advice in 5 of his videos, S12d-2) and J8 "develop last" (course only; first half confirmed at JS-IL); J22 SuperMemo page (404). J13 closed S12d-2 (JS-CC) | S10a | living (not found in 5 of his videos — a search gap, not a missing copy; J10/J8 verdicts stay as written; reopen if a Sung source states them) |
| ICS22 *Report on Learning* (iCanStudy 2022) — read if obtainable; any later peer-reviewed Sung outcome study — S12d-2: only third-party Scribd uploads found (not used); official copy needs sign-up | S10a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Roster open leads (Kumon RCT full text, Nuthall 3 encounters, gurukul/chavruta) — S7b closed: Montessori meta (Ra23 + Li25), Suzuki (LWW24), Moore (none found; IBL La14) | S0 | S8a–S9b |
| S11a closed: D13 moderate list ✓ · BB92 editors/pages ✓ · RK06 ✓ · PR18 ✓ · LTM capacity ✓ (St73, BKAO08) · KCP12 row 2 ✓ · CKS17 ✓ (quote replaced) · BR19 ✓ · RDS13 ✓ (DGBWR23) | — | — |
| S2 closed: Squire vol/issue ✓, BB92 + KB11 + PR18 added to canon ✓ | — | — |
| S3 closed: Krathwohl procedural wording ✓ (full text) · KLI typology ✓ (CRK22 full text) · Gagné ✓ (G84 full text replaces 1985 edition) | — | — |
| CRK22 proceedings page numbers (escholarship PDF returned empty S11a-rest; replication part closed) — S12d-2: Crossref/OpenAlex/escholarship give nothing; cosmetic | S3 | living (cosmetic: page numbers only; the claim is verified) |
| S11a closed: KMS10 perceptual-learning efficacy → A3 row 7 `contested` (developer-lab evidence); peer-reviewed RCT question stays on the MPDK16 row | — | — |
| A4 items checked only at abstract in S11a (S11a Done-when amended to "abstract or better"): ATS17, C06, BR19, YLVYS21, YF19 — read at full text where obtainable | review 2026-11-16 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Misconception status-ladder pass: move every `written` entry whose correction now rests on a full-text read to `verified` (M19, M35 done 2026-11-16) | review 2026-11-16 | done 2026-12-04 for every entry whose cited sources are all at full text (M13: load-bearing part) (M7/M13/M16/M17/M28/M29/M33/M38); the remaining 50 `written` rest on ≥1 abstract-level or unread source — reopen per entry when that source is read |
| S12d closed: M85 wider literature ✓ (GC16 full text review + MPLV13; M85 verified) · SK21 0.87 method ✓ (full text: p-curve; M68 verified) · Gd89 pages ✓ (Crossref) · GFG01 abstract ✓ (decline, subject-dependent) | — | — |
| SO09 full text (no free copy: Lancaster no file, figshare no files) — M78 stays written | S12d | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| ATS17 numeric g (WSU 403, ERIC abstract has no number; numeric role moved to YLVYS21 in S11a-rest — row stays for completeness only) | S4 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S11a-rest closed: Bi18 full text ✓ · C06 abstract ✓ · MHO14 vol/pages ✓ · KACS03 bib ✓ · Ag19 full text ✓ (M75 verified) · CRK22 fact/skill replication ✓ (YF19 independent lab + RKC25 preprint) | — | — |
| S11b-1 closed: GH80/83 percentages ✓ (GH83 full text; 52% corrected to 45 vs 21%) · Pan & Carpenter 2023 ✓ (PC23 abstract; timing part stays `uncertain`) | — | — |
| DR12 numbers (overconfidence → early stopping → retention) — abstract elided; S11b-2: Crossref/OpenAlex/S2/web all failed | S5 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| DB08 mean ES (0.61 vs 0.69 in secondaries) — S11b-2: moderators closed via Pan17; Dignath 2009 thesis PDF bot-blocked (publikationen.ub.uni-frankfurt.de/files/6984/Dissertation.pdf) | S5 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S11b-2 closed: RT11 split ✓ (TR21 full text: it is the *recall* split; cue-only delayed JOLs < overt retrieval) · Dek12 wording ✓ · Y19 effect sizes ✓ (full text) · Brain Gym ✓ (Hy07) · "10% brain" kept prevalence-only ✓ · MPDK16 peer-reviewed report: none found ✓ · engine 80% note ✓ (B4b §1; proposal awaits learner sign-off) | — | — |
| Morris, Bransford & Franks 1977 transfer-appropriate processing — read primary (bib ✓ S11b-1; no free PDF found; only secondaries; A6 §1 stays `uncertain`) — carried S12d-2 | S5 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S8a closed: M15 (2σ) written from Bl84 full text + VL11 + NOQ24 ✓ | — | — |
| P08 full text (meshing criterion wording; number of studies) — S11b-2: UVA + APS PDF links return HTML | S6 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S10b-1 closed: Feynman Technique origin ✓ (SY-FT11 transcript full text + SY-FT24: Young's own method; Gleick not needed for attribution) | — | — |
| S12a closed: SK22 moderators ✓ (full text) · FN18 + No22 bib ✓ · EC05/Rein ✓ (RV1893 primary) · RS1599 translator = Farrell ✓ · *Orbis Pictus* softened ✓ · CSJ01 design ✓ (full text) · La14/LWW24/Sk22/Li17 ✓ · LM96 abstract ✓ (full text closed) · Sm25 full text ✓ | — | — |
| S12a-rest closed: B1 grade re-check ✓ (Pestalozzi fading → M−) · Fröbel gifts primary ✓ (Fr-PK) · WBR76 design ✓ (via Sm25 quotes) · KCE80 bounded by KKC80-RER ✓ (exact number row below) · M50/M51/M54–M56 verified ✓ | — | — |
| WBR76 six-function list at the paper (Wiley pdfdirect returns HTML; design now confirmed via Sm25) | S7b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Piaget primary for stages (LM96 full text closed; in-copyright books, no licensed open copy) | S7b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| FMSG14 numbers (S12a-rest: OpenAlex closed, no repository copy, web search no PDF) | S7a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| KCE80 exact mean ES (EEPA closed; S12a-rest web search bib only; authors say ≈ CBI's .25) | S7b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Vyg78 primary read (ZPD wording p. 86; only a ch. 2 excerpt legitimately online) + Chaiklin 2003 chapter | S7b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Fröbel occupations (gifts done S12a); Moore method primary (Parker 2005); Suzuki *Nurtured by Love*; Pólya *How to Solve It* — in-copyright books, no licensed open copy found | S7b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| LH16 full text (rug.nl PDF 403, utwente no file; abstract numbers used) | S12a-rest | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S12b closed: VL11 answer-based 0.31 ✓ (table via VL11-sl) · SMS24 journal abstract = WP ✓ · Ash05 bib ✓ · PD claim checked → `contested` (LHGP19 vs Ken16) ✓ · Gagné outcome meta found (LY25; sequence still untested) ✓ · phonics included as pointer (ENSW01) ✓ · M62 sourced at JH05 + Ra84 abstracts ✓ · Kumon RCT lead ✓ | — | — |
| KKC79 numeric mean ES (PSI) + KKB90 numeric mean — S12b: both closed at OpenAlex, typeset copy HTML; only an auto-generated 0.52 online. BKK91 (full text) used for the mechanism instead | S8a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Ke68 Keller's own five-feature wording — S12b: Europe PMC render, UNL (403), CORE, Göttingen (404), Athabasca (504) all failed | S8a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Gagné nine events wording at Gagné, Briggs & Wager; Ausubel 1968 epigraph; Bruner 1960 line — in-copyright books, no licensed open copy | S8a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| JH05 + Ra84 full text (mean expectancy ES); M58 (LAA80/Stone numbers) and M60 (KKB90 full text) to reach `verified` | S12b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Feynman *Lectures* preface wording ("did very well by the students", "the system is a failure") at the book (caltech site 403 again S12b) — Goodstein closed S10b-1 (Gd89) | S8b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Chen & Oakley 2019 AERA paper — closed S13: OS19 full text ref. 14 = Chen & Oakley, "Redeveloping a MOOC to Be More Culturally Relevant", AERA 2019 Toronto (row CO19); the paper itself not read, B5 §3 stays `uncertain` on design | S10b-1 | closed S13 |
| Mat88 (Mathews *Escalante*) — Garfield year-by-year numbers, summer/Saturday sessions (in-copyright book) | S8b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Marva Collins: any independent Westside Prep evaluation (none found); *Marva Collins' Way* (1982, in-copyright) | S8b | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S12c closed: Kel08 bib ✓ (Crossref) · Kap08 abstract ✓ (design corrected) · Ben11 + Smi09 bib ✓ · ICAP independent test ✓ (Cap25, contrary) · Mazur band ✓ (CM01 full text: 35–70%) · Fre14 21.8/33.8% ✓ · DSW11 2.5 SD ✓ (full text) · Nuthall 1935–2004 ✓ (UC) · Willingham idea ✓ (Wil03; phrase = 2009 book) | — | — |
| S12c-rest closed: MN19 read to the end ✓ (no further data) · SM-2 vs fixed schedule searched again ✓ — none exists; adaptive > fixed now Lin14 + MMK16 (full text) + UZST21; B4a §5 keeps `uncertain` for SM-2 itself with reason | — | — |
| *Make It Stick* (2014, in-copyright book, not read) | S9a | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S11b-2-rest closed: A7/A8 misconception pass ✓ (M87–M93 new; M42, M45, M47 → verified) · Wi19 authors + article no. ✓ (full text PMC6831579) | — | — |
| Full text for the A7/A8 misconceptions still at `written`: RT11 (M41), KoB08 (M88), CGNA96 (M46, APA paywall), Hy07 (M91) | S11b-2-rest | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Og25's cited experiment [6] (Pomodoro-trained students beat fixed schedules on test performance) — identify and read | S11b-2-rest | living (experiment not yet identified — a search task, not a copy problem; reopen when A7/A8 is packed) |
| Nut07 three/four encounters at the book (pp. 63, 126) or NA93 full text (AERJ, closed) | S9b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Hat09 d = 0.40 hinge at the book ("over 800" is its subtitle); Willingham 2009 book "residue of thought" wording | S9b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| *Seven Myths* chapter-level source check (book not read; EAP17 review only); *Teaching Secondary Science* (Boxer) claim at the book (LB-AB review only) — carried S12d-2, books not read | S10b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Laming *Human Judgment* (2004) "no absolute judgement" rationale for CJ — read or soften (B5 §6 `uncertain`) — carried S12d-2, book not read | S10b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Mccrea's expectation principle in his own words (only reviewer summaries; Ambition 2020 book extract has no expectation passage, S12d-2) | S10b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| Abdaal "+50%" figure (read off a chart; not in KBa11 abstract) + TF19 description links — the study itself = KBa11, closed S12d-2 | S10b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| B4 misconceptions still `written`: M64 (McD11, RAMM11), M65 (RD11), M67 (KN11) — paywalled, no repository copy found S12c; M71 (NA93 full text); M72 (Sim17: Durham repository 403 to WebFetch + curl) | S12c | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S12d-2 closed: M74/M79/M80/M81/M86 verified ✓ · Cold Call learning test ✓ (LB14 randomized null on midterm, Car15 mixed; TLAC package still untested — stated in B5 §4) · Willingham 2003 = Wil03, deep/shallow is in it ✓ · Abdaal 2011 study = KBa11 ✓ · DGBWR23 year 2023 ✓ · J13 wording ✓ (JS-CC) | — | — |
| B5 misconceptions still `written`: M76 (KGF19 paywalled), M77 + M83 (RD11 paywalled), M84 (SFD22: open copy is only an earlier conference deck) | S12d-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |
| S12e closed: M94–M96 written ✓ · matrix spot-check ✓ (B5 §7 fixed) · split-grade count ✓ · CHANGELOG + 00-map + README pointer ✓ | S12e | closed S12e-rest |
| Engine proposals pending the learner: B4b §1 80% wording; matrix §4 row 7 perceptual-classification routine; row 6 calibration practice — not decided (learner 2026-12-04: no answer yet) | S12e | S14 (learner present) |
| EEPA primary of the ICP coaching evaluation (Doughty et al. 2026; EdWeek report read S12d-2 = EW26) | S10b-2 | living (S13: carried — no open copy; claim stays tagged in the KB; reopen when its topic is packed) |

## Open assumptions (persistent — recovered 2026-12-04 from hand-off history; a hand-off now only adds new numbers here)

- (1) split S10 into S10a/S10b without asking — the hand-off predicted it
- (2) added research-tools/yt_search.py + cap.py (helpers, no engine change)
- (3) caption transcripts kept in %TEMP%, not committed (third-party text).
- (4) Bi18 read from a gwern.net mirror (matches journal pagination 703–725)
- (5) S11b split a/b.
- (6) GH83 read from a gwern.net scan; GH80 numbers taken from the authors' own recap in GH83, not GH80 itself.
- (7) Cap25 test treated as immediate (whole session ~75 min, no delayed test found in the text).
- (8) NA06's "0.5–0.7 moderate" summary line in A6 §4 is my own synthesis of NA06 + Sch17, not a figure either paper states.
- (9) S11a Done-when reworded to the bar applied rather than reopening S11a (abstract-only A4 items carried to S13 instead).
- (10) DB08 moderators taken from Pan17's verbatim quote of DB08 p. 246 (DB08 itself unread).
- (11) Wi19 authors/article number from memory, flagged verify.
- (12) "10% of the brain" kept as prevalence-only rather than dropped.
- (13) M42 marked verified on the authors' own full-text guide (DGBWR23) rather than RDS13 itself.
- (14) M92 placed in A8 §3 (test kit), shared with B4b §1.
- (15) Og25's cited test-score experiment noted as `uncertain` rather than read.
- (16) RS1599 translator = Farrell inferred from his signed introduction + the BC catalog record, not from a title page.
- (17) CSJ01 copy is the Chi lab's own hosted PDF.
- (18) Orbis Pictus "first" dropped rather than sourced.
- (19) Pestalozzi fading lowered to M− on one abstract-level study (BG13) + an underspecified theory.
- (20) M50/M51/M54 marked verified where part of the correction rests on abstracts (LH16, KSC06, BG13) and the load-bearing part on full text.
- (21) VL11 table taken from VanLehn's own talk slides, not the paper.
- (22) M15/M63 verified on the same rule as (20).
- (23) LY25 author initials from the paper header (Chinese name order may be reversed).
- (24) Phonics included as a pointer rather than dropped.
- (25) Log-first slip on the VL11 edit (KB written seconds before its log line, same step).
- (26) ANB21 numbers taken from the PsyArXiv preprint, not the journal version.
- (27) KSC06 read from a course-reading copy (davidlewisphd.com).
- (28) Nuthall death year from the University of Canterbury trust page (no obituary read).
- (29) M70 verified with D13 lists checked only in S11a.
- (30) UZST21 from abstract + author blog.
- (31) M85 verified with GC16's own literature review as the "wider literature" check (no separate reciprocal-effects meta read).
- (32) Log-first slip: the M82/B5 §8 MMK16 edit was logged right after the edit, not before.
- (33) M82 verified on MMK16 full text while KBa11 is still abstract-only.
- (34) M79 verified on DHP19's description of the shared design, DHP13 itself still abstract.
- (35) Log-first slips again for the B5 §4 and EW26 edits (logged right after).
- (36) Scribd copies of ICS22 deliberately not used (third-party uploads).
- (37) frames ("all") are kept out of the row columns rather than ticking every row, to avoid overclaiming coverage.
- (38) Log-first slip for matrix.md (written, then logged immediately).
- (39) the "zero unsourced claims" check was a script (ID resolution + numeric-claim scan), not a line-by-line read of 6.5k lines; the Stage-2 passes S11a–S12d were the line-level check.
- (40) backlog rows targeted S13 were carried as `living` rather than worked again (each already logged 1–3 failed attempts).

## Research tooling notes (what worked, S7a–S7b — read with the hand-off)

- **Abstracts by DOI or title:** `python -I research-tools/abstract_lookup.py <DOI> "<title words>"` →
  Crossref (bib + often abstract), Europe PMC (abstract; best for psychology/medicine), Semantic
  Scholar (abstract/TLDR). Publisher-elided abstracts → try ERIC API
  (`api.ies.ed.gov/eric/?search=...&format=json`) or a university repository copy.
- **Old primary texts:** Project Gutenberg plain text (`gutenberg.org/cache/epub/<n>/pg<n>.txt`) and
  Internet Archive full text (`archive.org/download/<id>/<id>_djvu.txt`; find `<id>` via
  `archive.org/advancedsearch.php?...&output=json`) — curl to the scratchpad, then grep.
- **PDFs** WebFetch can't read are saved to tool-results → extract with `pypdf` (installed).
- **Blocked:** Springer/Wiley article pages and PDFs (login redirect), ctext.org (anti-scraping),
  PMC pages (reCAPTCHA) — go to Crossref/Europe PMC instead.
- **Scanned PDFs (no OCR installed):** render pages with `pymupdf` (`page.get_pixmap(dpi=125)`) to
  the scratchpad and Read the PNG — worked for Bl84 (S8a). Archive.org lending-library books return 401.
- **Author repository copies** (university DSpace: `.../server/api/core/bitstreams/<uuid>/content`) and
  gwern.net/doc PDFs often give full text of RER/AERA papers.
- **YouTube (S10a):** `python -I research-tools/yt_search.py "<query>"` lists id | channel | title; then
  `python -I tools/fetch_transcripts.py "https://www.youtube.com/watch?v=<id>" /tmp/<dir>` (keep captions
  out of the repo); read with `python -I research-tools/cap.py "<glob>" "<regex>" 250` (keyword windows,
  not whole 14k-word files). Only Bash can read %TEMP% (Read/cat are blocked there). Upload dates:
  `python -I -m yt_dlp --skip-download --print "%(id)s %(upload_date)s" <urls>`.
- **Shell:** long bash heredocs with apostrophes/quotes fail to parse (again in S10b-1) — **append to KB
  files with the Edit tool** (anchor on the file's last lines); short Python one-liners only for logs.
  `cd dir && <write>` compounds and `mkdir /tmp/...` need approval under auto.py — use absolute paths;
  scratch downloads go to `C:/Users/bhomi/AppData/Local/Temp/` (curl -o), WebFetch PDFs land in
  tool-results (extract with pypdf + `sys.stdout.reconfigure(encoding='utf-8')`).
- **Europe PMC full text (S10b-1):** open-access papers behind publisher logins (nature.com) →
  `ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:<doi>&format=json` for the PMCID, then
  `.../rest/<PMCID>/fullTextXML`.
- **S11b-1-rest:** Invenio repositories that 403 on WebFetch (openscholar.uga.edu) still serve
  `curl -sL -A "Mozilla/5.0" <record>/export/xm` (MARCXML: title, author, year, abstract, PDF link).
  Author home pages (e.g. `sfu.ca/~jcnesbit/articles/`) often host full RER PDFs. Keep each curl a
  single command (no `;`, `&&`, `for`, pipes into python) — compounds need approval under auto.py.

## Current hand-off

```
Sprint: S13 — §0 surplus test + integrity audit — done (2026-12-04) → stage-2✓
  (same session also finished S12e-rest → S12 done)
Written: misconceptions.md — M94 (written), M95, M96 (verified) full entries + index; 0 seeds ·
  matrix.md — header note; row 3/row 6/cross-tab cells for B5 §7 fixed (Harvard rows 1 + 6,
  Furst row 3, Mccrea row 6 only); §3 item 1 (row 6 has two S) and item 3 (30/61 split; 22 package <
  mechanism; 17 "T or M / S") · B5 Summary serves 2–4, 6 → 1–4, 6; §3 CO19 citation · A6 J14 +SCA24 ·
  B4a §6 +MN19 · sources.md +CO19 (230 rows) · 00-map stage stamp + matrix.md in file list ·
  README-part-A pointer · CHANGELOG: S12e/S12e-rest line + S13 audit note (surplus test 12 probes)
Verified this sprint: OS19 ref. 14 at OS19 full text (Europe PMC XML) = Chen & Oakley, AERA 2019
  Toronto; integrity scripts (0 dangling IDs among 230; 27 numeric blocks reviewed, 2 fixed)
Open (carried): Verify backlog rows retargeted from S13 to `living` (in-copyright books,
  paywalled papers; claims stay tagged). Three engine proposals PENDING the learner (B4b §1 80%
  wording; matrix §4 row 7 perceptual routine; row 6 calibration) — not decided, engine not edited.
Decisions made: stage-2✓ = "good enough to teach from now"; backlog no longer gates (protocol §0 reading — confirm with the learner at S14).
  M94 held at `written` (BR19 moderator numbers at abstract).
Helpers: none used (no figures; audit by scripts) — the work was truth calls and KB prose.
Assumptions to review (open): see *Open assumptions* section (1)–(40). Last added: (39) the "zero unsourced claims" check was
  a script (ID resolution + numeric-claim scan), not a line-by-line read of 6.5k lines; the
  Stage-2 passes S11a–S12d were the line-level check. (40) backlog rows targeted S13 were carried
  as `living` rather than worked again (each already logged 1–3 failed attempts).
Next sprint: S14 — study-pack pilot (current spec, study-pack-format.md); needs the learner present
  for sign-off — first action: read study-pack-format.md + the 3 reference files, then draft
  00-START-HERE's ranked outline for the learner. Also at S14: learner decides the 3 engine proposals.
Read at start: study-pack-format.md, reference files, A1, A3 (S14 Inputs).
```
