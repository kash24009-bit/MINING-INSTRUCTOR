# Where the work stands (paused on her word, 26 December 2026, 12:12 pm: "pause. and save.")

Everything built so far is on GitHub. Nothing wakes up by itself: the wake-ups of the lanes and of PE and English are switched off (her own daily tasks are not touched).

**The packed file "workbench 26 Dec (spoilers inside, like a KEY).tgz"** holds the helpers' working files, the checkers' notes on the prediction papers and the small check scripts. It is packed so that nothing of the papers can be read by accident. Unpack it into the scratchpad of the session that goes on; never print its notes.

## Prediction papers (first thing on "resume")
1. **Typesetting, Maths and Physics** (helper `a6147afda69a30749`, notes `mend-math/notes.md`): the new version is `mathtext_new.py` here. It sets 27,982 vault texts without an error. Open: its last list (units with powers, a degree sign in a denominator, one energy unit, left upper indices, one pair of ratios), a look at the page, then it replaces `mathtext.py`.
2. **Typesetting, Chemistry** (helper `a0fac08ba13b6517c`, notes `mend-chem/notes.md`): already in `chemtext.py`, 849 texts changed, none broken. Open: compare the last two steps (layout only), position numbers in names, tables, a look at the page, the report.
3. **Scheme drawings** (helper `aabbe288d49c217de`, notes `mock-drawings/notes.md`): `schemecrop.py` is mended and in use; `schemecrop_hand.py` here holds the boxes set by hand, not taken in yet. Open: those boxes, four drawings of the papers' KEYs, the mocks' drawings cut once more, then the hash check of the tracked pictures.
4. Then: build papers, banks and mocks again (`papers.py`, `bank.py`, `mocks.py`), run the checks by code (`lint_html.py`, `words.py`, `foot.py`, `gone.py`, `gone2.py`), save, and fresh second helpers with `brief-check.md`: nine papers, then lists, banks, mocks.
Until step 4 is done, no prediction paper is cleared.

## Lanes (after the prediction papers)
- P2 (Maths 3, 4, 13, 6): built, checked, merged. Its second small check of the mended places was cut off.
- P1 (Maths 9, 10, 11, 5): built, gate PASS, fresh check still to come; no wake-up, wake it by message.
- P3 to P8: wake-ups were set for Monday 28 December (09:40, 09:44, 14:45, 14:49, 19:50, 19:54) and are switched off now; switch them on again or wake them by message.
- PE and English (branch `claude/pe-english-2027`): fresh check of papers and mocks was running.
- After every merge: rebuild the lane's Packs here with the newest `pack.py` and `held-2027.csv`, then `gone.py` (counts only).
