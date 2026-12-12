# MI-02 · Where the mined data is, and how the instructor reads it

## 1 · The vaults (read only; never written from here)
| Subject | Mining repository (public) | Vault file | Where it sits |
|---|---|---|---|
| Physics 042 | `kash24009-bit/pyq-physics-minning-instructions-updated` | `outputs/vault/PHY-VAULT-B<nn>-<YYYYMMDD-HHMM>-<rows>r.json` | On the Claude branch of its newest mining session. On 4 Dec 2026: batch 12, branch `claude/admiring-babbage-u99s4o`. |
| Maths 041 | `kash24009-bit/MATHS-MINING-INSTRUCTIONS` | `outputs/vault/MAT-VAULT-B<nn>-…json` | Same rule. On 4 Dec 2026: batch 0 (the 2026-27 sample paper), branch `claude/eager-heisenberg-jrf8n5`. |
| Chemistry 043 | `kash24009-bit/CHEMISTRY-MINING-INSTRUCTIONS` | `outputs/vault/CHE-VAULT-B<nn>-…json` | None yet: Chemistry's Batch 0 has not run. |

`python3 tools/mi.py vaults` finds the newest vault of each subject on any branch (highest batch, then newest stamp), unpacks it into `work/vaults/<PHY|MAT|CHE>/`, checks every file's sha256, writes `work/vaults/<SUB>/SOURCE.txt` (repository, branch, file, sha256) and prints a computed summary (rows per table, papers and years present). `work/` is never committed: the vault stays the miner's, and every session loads the newest one fresh. Never copy a vault table into a tracked file; the index (§4) is the instructor's own derived file and names the vault it came from.

The branches above are only where things stood on 4 Dec. Never trust this table over the tool's output.

## 2 · What a vault holds (the tables the instructor uses)
| Table | One row is | Columns the instructor uses |
|---|---|---|
| `l1/INSTANCES.csv` | one question-part as printed | `instance_id` (the uid), `paper_id`, `year`, `exam` (MAIN, COMPT, SQP, T1, T2), `paper_code` (e.g. 65/1/1), `q_no`, `side` (A/B of an internal choice), `part`, `section`, `marks_part`, `q_marks_printed`, `choice_pair_id`, `case_id`, `vi_alt` (y = visually-impaired alternative: never served to her), `chapter`, `topic_id`, `q_type`, `command_verb`, `has_figure`, `stem`, `options`, `givens`, `unknown`, `source_page`, `rel` (origin, shuffle, variant), `rel_to`, `syllabus_status` (IN, DELETED, VERIFY-DEL), `note` |
| `l1/STEP-AWARDS.csv` | one marking-scheme line | `instance_id`, `step_no`, `step_text` (word for word), `marks`, `step_kind`, `mandatory`, `alt_accepted`, `provenance` (PRINTED, TRANSFERRED, INFERRED) |
| `l1/FIGURES.csv` | one figure, printed or demanded | `figure_id`, `instance_id`, `fig_type`, `printed_or_demanded`, `description`, `values`, `labels_required`, `source_page` |
| `l1/CASES.csv`, `l1/FORMULAE.csv`, `l1/CONSTANTS.csv` | a case passage; a formula a row uses; a paper's constants | as named |
| `l1/BLUEPRINTS.csv` | one paper's structure | `paper_id`, `n_questions`, `total_marks`, `sections`, `choice_rule`, `bp_class` |
| `l1/FILES.csv` | one source file | `file_id`, `name`, `kind` (QP, MS), `year`, `paper_code`, `sha256` |
| `l1/ERRATA.csv` | one correction | applied by the kit when a table is read (§3) |
| `j/SYLLABUS.csv` | one 2026-27 topic | its status: a DELETED or VERIFY-DEL topic is never served |
| `j/CLASSIFY.csv`, `j/REGISTRY.csv` | a row's pattern code; a pattern's name | only after the pattern phase (MI-04); DRAFT, ALIAS or SPLIT codes are never used |

## 3 · Read every table through the vault's own kit
Layer 1 is append-only: a wrong value is corrected by an ERRATA row, never in place. A plain `csv` read of `l1/INSTANCES.csv` shows the uncorrected value. So every read goes through the kit packed inside the vault (`work/vaults/<SUB>/tools/pyqkit.py`, its `table(vault, rel)`), which applies the corrections, exactly as the miner's own reports do. `tools/mi.py` exposes it: `from mi import load_table` (or `python3 tools/mi.py table <SUB> l1/INSTANCES.csv --where chapter=07 --cols instance_id,q_type,q_marks_printed`). Never read a whole CSV into the conversation: filter it with code and print only what the step needs.

## 4 · The instructor's index (INSTRUCTOR.md §4 step 3), column by column
| Index column | From |
|---|---|
| uid | `instance_id` |
| source label | MAIN: `Board <year> · <paper_code> · Q<q_no><side>` · COMPT: `Compartment <year> · <paper_code> · Q<q_no>` · SQP: `SQP 2026-27 · Q<q_no>` (INSTRUCTOR.md §2 rule 5's format) |
| year · set · region · question number · section | `year` · last part of `paper_code` · the series (`paper_code` without its last part; CBSE prints no region name, so region stays blank unless FILES records it) · `q_no` with `side` and `part` · `section` |
| type | `q_type` (the miner's codes: MCQ, AR, NUM, DRV, CON, DEF, PRD, GRF, PRF, APP …) mapped to her words in the paper (MCQ, assertion–reason, numerical, derivation …) |
| marks | `marks_part` if set, else `q_marks_printed` |
| chapter · topic | `chapter` · `topic_id` with its SYLLABUS name |
| NCERT anchor | not in the vaults: blank until a chapter's NCERT PDF is read (§6) |
| has figure · has scheme | `has_figure` · whether STEP-AWARDS has PRINTED lines for the uid |
| internal-choice pair | `choice_pair_id` |
| concept twins | the same `topic_id` and `q_type` elsewhere; after the pattern phase, the same pattern code |
| deleted-syllabus flag | `syllabus_status` or the topic's status in SYLLABUS |
| text location | the vault file and `source_page` |
Rows with `vi_alt = y` are indexed but never served. Shuffles and variants (`rel`) are twins of their origin: a shuffle of a served question is the same question and is never served as unseen.

## 5 · Figures
A question with `has_figure = y` is served only with its figure (INSTRUCTOR.md §2 rule 5). The crop comes from the source paper: FILES names the file and its sha256, FIGURES gives `source_page` and a description. The papers are in her paper repositories (Maths `MATHS-2026`, `MATHS-MS-1`; Chemistry `CHEMISTRY-PYQ2026`, `CHEMISTRY-MS-2026`; Physics, private: `PHY-PHYSICS-2022` … `-2025-…`); attach only the one repository the figure needs. Render the page at 300 dpi, look once to place the crop, save it as `figures/<SUB>/<figure_id>.png`, record it in `instructor/ledgers/figures.csv` (figure_id, file sha256, page, crop box, date) and reuse it forever. A figure that can't be cropped cleanly means the question is not served; say so in the paper's note.

## 6 · NCERT, Exemplar, CFPQ
Not mined and not in any repository on 4 Dec 2026. An item from them is used only from a PDF she supplies: its page read once, the item copied from the page image with its exact label (`NCERT Exercise 3.4`, `NCERT p. 212 (2026-27 printing)`, `Exemplar 9.14`, `CFPQ Physics · Ch 9 · Q4`), and saved to `instructor/ledgers/ncert.csv` so it is never read twice. Never from memory.

The same rule holds, from 12 Dec 2026 (v19), for the olympiad first-round papers (NSEP, NSEC, IOQM) and the JEE Main and Advanced papers the stretch set may use (INSTRUCTOR.md §5.4), each item saved to `ncert.csv` with its exact label (e.g. `NSEP 2024 · Q12`, `JEE Main 2025 · <date and shift> · Q61`, `JEE Advanced 2024 · Paper 2 · Q7`), and for her old class documents sent with `BACKCAT` (INSTRUCTOR.md §6.6), each read once, her mistakes copied with the document's name. On 12 Dec 2026 none of these books or papers (NCERT, Exemplar, CFPQ, olympiad, JEE) is in any of her repositories.

## 7 · What the instructor never does with the data
Never writes to a mining repository or a vault; never re-mines a paper; never applies one subject's numbers to another; never uses a row whose paper is quarantined (the miner's `validate` lists them) until the miner clears it; never serves a question whose scheme lines are TRANSFERRED or INFERRED without saying so in the KEY.
