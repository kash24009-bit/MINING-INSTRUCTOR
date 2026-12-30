# Lane P1 · where it stands (Maths Ch 9, 10, 11, 5) · paused 26 Dec 2026, 12:12 pm, on Kashvi's word

**Done and saved (commit 361ab59):** idea maps, Packs and Banks of all four chapters, gate PASS, each Pack read through once by the builder: Ch 9 (17 ideas), Ch 10 (23), Ch 11 (18), Ch 5 (21).

**Not done:** the independent check. The helper was cut off by the usage limit in the middle and reported nothing, so none of the four chapters counts as checked yet.

**Next, when lane ONE says resume:**
1. `python3 instructor/tools/lane.py start P1` (newest pack.py: a whole question before a case part, `model,<uid>,` rows, repeated value points once).
2. Rename `instructor/packs/MAT-pack-notes-P1.csv` to `MAT-pack-notes.csv` (P2 has one too; lane ONE joins the lines) and add the models chosen by hand in the read-through:
   Ch 9 2024C-65S1-Q14 · Ch 10 2024C-65S3-Q16, 2023-6551-Q30B, 2023-6553-Q28B · Ch 11 2023-6551-Q25, 2024-6551-Q34B, 2026-6551-Q35A · Ch 5 2026-6551-Q22A.
3. `instructor/tools/p1_pack.py` swaps text in pack.py and stops when it no longer finds it. Still worth asking lane ONE for: miner's notes with brackets inside brackets marked as notes, "the scheme marks ..." as a note, the lead-in printed with a shortened model question too, a question that stands alone first among the examples of a twist. The other mends are in the new pack.py or replaced by the `model` rows.
4. Rebuild the four chapters, gate, then a fresh helper's check (15 quotes and 15 numbers a chapter, headings, secrecy), mend, save, one message to lane ONE per chapter.

- `python3 instructor/tools/p1_dump.py . <ch> list|ideas` prints a chapter's questions; a reserved or held one shows its kind only.
- NCERT section numbers come from knowledge of the rationalised printing, not from a PDF (MI-00 D12): the Professor's own PDF wins.
