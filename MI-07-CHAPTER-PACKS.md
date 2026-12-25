# MI-07 · How a Chapter Pack is built

*Written Mon 7 Dec 2026 (MI-00 D9–D12). The Pack is the fuel of every class: her Professors take every board fact they teach from it and never from memory (INSTRUCTOR.md §1, §6.1). Read this file whenever a Pack or a Bank is built or updated.*

## 1 · What goes out
| File | What it is | Where she puts it |
|---|---|---|
| `packs/<Subject> Ch <nn> Chapter Pack.md` | The board lens of the chapter, in NCERT teaching order, at most 34 KB without its first page (40 KB in the case named in section 4). In front of it the page **Priorities** (MI-00 D18): every idea in one table by the marks it has carried, how often and in which years it was asked, how it is asked, HIGH, MEDIUM or LOW for 2027 with the evidence in half a line; LOW ideas stand in it too | That subject's project knowledge (one file per chapter: LESSONS L-09) |
| `packs/<Subject> Ch <nn> Chapter Bank.md` | Every usable board question of the chapter with its scheme lines word for word, grouped by idea | Only if a Professor asks |
| `instructor/packs/<SUB>-CH<nn>-ideas.csv` | The idea map the Pack was built from: idea, NCERT section, topic_id, pattern codes | Stays here; the next update starts from it |
| `instructor/ledgers/pack_used.csv` | Every uid a Pack or Bank quotes (date, pack, uid) | Stays here; such a uid never enters the reserve (MI-00 D11) |

## 2 · The steps (each ends in `python3 tools/mi.py save`)
1. **Load** the subject's vault (`tools/mi.py vaults`) and the reserve (`instructor/ledgers/reserve.csv`; if it doesn't exist yet for that subject, build that subject's part of it first, MI-00 D11).
2. **The idea map.** List the chapter's NCERT sections in teaching order and, inside each, its ideas (each definition, law, derivation, reaction, formula, graph, theorem or method), named as NCERT names them. Map every vault row of the chapter to one idea: through its `topic_id` (SYLLABUS names), its pattern code where the pattern phase has run (`j/CLASSIFY.csv`, VERIFIED codes only), and its stem. A row that fits no idea is listed under "other" and counted, never dropped. Save the map.
3. **Compute every number by code** (weights, years, sets, marks, types, twists, chances): per idea, over origin rows only (shuffles and variants are the same question; they add sets, not new askings); visually-impaired alternatives (`vi_alt = y`) never counted; deleted-syllabus rows counted separately and never shown as teaching items. Every count printed with its base: "asked in <k> of <N> mined years (<which>), <s> papers, <m> marks in all".
4. **Choose the quoted items.** For each idea: the model question (the best representative unreserved board question with PRINTED scheme lines; prefer the newest unreserved, a full-mark answer the board has marked), one real example per twist (simplest first), and a twin lineup of two or three versions. Never a reserved row; never a row whose paper is quarantined; never a deleted-syllabus row. Write every quoted uid to `pack_used.csv`.
5. **Write the Pack** in the order of INSTRUCTOR.md §6.1: the header; per section, per idea, the eleven points (a point with no evidence says so in one line: "not asked in the mined years (<which>)"); per piece, the practice set; per chapter, the ranked lock list, the MCQ and assertion–reason trap patterns, the derivations with their syllabus limits, the question types with their marks. Question text and scheme lines are copied from the vault word for word; anything the instructor wrote itself (a full-mark layout where the scheme gives only the points) is marked "layout by the instructor".
6. **The Bank:** every usable board question of the chapter, grouped by idea, each with its label, marks and scheme lines word for word; reserved questions listed by uid only, "reserved for mocks: don't use".
7. **The gate (INSTRUCTOR.md §5.7) as code:** every quoted uid real and unreserved; every count carries its base; no "never asked"; no deleted-syllabus item taught; every figure-dependent question either carries its figure or says "figure in the paper: ask the instructor" and is not set as practice; the size within the limits of section 4; the file renders as Markdown.
8. **Deliver:** save, and tell her in two lines: the file, its link, "add it to your <Subject> project".

## 3 · Updating a Pack
When a new year is mined: re-run steps 1–3 and 7 from the saved idea map, add the new evidence, bump "based on", and say in the reply which ideas changed their 2027 watch. When a Professor's `need:` line asks for something a Pack lacks, add it in the next BUILD.

## 4 · Traps in the mined data (checked on 7 Dec 2026)
- **The visually-impaired paper is often the origin.** Many questions were mined first from the VI paper (`55/B`, `56/B`, `65/B` and their compartment forms), so the regular sets hold them only as shuffles (`rel_to` points at the VI row). Leaving out VI rows drops real askings. Count a question as asked in regular papers when any copy of it sits in a regular paper; count questions found only in a VI paper apart; label a quoted question by a regular set where one holds it.
- **A question is reserved when any copy of it is reserved.** Check the origin and every shuffle against `reserve.csv`.
- **A part's marks.** Shuffle rows in sets 2 and 3 carry no scheme lines and often no part marks, so a part can look worth the whole question. A part's marks are its printed part marks, else the sum of its scheme lines, else its original's. Check by code that every regular main paper totals its blueprint marks (Physics and Chemistry 70, Maths 80) before trusting any weight.
- **Internal choices.** Show the marks on the side you may skip (side B) apart from the compulsory marks, or a chapter that lives in OR options looks smaller than it is.
- **Size.** A chapter with many ideas may not fit about 30 KB with every value point; keep the value points, trim repetition first, and tell her the size plainly. The page Priorities in front (MI-00 D18) isn't counted: without it a Pack stays within 34 KB, and only a chapter that can't hold 4 model answers and 12 full entries in that goes up to 40 KB; the tool says so. When room is short, the ideas that are HIGH for 2027 come first, then those that have carried the most marks (the order of the Priorities page).

## 5 · What a Pack never holds
A reserved question's wording or answer, or its command words (LESSONS L-48); a question of `instructor/ledgers/held-2027.csv` or a copy of it (her prediction papers and mocks print them); an invented or altered question; a number typed by hand; a prediction without its evidence and confidence; NCERT text from memory (MI-00 D12); a lesson (teaching is the Professors' work; the Pack gives them the board's facts).
