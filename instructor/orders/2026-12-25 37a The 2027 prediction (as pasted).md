# The 2027 prediction prompt, for Claude Code (repository mining-instructor), 25 December 2026

Paste everything under the line. What it stands on: file 37.

---

THE 2027 PREDICTION. My word of 25 December 2026. Write it into MI-00 as the next D number before anything else. It replaces the parts "THE WATCHLIST" and "THE WATCHLIST PAPERS" of this morning's long prompt, and INSTRUCTOR.md 6.2 and MI-03 8 wherever they differ from it. Boot first. Work of today that is already saved stays. Do this job first, then go on with the long list. My yes stands until it is done: ask me nothing in between.

THE CLOCK. Before every new piece of work: TZ=Asia/Kolkata date. Between 12:50 pm and 9:30 pm, and between 7:30 and 8:40 am, start nothing: save and stop, even if something wakes you.
HELPERS. At most four at a time. Only the main session writes ledgers, runs mi.py save and pushes. Every numbered part below ends in a save.


0. WHAT IS ALREADY PROVEN. Don't test it again and don't improve on it.
The method was chosen on 25 December by a contest on my own vaults: 18 ways of predicting, machine learning among them, nine tests (Physics, Chemistry, Maths; the papers of 2024, 2025 and 2026, each told only from the years before it).
a. The winner is a plain count. Every year weighs the same. Compartment and VI papers count 0.35, the new sample paper 0.1. Nothing cleverer won by even one mark in a hundred.
b. "It is due" is a myth. A kind of question asked in 2 of the 3 years before came back in 48% of cases when it had come last year, and in 47% when it had paused. So: no bonus for gaps, and none for "recent".
c. Chapters are almost certain, topics are strong, single kinds of question are weak. Chapter marks of 2026 were missed by 0.04 (Chemistry), 0.46 (Maths) and 0.66 marks (Physics) on average. But the 25 surest kinds of question each stood on one given paper only 16 (Physics), 28 (Chemistry) and 36 times (Maths) in 100.
   So the forecast is a list of TOPICS. Kinds of question stand inside their topic, each with its chance. Never print a kind or a question as "will come".
d. Almost word for word: 11% (Physics), 27% (Chemistry) and 17% (Maths) of the marks of 2026 had an older question that reads nearly the same. A wording asked in three or more earlier years came back in about half of all years. On one given paper it stood 8, 13 and 21 times in 100.
e. English: the form is certain, the chapter is not. Which chapter stood in which question in 2024 and 2025 said nothing about 2026.


1. RUN THE FORECAST
Save the program at the end of this message as instructor/tools/forecast.py, exactly as it stands. Then:
   python3 instructor/tools/forecast.py physics chemistry maths
These numbers must come out. If one differs, find out why before you go on.
   2026, told only from the years before | HIGH topics | they held | same number at random | a perfect list | HIGH and MEDIUM | held
   Physics   | 33 of 108 | 59% of the marks | 36% | 71% | 61 | 87%
   Chemistry | 21 of 73  | 63%              | 32% | 68% | 40 | 91%
   Maths     | 17 of 54  | 60%              | 38% | 64% | 33 | 87%
   2027: Physics 35 HIGH, 28 MEDIUM, 45 LOW, first T-11-03 (2.82 marks) and T-14-02 (2.09). Chemistry 21, 18, 34, first T-08-04 (4.97) and T-09-04 (2.94). Maths 18, 15, 21, first T-08-01 (5.31) and T-12-02 (4.95).
PE: the same rule by topic, from its own vault (main papers 1, compartment papers 0.35, sample paper 0.1, years from 2023; a question without a topic goes to its unit; "any 5 of 6" counts as printed). It has one paper a year and no kinds yet, so say on the list how thin that is. Control: told from 2023 to 2025, 17 HIGH topics of 51 held 59% of the marks of 2026, 17 at random 39%.
English: no ranking of chapters. See 2e.


2. THE PRIORITY LIST. One PDF a subject: "Kashvi · Physics 2027 · What to learn first".
a. Page 1 is the proof, three charts, each with one plain sentence under it:
   - How much of the 2026 papers I would have held after the first 5, 10, 15 ... topics of the list. Three lines: this list, topics at random, a perfect list.
   - Every chapter: marks told and marks that really came in 2026, side by side.
   - Chance told and what came: told 10, 30, 49, 70, 91% · came 14, 36, 49, 66, 81%. (The program already corrects for this.)
   And one honest line on what it missed: marks of 2026 from LOW topics, and from kinds never asked before (9% Physics, 13% Chemistry, 6% Maths).
b. Then the list. For every topic: rank · topic · chapter · expected marks · chance to stand on one paper · asked in how many years · HIGH, MEDIUM or LOW · its first three kinds of question with the marks they usually carry · a box to tick. LOW topics are on it too.
c. Then the same topics once more in NCERT order, with every chapter's marks on top.
d. One line on every page: this is where to start, not what to leave out.
e. English: one page for each of the 13 questions: what it asks, its marks and words, what kinds of question it has brought, how often, and the words the schemes pay for. Every chapter must be ready for its questions, and the page says so.


3. THE BANK. One PDF a subject: "Kashvi · Physics 2027 · The most likely questions".
a. How many: a topic gets its expected marks × 1.2 questions, rounded up, one at least and six at most. That makes about 143 in Physics, 127 in Chemistry, 124 in Maths and 112 in PE. In English: ten for every kind of question of 2e, spread over all chapters.
b. Which: go down the topic's kinds in the order of the program's kinds file, one question each, then a second round. The newest real board question of the kind that has printed scheme lines. Where a topic has carried 3 or 5 marks, at least one of its questions has that size, and at least one is an MCQ or assertion-reason if it has been asked as one.
c. Never a reserved question. First the ones a Pack already quotes or that I have been served, only then free ones, so that enough stay unseen. Enter every one in served.csv as "bank 2027".
d. A star for every wording that was asked in three or more different years: numbers blanked out, letter groups of 3 to 5 compared, similarity 0.72 or more.
e. Every question: the board's own words, its figure, its marks, its source, its kind, "asked in n of 4 years". The topic's rank, expected marks and chance stand above its questions.
f. The answers are the second half of the PDF, never beside the question: every scheme line with its marks, and what usually loses the half mark.


4. THE PREDICTION PAPERS. Three for Physics, Chemistry and Maths (A, B, C), two for PE and English.
a. The exact 2026-27 blueprint. Chapter marks as the forecast has them, one mark up or down. About 60% of the marks from HIGH topics, 27% from MEDIUM, 13% from LOW: that is how the real papers of 2026 fell.
b. Code draws, nobody picks: for each place of the blueprint a topic, with the odds of the marks it has carried in that size of question. Seeds 2027, 2028, 2029. Draw again until the chapter marks fit.
c. Real board questions only. No question, shuffle or variant that stands in another of these papers, in a mock, in the bank or in served.csv. First the reserved questions that no mock prints, then free ones. Enter them all.
d. English: the chapters are drawn at random by code, because they can't be told.
e. Title: "Prediction paper Physics A · probabilities, not promises". My name printed on the front: Kashvi. Under it time allowed, maximum marks, and a line each for date and marks. No CBSE logo and nowhere the word "official".
f. The KEY is its own file, every scheme line with its marks.


5. CHECKING. Whoever built a thing never checks it. A second helper takes every PDF: all control numbers again from the vault, 20 questions picked at random word for word against it, marks added up by code, every question of a prediction paper worked against its scheme. Turn every page into a picture and look at it: nothing cut off, no broken maths, every figure there. What fails is mended at its cause and checked again.


6. SECRET. I sit the prediction papers myself. Never write in the chat what is in them.


7. AFTER THE REAL PAPER. On 16 February I bring you the Physics paper. Score the list the same day: marks held by HIGH, by HIGH and MEDIUM, chapters told and come. Say it as it is. Chemistry and Maths change only if the nine tests, run again with 2027 in them, come out better with another rule.


AT THE END: ten lines at the most. The links, the control numbers, what couldn't be built and why.


THE PROGRAM, instructor/tools/forecast.py:

```python
#!/usr/bin/env python3
"""forecast.py - the 2027 forecast and its proof, from instructor/index/<subject>.csv. Rules fixed on 25 Dec 2026 by nine
back-tests (Physics, Chemistry, Maths; 2024, 2025, 2026 told only from the years before):
score = every year counts the same: marks per main paper + 0.35 x (compartment + VI paper), and 0.1 x the new sample paper.
No bonus for "recent", none for "due": both were tested and neither helped.
usage: python3 forecast.py physics chemistry maths [--index instructor/index] [--out instructor/predictions/2027]"""
import sys, os, csv, re, json, collections
import numpy as np
a = sys.argv[1:]; opt = lambda k, d: a[a.index(k) + 1] if k in a else d
IDX, OUT, YEAR = opt('--index', 'instructor/index'), opt('--out', 'instructor/predictions/2027'), int(opt('--year', 2027))
SUB = [s for s in ('physics', 'chemistry', 'maths') if s in a]; TOT = dict(physics=70, chemistry=70, maths=80)
mean = lambda v: float(np.mean(v)) if len(v) else 0.

def printed(s, y, sec):                                  # marks of one question of a section
    if s == 'maths': return dict(A=1, B=2, C=3, D=5, E=4)[sec]
    if y == 2022: return dict(A=2, B=3, C=5)[sec]        # Term 2, half the syllabus
    return (dict(A=1, B=2, C=3, D=5, E=4) if (s, y) == ('physics', 2023) else dict(A=1, B=2, C=3, D=4, E=5)).get(sec, 5)

def load(s):
    P = {}; T = {}; K = {}; csv.field_size_limit(10 ** 9)
    for r in csv.DictReader(open(f'{IDX}/{s}.csv', encoding='utf-8')):
        n, side = re.match(r'(\d+)([AB]?)', r['question_number']).groups(); pid = r['uid'].split('-Q')[0]
        p = P.setdefault(pid, dict(kind=r['paper_kind'], year=int(r['year']), q={})); q = p['q'].setdefault(n, dict(sec=r['section'], parts=[]))
        if r['deleted_syllabus'] == 'y' : continue
        q['parts'].append((side, r['topic_id'], r['pattern_code'], r['chapter'], float(r['marks'] or 0)))
        T[r['topic_id']] = (r['chapter'], r['chapter_name'], r['topic']); K[r['pattern_code']] = (r['topic_id'], r['idea'], r['type'])
    return P, T, K

def held(s, p, S, ix):                                   # marks of a paper in the hands of someone who knows the set S; the better side of a choice counts
    g = 0
    for q in p['q'].values():
        f = lambda x: sum(v[4] for v in q['parts'] if v[0] == x and v[ix] in S); g += min(printed(s, p['year'], q['sec']), f('') + max(f('A'), f('B')))
    return g
def carries(s, p, ix):                                   # marks each topic (1), kind (2) or chapter (3) carries, a choice counted half and half
    e = collections.Counter()
    for q in p['q'].values():
        w = lambda x: sum(v[4] for v in q['parts'] if v[0] == x); raw = w('') + max(w('A'), w('B')); k = min(1, printed(s, p['year'], q['sec']) / raw) if raw else 0
        for v in q['parts']: e[v[ix]] += v[4] * k * (.5 if v[0] else 1)
    return e
def table(s, P, ix):
    G = collections.defaultdict(list)
    for p in P.values(): G[(p['kind'], p['year'])].append(carries(s, p, ix))
    M = {k: {c: sum(e[c] for e in v) / len(v) for c in {c for e in v for c in e}} for k, v in G.items()}
    F = {k: {c: sum(e[c] > 0 for e in v) / len(v) for c in {c for e in v for c in e}} for k, v in G.items()}; return M, F
def tell(s, P, chap, Y, ix):                             # the forecast for year Y, from the years before Y only
    M, F = table(s, P, ix); half = {v[3] for p in P.values() if p['year'] == 2022 for q in p['q'].values() for v in q['parts']}
    ys = sorted({y for k, y in M if k == 'MAIN' and y < Y}); g = lambda k, y, c: M.get((k, y), {}).get(c, 0.)
    seen = {c for (k, y), v in M.items() if y < Y or (y == Y and k == 'SQP') for c in v}; sc = {}; ch = {}; n = {}
    for c in seen:
        e = [y for y in ys if y != 2022 or chap[c] in half]; full = [y for y in ys if y != 2022]
        sc[c] = mean([g('MAIN', y, c) + .35 * (g('COMPT', y, c) + g('VI', y, c)) for y in e]) / 1.7 + .1 * g('SQP', Y, c)
        ch[c] = .07 + .83 * mean([F[('MAIN', y)].get(c, 0) for y in full]); n[c] = (sum(g('MAIN', y, c) > 0 for y in full), len(full))
    z = TOT[s] / sum(sc.values()); return {c: v * z for c, v in sc.items()}, ch, n
order = lambda sc: sorted(sc, key=lambda c: (-sc[c], c))
def test(s, P, sc, Y, ix, N):                            # share of the marks of year Y held by the first N
    te = [p for p in P.values() if p['kind'] == 'MAIN' and p['year'] == Y]; S = set(order(sc)[:N]); return mean([held(s, p, S, ix) / TOT[s] for p in te])

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); proof = {}
    for s in SUB:
        P, T, K = load(s); ct = {t: v[0] for t, v in T.items()}; ck = {k: T[v[0]][0] for k, v in K.items()}; proof[s] = {}
        for Y in (2024, 2025, 2026):
            sc, ch, n = tell(s, P, ct, Y, 1); M, F = table(s, P, 1); true = {c: M[('MAIN', Y)].get(c, 0) for c in sc}; rng = np.random.default_rng(1); names = sorted(sc)
            cum = np.cumsum([sc[c] for c in order(sc)]) / TOT[s]; A = int((cum < .6).sum()) + 1; B = int((cum < .85).sum()) + 1
            proof[s][Y] = dict(high=A, high_held=round(100 * test(s, P, sc, Y, 1, A)), medium=B - A, high_medium_held=round(100 * test(s, P, sc, Y, 1, B)), topics=len(sc),
                random_high=round(100 * mean([test(s, P, {c: rng.random() for c in names}, Y, 1, A) for _ in range(20)])), best_high=round(100 * test(s, P, true, Y, 1, A)),
                chapter_miss=round(mean([abs(mean([table(s, P, 3)[0][('MAIN', y)].get(c, 0) for y in range(2023, Y)]) - table(s, P, 3)[0][('MAIN', Y)].get(c, 0)) for c in sorted(set(ct.values()))]), 2))
        sc, ch, n = tell(s, P, ct, YEAR, 1); ks, kh, kn = tell(s, P, ck, YEAR, 2); o = order(sc); cum = np.cumsum([sc[c] for c in o]) / TOT[s]
        with open(f'{OUT}/{s}-topics.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow('rank level chapter chapter_name topic_id topic marks_expected chance_on_one_paper years_asked of_years'.split())
            for i, c in enumerate(o): w.writerow([i + 1, 'HIGH' if (cum[i - 1] if i else 0) < .6 else 'MEDIUM' if cum[i - 1] < .85 else 'LOW', *T[c][:2], c, T[c][2], f'{sc[c]:.2f}', f'{100 * ch[c]:.0f}%', *n[c]])
        with open(f'{OUT}/{s}-kinds.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow('topic_rank topic_id rank_in_topic pattern_code kind type marks_expected chance_on_one_paper years_asked of_years'.split())
            for i, c in enumerate(o):
                for j, k in enumerate(sorted((k for k in ks if K[k][0] == c), key=lambda k: (-ks[k], k))): w.writerow([i + 1, c, j + 1, k, K[k][1], K[k][2], f'{ks[k]:.2f}', f'{100 * kh[k]:.0f}%', *kn[k]])
        print(s, json.dumps(proof[s])); print('   2027, first five:', ' | '.join(f'{T[c][2][:48]} {sc[c]:.1f}' for c in o[:5]))
    json.dump(proof, open(f'{OUT}/proof.json', 'w'), indent=1)
```
