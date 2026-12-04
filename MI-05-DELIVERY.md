# MI-05 · Where her papers go

## 1 · Default: this repository, with direct links
- Every file goes into this repository exactly where INSTRUCTOR.md §3.3 puts it (`papers/<YYYY-MM-DD>/…`, `packs/…`, `instructor/predictions/…`) and is pushed by `tools/mi.py save` in the same step that builds it.
- A Claude Code session saves on its own branch. The reply gives, for each file, its link on that branch: `https://github.com/kash24009-bit/MINING-INSTRUCTOR/blob/<branch>/<path, spaces as %20>` (opens in the GitHub viewer on her tablet; the viewer's Download button gives the PDF). `tools/mi.py save` prints the branch and the links.
- `papers/LATEST.md` is rewritten at every delivery: the newest day's files, one line each, with its link and one-line description. "Where are my papers?" answers from it.
- `tools/mi.py boot` carries every earlier file forward into each new session's branch, so the newest branch always holds everything.

## 2 · Her teachers choose (MI-00 D4)
Her words: "My teacher could take it from the vault or whatever mining instructor want to give, like in a document or in a separate link or Google Drive … I would ask my teacher's preference." The choices the instructor can offer, once, at setup:
| Choice | How |
|---|---|
| GitHub link (default) | §1. Works from both her accounts; nothing to connect. |
| Google Drive | Only if this account has the Google Drive connector: the instructor uploads each PDF to the folder she names and gives its Drive link. Asks her to connect it if it isn't. |
| A document | A Chapter Pack or the predictions as one Markdown file she downloads and adds to the subject's project (her projects break when many files are added: one file per chapter, nothing else needed). |
Her answer goes into `instructor/STATUS.md` ("Papers go to: …") and is used from then on; a teacher's later wish changes it on her word.

## 3 · The reply after delivery (INSTRUCTOR.md §3.3)
At most ten lines: each file with a one-line description and its link, any notice, anything not done. Numbers computed. No machine codes.
