# Lane P7: where it stands (Physics Ch 8, 11, 12, then the update of Ch 2)

*Saved 25 Dec 2026, 11:26 IST, when lane ONE asked every lane to save and stop until after 9:35 pm.*

- **Ch 8, idea map done:** all 214 questions were read; `PHY-CH08-rules.csv` puts them into 19 ideas in NCERT order, the 94 questions on the bands of the spectrum one by one (rules `uid:`). Its section lines (with those of Ch 11 and 12, 24 in all) wait in `instructor/ledgers/incoming/P7-ncert_sections.csv`; the shared `instructor/packs/ncert_sections.csv` on this branch is untouched. If lane ONE has not merged them yet, put them back on disk before building: `python3 -c "import sys; sys.path.insert(0, 'instructor/tools'); import lane; print(lane.apply('P7'))"`. No question of the mined years is on visible rays alone (8.4.4).
- **Needs the newest `pack.py`** (rules `uid:` and `code:` with keywords in Physics, asked of lane ONE and being taken in): `git fetch origin claude/pensive-ride-9fyc5h && git checkout FETCH_HEAD -- instructor/tools`. With the older one the `uid:` rules are passed over and all band questions fall into one idea.
- **Ch 11 and Ch 12:** only the section of each syllabus topic is entered. Still to do: read every question, write the rules (Ch 12: the de Broglie link, code PH-12-031, belongs to 12.6; Rutherford's limitations open 12.4).
- **Ch 2:** nothing begun; it needs a rebuild from vault B13 with the L-43 filter.
- **Next:** build Ch 8, gate, read it through as her Professor would, a fresh helper's check of 15 quotes and 15 numbers, save; then Ch 11, 12, 2 the same way. No Pack or Bank of this lane exists yet.
