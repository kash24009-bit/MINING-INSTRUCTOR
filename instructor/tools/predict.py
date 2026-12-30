#!/usr/bin/env python3
"""predict.py - code draws the prediction papers 2027, nobody picks (MI-00 D17, her order 37a part 4).
Physics, Chemistry and Maths, papers A, B, C with the seeds 2027, 2028, 2029. Selection only: the page builder lays them out.

  python3 instructor/tools/predict.py draw [PHY CHE MAT] [--redo]   -> work/predict/<SUB>-<A|B|C>.json, control-<SUB>.json
                                                                      and instructor/ledgers/held-2027.csv
  python3 instructor/tools/predict.py check [PHY CHE MAT]           -> everything again, from the JSON files alone
  python3 instructor/tools/predict.py mend [PHY CHE MAT]            -> only the places named in instructor/predictions/2027/left-out.csv
                                                                      are drawn again, with the same odds; all others stay as they are
Both print counts and PASS / FAIL only: she sits these papers and reads the chat. `draw` leaves a drawn paper alone unless
--redo is given: a paper that is laid out must not change under the pages.

Blueprint  the 2026-27 sample paper, place by place: section, number, marks, type (MCQ, AR, 2, 3, 5, CASE), internal choice, and
           the shape of the case questions. One thing the board does that its sample paper doesn't: every Physics case it has
           set since 2023 has a choice inside. Such a case stays whole, as the board printed it ("inside": true).
Question   always the WHOLE printed question (paper_id + q_no, every side and part), so a choice is the board's own pair and a
           case is the board's own case. Nothing is cut or joined.
Marks      per topic, chapter and level: the part's marks, each side of a choice counted half, an "any k of n" question scaled
           down to its printed marks (as forecast.py's carries() does).
Draw       for each place a topic, with the odds of the marks it has carried in that size and type of question in the main papers
           2023 to 2026 (rows and years as in forecast.py, every year the same); then a question of that topic from the pool,
           with the odds of the share of its marks that lies on the topic. Then one place after another is drawn again, with the
           same odds, and kept when the paper comes nearer to the forecast, until every unit carries the board's own marks (the main
           papers of 2024 to 2026 keep them almost without exception), every chapter is within one mark of the forecast, the
           marks from HIGH, MEDIUM and LOW topics are 60, 27, 13 % within 3 points, and no topic carries more than it ever has
           in one main paper.
Pool       regular papers 2023 to 2026, main and compartment. First the reserved questions that no mock prints, then free ones a
           Pack hasn't quoted, then quoted ones. Never: a question, shuffle or variant (family) that a mock prints, that stands
           in served.csv, in the bank (instructor/predictions/2027/bank-<subject>.csv, column uids) or in another of these
           papers; one of which more than half the marks read nearly like one of them; a visually impaired row; a deleted topic; a sample paper; a quarantined paper; a
           question whose scheme isn't complete or doesn't add to its marks on some side. A question with a figure, a case
           passage or "..." in its stem needs a picture from the board's PDF ("crop": true): it is left out when its PDF isn't
           here or the cut failed (work/crops/). Every other question is typeset, so a missing picture never bars it.
           Where a kind of place has few questions (long answers, cases, choices), one that repeats up to half of its marks
           may stand in when its topic has no fresh one left ("repeats" in the plan says how much).
Nearly the same words: numbers blanked out, letter groups of 3 to 5 compared (tf-idf, cosine), 0.72 or more, side by side and
           part by part, inside a chapter.
Inside one paper no two questions share a family or a pattern code or read nearly the same."""
import collections, csv, glob, json, math, os, random, re, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)
from fcfix import fc                                     # her program, with one input date put right  # noqa: E402
import blueprint                                         # noqa: E402
from milib import Vault, kind, label, read_csv, write_csv, LEDGERS, NAMES  # noqa: E402

fc.IDX = os.path.join(ROOT, 'instructor', 'index'); PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027')
OUT = os.path.join(ROOT, 'work', 'predict'); HELD = os.path.join(LEDGERS, 'held-2027.csv'); CROPS = os.path.join(ROOT, 'work', 'crops')
SEEDS = dict(A=2027, B=2028, C=2029); LEVELS = ('HIGH', 'MEDIUM', 'LOW'); SHARE = (60., 27., 13.); YEARS = (2023, 2024, 2025, 2026)
NEAR, AIM, LIMIT, SLACK, UNIT, WHY = .72, 3., 5., 1., .01, 'prediction 2027'     # UNIT: a unit's marks may not be off at all
num = lambda x: float(x) if re.fullmatch(r'\d+(\.\d+)?', x or '') else None
half = lambda x: ('%.2f' % x).rstrip('0').rstrip('.')


def aims(v, told):
    """{chapter: marks aimed at}, {unit: ([chapters], official marks)}: the forecast's chapter marks, each unit brought to the marks the
    syllabus gives it (Physics Chapters 1 to 3 together 16, and so on)"""
    unit = {}
    for t in v.syl.values():
        if t['status'] == 'IN' and num(t['group_marks']) and t['chapter'] in told:
            cs, _ = unit.setdefault(t['mark_group'], (set(), float(t['group_marks']))); cs.add(t['chapter'])
    unit = {k: (sorted(cs), m) for k, (cs, m) in unit.items()}; assert sorted(c for cs, _ in unit.values() for c in cs) == sorted(told)
    return {c: told[c] * m / sum(told[x] for x in cs) for cs, m in unit.values() for c in cs}, unit


# ------------------------------------------------------------------------------------------------ what a question is
def gather(rows):
    """{(paper_id, q_no): rows} without the rows for visually impaired candidates"""
    q = collections.defaultdict(list)
    for r in rows:
        if r.get('vi_alt') != 'y' and not r['side'].startswith('VI') and not r['instance_id'].endswith('-VI'):
            q[(r['paper_id'], int(r['q_no']))].append(r)
    return {k: sorted(v, key=lambda r: (r['side'], r['part'], r['instance_id'])) for k, v in q.items()}


def typ(rows, marks):
    if any(r['case_id'] for r in rows):
        return 'CASE'
    return ('AR' if rows[0]['q_type'] == 'AR' else 'MCQ') if marks == 1 else half(marks)


def sides(rows):
    d = collections.OrderedDict()
    for r in rows:
        d.setdefault(r['side'], []).append(r['instance_id'])
    return d


def shape(v, rows, m):
    """how a case question is cut: (marks outside the choice, marks of each side); (4, ()) has no choice"""
    s = collections.defaultdict(float)
    for r in rows:
        s[r['side']] += v.marks(r)
    return s.get('', 0.), tuple(s[x] for x in 'AB' if x in s)


def places(v):
    """the 2026-27 sample paper: [{no, section, marks, type, choice, inside, shape}]"""
    pid = blueprint.SQP[v.sub]; secs, _ = blueprint.parse(v.bp[pid]); Q = gather([r for r in v.I if r['paper_id'] == pid]); out = []
    for name, a, b, m in secs:
        for q in range(a, b + 1):
            rs = Q[(pid, q)]; t = typ(rs, m); c = {'A', 'B'} <= {r['side'] for r in rs}
            out.append(dict(no=q, section=name, marks=m, type=t, choice=c and t != 'CASE', inside=c and t == 'CASE', shape=shape(v, rs, m) if t == 'CASE' else None))
    return out


def weigh(v, rows, m):
    """[(row, marks it carries)]: a side counts half, more parts than the question's marks (any k of n) are scaled down"""
    s = collections.defaultdict(float)
    for r in rows:
        s[r['side']] += v.marks(r)
    raw = s.get('', 0.) + max(s.get('A', 0.), s.get('B', 0.)); k = min(1., m / raw) if raw else 0.
    return [(r, v.marks(r) * k * (.5 if r['side'] else 1.)) for r in rows]


def scheme_ok(v, rows, m):
    """every side has a complete scheme (own lines, or its origin's) whose marks add to the question's"""
    ss = [s for s in {r['side'] for r in rows} if s] or ['']
    for s in ss:
        part = [r for r in rows if r['side'] in ('', s)]; t = 0.
        for r in part:
            st, _ = v.scheme(r)
            if not st or any(num(x['marks']) is None or not x['step_text'].strip() for x in st):
                return False
            t += sum(num(x['marks']) for x in st)
        if abs(t - m) > 1e-6 and not (t > m and v.any_k(part)):
            return False
    return True


# ------------------------------------------------------------------------------------------------ nearly the same words
def blank(t):
    return ' '.join(re.sub(r'\d+(?:\.\d+)?(?:e[+-]?\d+)?', '#', (t or '').lower()).split())


def texts(rows):
    """what is compared: every side read through, and every part long enough to stand for an idea"""
    one = lambda r: (r['stem'] + ' ' + (r['options'] or '')).strip(); out = set()
    for s in ([x for x in sides(rows) if x] or ['']):
        out.add(blank(' '.join(one(r) for r in rows if r['side'] in ('', s))))
    if len(rows) > 1:
        out |= {x for x in (blank(one(r)) for r in rows) if len(x) >= 40}
    return sorted(out - {''})


def grams(t):
    return collections.Counter(t[i:i + n] for n in (3, 4, 5) for i in range(len(t) - n + 1))


class Near:
    """tf-idf of the letter groups of every text of a subject; who reads nearly like whom"""
    def __init__(self, corpus):
        from scipy import sparse
        T = sorted(corpus); self.row = {t: i for i, t in enumerate(T)}; col, I, J, V = {}, [], [], []
        for i, t in enumerate(T):
            for g, n in grams(t).items():
                I.append(i); J.append(col.setdefault(g, len(col))); V.append(n)
        X = sparse.csr_matrix((np.array(V, np.float32), (I, J)), (len(T), len(col))); df = np.bincount(X.indices, minlength=len(col))
        X = X @ sparse.diags(np.log((1 + len(T)) / (1 + df)) + 1); n = np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); self.X = (sparse.diags(1 / n) @ X).tocsr()

    def pairs(self, owners):
        """[(chapters, texts)] -> for each the set of the others that read nearly the same somewhere"""
        out = [set() for _ in owners]; by = collections.defaultdict(list)
        for i, (ch, _) in enumerate(owners):
            for c in ch:
                by[c].append(i)
        for os_ in by.values():
            rows = sorted({self.row[t] for o in os_ for t in owners[o][1]}); at = {r: i for i, r in enumerate(rows)}; S = (self.X[rows] @ self.X[rows].T).tocoo(); who = collections.defaultdict(set)
            for o in os_:
                for t in owners[o][1]:
                    who[at[self.row[t]]].add(o)
            for i, j in zip(S.row[S.data >= NEAR], S.col[S.data >= NEAR]):
                for a in who[i]:
                    out[a] |= who[j] - {a}
        return out

    def against(self, texts_):
        """-> f(text): does it read nearly like one of these"""
        M = self.X[sorted(self.row[t] for t in texts_)].T.tocsc() if texts_ else None; memo = {}

        def f(t):
            if t not in memo:
                memo[t] = M is not None and t in self.row and (self.X[self.row[t]] @ M).max() >= NEAR
            return memo[t]
        return f


def repeats(rows, weights, m, hit):
    """share of a question's marks that read nearly like a text of hit: the part itself, or the whole side it stands in"""
    one = lambda r: (r['stem'] + ' ' + (r['options'] or '')).strip(); ss = [s for s in sides(rows) if s] or ['']; whole = {}
    for s in ss:
        whole[s] = hit(blank(' '.join(one(r) for r in rows if r['side'] in ('', s))))
    return sum(w for r, w in weights if (whole[r['side']] if r['side'] in whole else all(whole.values())) or len(rows) > 1 and len(blank(one(r))) >= 40 and hit(blank(one(r)))) / m


# ------------------------------------------------------------------------------------------------ one subject
def mock_papers(sub):
    """the papers the ten mocks print: set 1 of every reserved series (build_mock.py), and whatever mocks.csv names"""
    m = collections.defaultdict(dict)
    for r in read_csv(os.path.join(LEDGERS, 'reserve.csv')):
        if r['subject'] == sub:
            m[r['mock_no']][r['paper_code']] = r['uid'].rsplit('-Q', 1)[0]
    return {p[min(p)] for p in m.values()} | {r['paper'] for r in read_csv(os.path.join(LEDGERS, 'mocks.csv')) if r['subject'] == sub}


def quarantined(sub):
    f = read_csv(os.path.join(ROOT, 'work', 'vaults', sub, 'l1', 'FILES.csv')); bad = {r['paper_id'] for r in f if r['status'] == 'QUARANTINE'}
    for p in glob.glob(os.path.join(ROOT, 'work', 'vaults', sub, 'notes', 'QUARANTINE*')):
        bad |= set(re.findall(r'20\d\dC?-\w+', open(p, encoding='utf-8').read()))
    return bad


LEFT = os.path.join(PRED, 'left-out.csv')        # places a second helper found unfit: subject, paper, no, uid, why
# the board's own words in a scheme when its question was faulty: such a question isn't drawn for a place that is drawn again
SLIP = re.compile(r"\b(?:error|wrong|incorrect|mistake|misprint|fault)\w*\b[^.]{0,50}\bquestion|\bquestion\b[^.]{0,40}\b(?:error|wrong|incorrect|misprint|fault)|full marks?\b|marks? (?:to|for) (?:every|all) |\bif attempted|\bany attempt|"
                  r"\bno (?:correct |right )?option|\bnone of the (?:given )?(?:options|alternatives)|\bdoes(?:n't| not) match (?:any|the) (?:given )?option|\beither \(?[A-D]\)? or \(?[A-D]\)?|\bboth \(?[A-D]\)? and \(?[A-D]\)? (?:are )?accepted", re.I)
OWN = ('prediction paper', 'bank 2027')        # lines of served.csv this job entered itself: a second run must give the same draw


def uids_of(path, sub, col='uid'):
    return [u for r in read_csv(path) if not (r.get('paper') or '').startswith(OWN) and r.get('subject', sub) in (sub, NAMES[sub], NAMES[sub].lower()) for u in re.split(r'[\s;]+', r.get(col) or '') if u]


class Subject:
    def __init__(self, sub):
        self.sub, self.s = sub, NAMES[sub].lower(); v = self.v = Vault(sub); self.places = places(v); self.total = sum(p['marks'] for p in self.places)
        T = read_csv(os.path.join(PRED, f'{self.s}-topics.csv')); self.level = {r['topic_id']: r['level'] for r in T}; self.chapter = {r['topic_id']: r['chapter'] for r in T}; self.tell = {r['topic_id']: float(r['marks_expected']) + .01 for r in T}
        self.want = collections.Counter()
        for r in T:
            self.want[r['chapter']] += float(r['marks_expected'])
        self.chs = sorted(self.want); aim, self.unit = aims(v, self.want); self.f = np.array([aim[c] for c in self.chs]); self.why = collections.Counter()
        self.um = np.array([[c in cs for c in self.chs] for cs, _ in self.unit.values()], float); self.uo = np.array([m for _, m in self.unit.values()])
        fam = lambda us: {v.family(v.by[u]) for u in us if u in v.by}
        self.bank_file = os.path.join(PRED, f'bank-{self.s}.csv'); mp = mock_papers(sub); self.mock = {v.family(r) for r in v.I if r['paper_id'] in mp}
        self.served = fam(uids_of(os.path.join(LEDGERS, 'served.csv'), sub)); self.bank = fam(uids_of(self.bank_file, sub, 'uids'))
        self.quoted = fam(uids_of(os.path.join(LEDGERS, 'pack_used.csv'), sub)); self.res = fam(uids_of(os.path.join(LEDGERS, 'reserve.csv'), sub))
        self.Q = gather(v.I); self.odds(); self.pool()

    def odds(self):
        """{type: {topic: marks per main paper}} and the most a topic has carried in one main paper"""
        P, _, _ = fc.load(self.s); Y = collections.defaultdict(lambda: collections.defaultdict(list)); self.cap = collections.Counter()
        for pid, p in P.items():
            if p['kind'] != 'MAIN' or p['year'] not in YEARS:
                continue
            e = collections.defaultdict(collections.Counter); tot = collections.Counter()
            for n, q in p['q'].items():
                c = fc.carries(self.s, dict(year=p['year'], q={n: q}), 1); t = typ(self.Q[(pid, int(n))], fc.printed(self.s, p['year'], q['sec'])); e[t].update(c); tot.update(c)
            for t, c in e.items():
                Y[t][p['year']].append(c)
            for c, m in tot.items():
                self.cap[c] = max(self.cap[c], m)
        self.odd = {}
        for t, ys in Y.items():
            o = collections.Counter()
            for y, cs in ys.items():
                for c in cs:
                    for k, m in c.items():
                        o[k] += m / len(cs) / len(ys)
            self.odd[t] = o

    def pool(self):
        """every usable question once (all its printings together), with its tier: 0 reserved and in no mock, 1 free, 2 free but quoted by a Pack"""
        v = self.v; idx = {}; log = {}; bad = quarantined(self.sub); G = collections.defaultdict(list)
        if os.path.exists(os.path.join(CROPS, 'index.json')):
            idx = json.load(open(os.path.join(CROPS, 'index.json'))).get(self.sub, {})
        for r in read_csv(os.path.join(CROPS, 'log.csv')):
            log[r['figure_id']] = r['ok']
        for (pid, q), rs in sorted(self.Q.items()):
            r0 = rs[0]; k = kind(r0); m = num(r0['q_marks_printed'])
            if k not in ('MAIN', 'COMPT') or int(r0['year']) not in YEARS:
                continue
            need = any(r['has_figure'] == 'y' or r['case_id'] or '...' in r['stem'] or '…' in r['stem'] for r in rs)
            no = ('a deleted topic' if any(v.deleted(r) for r in rs) else 'a quarantined paper' if pid in bad else 'marks not printed' if m is None else
                  'no complete scheme' if not scheme_ok(v, rs, m) else 'needs a picture, its PDF is not here' if need and idx and pid not in idx else
                  'needs a picture, the cut failed' if need and log.get(f'QN-{pid}-Q{q:02d}') == 'n' else
                  'no options' if m == 1 and typ(rs, m) == 'MCQ' and not rs[0]['options'] and rs[0]['has_figure'] != 'y' else '')
            if no:
                self.why[no] += 1; continue
            own = all(v.steps.get(r['instance_id']) for r in rs)
            G[frozenset(v.family(r) for r in rs)].append(((need, not own, k == 'COMPT', -int(r0['year']), pid), pid, q, rs, m, need, log.get(f'QN-{pid}-Q{q:02d}', '?') if need else ''))
        self.U = []; ban = {'mock': self.mock, 'served': self.served, 'bank': self.bank}; stand = collections.defaultdict(set)
        for rs in self.Q.values():                    # the wording of what stands in a mock, a sheet or the bank, by chapter
            if kind(rs[0]) in ('MAIN', 'COMPT') and any(v.family(r) in s for s in ban.values() for r in rs):
                for c in {r['chapter'] for r in rs}:
                    stand[c] |= set(texts(rs))
        near = Near({t for q in self.Q.values() for t in texts(q)}); hit = {c: near.against(ts) for c, ts in stand.items()}
        for f, g in sorted(G.items(), key=lambda x: min(x[0])):
            bar = next((n for n, s in ban.items() if f & s), '')
            _, pid, q, rs, m, need, crop = min(g, key=lambda x: x[0]); w = weigh(v, rs, m); top = collections.Counter()
            for r, x in w:
                top[r['topic_id']] += x
            if bar:
                self.why['stands in ' + {'mock': 'a mock', 'served': 'served.csv', 'bank': 'the bank'}[bar]] += 1; continue
            chs = {r['chapter'] for r in rs}; rep = repeats(rs, w, m, lambda x: any(hit[c](x) for c in chs if c in hit))
            if rep > .5:
                self.why['more than half reads nearly like one of those'] += 1; continue
            ch = np.zeros(len(self.chs)); lv = np.zeros(3)
            for t, x in top.items():
                ch[self.chs.index(self.chapter[t])] += x; lv[LEVELS.index(self.level[t])] += x
            c = {'A', 'B'} <= {r['side'] for r in rs}; t = typ(rs, m)
            self.U.append(dict(f=f, pid=pid, q=q, rows=rs, marks=m, type=t, choice=c and t != 'CASE', inside=c and t == 'CASE', shape=shape(v, rs, m) if t == 'CASE' else None, top=top, ch=ch, lv=lv,
                               tier=0 if f & self.res else 2 if f & self.quoted else 1, codes=frozenset(v.code_of(r) for r in rs) - {''}, need=need, crop=crop, rep=rep, say=(chs, sorted({t for x in g for t in texts(x[3])}))))
        keep = self.U; like = near.pairs([u['say'] for u in keep]); famof = collections.defaultdict(set); codeof = collections.defaultdict(set)
        for i, u in enumerate(keep):
            for x in u['f']:
                famof[x].add(i)
            for x in u['codes']:
                codeof[x].add(i)
        self.same = [set().union(*(famof[x] for x in u['f'])) | l for u, l in zip(keep, like)]                                   # never in two papers
        self.clash = [s | set().union(*(codeof[x] for x in u['codes']), set()) for s, u in zip(self.same, keep)]                 # never in one paper
        self.fit = []
        for p in self.places:                          # who can stand on a place, by topic
            if p['type'] == 'CASE':
                ok = [i for i, u in enumerate(keep) if u['type'] == 'CASE' and u['shape'] == p['shape']]
                if not ok:                             # Physics: the same parts, one of them with a choice
                    ok = [i for i, u in enumerate(keep) if u['type'] == 'CASE' and sorted(v.marks(r) for r in u['rows'] if r['side'] != 'B') == [1.] * int(p['marks'])]
            else:
                ok = [i for i, u in enumerate(keep) if u['type'] == p['type'] and u['choice'] == p['choice']]
            few = sum(not keep[i]['rep'] for i in ok) < 3 * len(SEEDS) * sum((q['type'], q['choice'], q['inside']) == (p['type'], p['choice'], p['inside']) for q in self.places)
            by = collections.defaultdict(list)
            for i in (i for i in ok if few or not keep[i]['rep']):
                for t, x in keep[i]['top'].items():
                    by[t].append((i, x / keep[i]['marks']))
            self.fit.append(by)

    # -------------------------------------------------------------------------------------------- the draw
    def pick(self, rng, n, paper, used):
        """a question for place n: a topic by its odds among those that still have a question, then one of its questions: a fresh one
        before one that partly repeats, reserved before free, free before quoted"""
        o = self.odd[self.places[n]['type']]; off = set(used); av = {}
        for i, u in enumerate(paper):
            if u is not None and i != n:
                off |= self.clash[u]
        if paper[n] is not None:
            off.add(paper[n])
        for t, c in self.fit[n].items():
            c = [(i, x) for i, x in c if i not in off]
            if c:
                av[t] = c
        ts = sorted(t for t in av if o[t] > 0); ws = [o[t] for t in ts]
        if not ts:                                     # nothing left of what the main papers ask in this size: the forecast's odds
            ts = sorted(av); ws = [self.tell[t] for t in ts]; self.beside += 1
        if not ts:
            return None
        c = av[rng.choices(ts, ws)[0]]; key = lambda i: (self.U[i]['rep'] > 0, self.U[i]['tier']); k = min(key(i) for i, _ in c); c = [(i, x) for i, x in c if key(i) == k]
        return rng.choices([i for i, _ in c], [x for _, x in c])[0]

    def miss(self, paper):
        """how far the paper is from the forecast, in marks; 0 = it fits"""
        ch = sum(self.U[i]['ch'] for i in paper); lv = 100 * sum(self.U[i]['lv'] for i in paper) / self.total; top = collections.Counter()
        for i in paper:
            top.update(self.U[i]['top'])
        return (float(np.maximum(np.abs(ch - self.f) - SLACK, 0).sum()) + float(np.maximum(np.abs(self.um @ ch - self.uo) - UNIT, 0).sum()) + sum(max(0., abs(a - b) - AIM) for a, b in zip(lv, SHARE)) * self.total / 100
                + sum(max(0., x - max(self.cap[t], 1.)) for t, x in top.items()))

    def draw(self, letter, used, rounds=60, most=2500):
        """a whole paper at random, then place after place drawn again; when it won't fit, a whole new paper"""
        rng = random.Random(SEEDS[letter]); order = sorted(range(len(self.places)), key=lambda n: (sum(map(len, self.fit[n].values())), n)); first = None; tried = 0; best = (math.inf, None)
        for whole in range(1, rounds + 1):
            self.beside = 0; paper = [None] * len(self.places)
            for n in order:                            # the places with the fewest questions first
                paper[n] = self.pick(rng, n, paper, used)
                if paper[n] is None:
                    break
            if None in paper:
                continue
            d = self.miss(paper); first = d if first is None else first
            for step in range(most):
                if d <= 1e-9:
                    break
                tried += 1; n = rng.randrange(len(paper)); u = self.pick(rng, n, paper, used)
                if u is None:
                    continue
                new = paper[:n] + [u] + paper[n + 1:]; e = self.miss(new)
                if e <= d or rng.random() < math.exp((d - e) / max(.02, .5 * (1 - 1.3 * step / most))):
                    paper, d = new, e
            best = min(best, (d, paper), key=lambda x: x[0])
            if d <= 1e-9:
                break
        if best[1] is None:
            raise SystemExit(f'{self.sub} {letter}: a place has no question left')
        return best[1], dict(seed=SEEDS[letter], first_draw_off=round(float(first), 2), off=round(float(best[0]), 2), whole_papers_drawn=whole, places_drawn_again=tried)

    def plan(self, letter, paper):
        out = []
        for p, i in zip(self.places, paper):
            u = self.U[i]; r = dict(u['rows'][0], side='', part=''); top = {t: round(x, 3) for t, x in u['top'].most_common()}; ch = collections.Counter(); lv = collections.Counter()
            for t, x in u['top'].items():
                ch[self.chapter[t]] += x; lv[self.level[t]] += x
            out.append(dict(no=p['no'], section=p['section'], marks=p['marks'], type=p['type'], choice=p['choice'], inside=u['inside'], paper_id=u['pid'], q_no=u['q'],
                            sides=sides(u['rows']), label=label(r), **{'from': 'reserve' if u['tier'] == 0 else 'free'}, quoted=u['tier'] == 2, repeats=round(u['rep'], 2), topics=top, chapter=ch.most_common(1)[0][0],
                            chapters={c: round(x, 3) for c, x in ch.most_common()}, level=lv.most_common(1)[0][0], levels={k: round(x, 3) for k, x in lv.most_common()},
                            codes=sorted(u['codes']), crop=u['need'], crop_ok=u['crop'], scheme='own' if all(self.v.steps.get(x['instance_id']) for x in u['rows']) else 'origin'))
        return dict(subject=self.sub, paper=letter, seed=SEEDS[letter], total=self.total, places=out)


def in_mocks(sub):
    """free questions that mocks.py put into a mock for one on a deleted topic"""
    return [r['uid'] for r in read_csv(HELD) if r['subject'] == sub and r['why'] == 'mock']


def mend(subs):
    """places a second helper found unfit (the board's own faulty question, the same thing asked twice in one paper) drawn again by the
    same odds and rules, while every other place stays as it is; from the reserve only (--free-too: free questions as well). Prints counts only"""
    todo = [r for r in read_csv(LEFT) if r['subject'] in subs]
    for sub in subs:
        mine = [r for r in todo if r['subject'] == sub]; files = {x: os.path.join(OUT, f'{sub}-{x}.json') for x in SEEDS}
        P = {x: json.load(open(f, encoding='utf-8')) for x, f in files.items()}; now = {(x, q['no']): {u for us in q['sides'].values() for u in us} for x, p in P.items() for q in p['places']}
        again = sorted({(r['paper'], int(r['no'])) for r in mine if r['uid'] in now[(r['paper'], int(r['no']))]})
        if not again:
            print(sub, 'nothing to draw again'); continue
        t0 = time.time(); S = Subject(sub); v = S.v; at = {}
        for i, u in enumerate(S.U):
            for x in u['f']:
                at.setdefault(x, set()).add(i)
        def find(q):
            f = frozenset(v.family(v.by[u]) for us in q['sides'].values() for u in us); c = [i for i in set().union(*(at.get(x, set()) for x in f)) if S.U[i]['f'] == f]
            return c[0] if c else None
        idx = {x: [find(q) for q in p['places']] for x, p in P.items()}; lost = [(x, q['no']) for x, p in P.items() for q, i in zip(p['places'], idx[x]) if i is None]
        if lost:
            raise SystemExit(f'{sub}: {len(lost)} places of the papers are not in the pool any more: {lost}')
        out = {v.family(v.by[r['uid']]) for r in mine} | {v.family(v.by[u]) for u in in_mocks(sub)}
        never = {i for i, u in enumerate(S.U) if u['f'] & out or any(SLIP.search(s['step_text'] + ' ' + (s['alt_accepted'] or '')) for r in u['rows'] for s in v.scheme(r)[0])}
        never |= set().union(*(S.same[i] for i in range(len(S.U)) if S.U[i]['f'] & out), set()); S.beside = 0; barred = len(never)
        if '--free-too' not in sys.argv:               # the Packs are with her teachers: a place drawn again takes only what every Pack calls "Reserved for mocks: don't use"
            never |= {i for i, u in enumerate(S.U) if u['tier'] > 0}
        for x in SEEDS:
            ns = [k for k, q in enumerate(P[x]['places']) if (x, q['no']) in again]
            if not ns:
                continue
            used = never | set().union(*(S.same[i] for y in SEEDS for i in idx[y])); rng = random.Random(f'{SEEDS[x]} mend {len(mine)}'); old = S.miss(idx[x])

            def again_(ns, most):
                """these places drawn until the paper fits the forecast again; -> (marks off, paper)"""
                paper = list(idx[x])
                for n in ns:
                    paper[n] = None
                for n in ns:
                    paper[n] = S.pick(rng, n, paper, used)
                    if paper[n] is None:
                        return math.inf, None
                d = S.miss(paper); best = (d, paper)
                for step in range(most):
                    if best[0] <= 1e-9:
                        break
                    n = rng.choice(ns); u = S.pick(rng, n, paper, used)
                    if u is None:
                        continue
                    new = paper[:n] + [u] + paper[n + 1:]; e = S.miss(new)
                    if e <= d or rng.random() < math.exp((d - e) / .3):
                        paper, d = new, e
                    best = min(best, (d, paper), key=lambda z: z[0])
                return best
            best = again_(ns, 4000); others = [k for k in range(len(P[x]['places'])) if k not in ns]
            for more in (1, 2, 3):                     # a case or a long answer weighs so much that a few other places may have to move with it: as few as possible
                sets = [[k] for k in rng.sample(others, len(others))] if more == 1 else [rng.sample(others, more) for _ in range(120)]
                for s in sets if best[0] > 1e-9 else []:
                    b = again_(ns + s, 700)
                    if b[0] < best[0] - 1e-9:
                        best, moved = b, s
                    if best[0] <= 1e-9:
                        ns = ns + moved; break
            if best[0] > 1e-9:
                raise SystemExit(f'{sub} {x}: {best[0]:.2f} marks from the forecast even with three more places drawn again; nothing changed')
            fresh = S.plan(x, best[1])
            for n in ns:
                P[x]['places'][n] = fresh['places'][n]
            idx[x] = best[1]; P[x]['mended'] = sorted(P[x].get('mended', []) + [P[x]['places'][n]['no'] for n in ns])
            print(f'{sub} {x}: {len(ns)} places drawn again; {best[0]:.2f} marks from the forecast (before: {old:.2f}); {sum(P[x]["places"][n]["from"] == "reserve" for n in ns)} from the reserve')
        for x, f in files.items():
            json.dump(P[x], open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        H = [r for r in read_csv(HELD) if r['subject'] != sub or r['why'] != WHY] + held(sub, list(P.values()), v); write_csv(HELD, ['subject', 'uid', 'why'], sorted(H, key=lambda r: (r['subject'], r['uid'])))
        print(f'{sub}: {barred} of {len(S.U)} questions of the pool barred (the board\'s own faulty ones, those that went, those of the mocks); reserved questions only: {"--free-too" not in sys.argv}, {time.time() - t0:.0f} s')


def held(sub, plans, v):
    """every copy of the free questions drawn, so that no Pack or Bank quotes them"""
    fam = {v.family(v.by[u]) for p in plans for q in p['places'] if q['from'] == 'free' for us in q['sides'].values() for u in us}
    return [dict(subject=sub, uid=r['instance_id'], why=WHY) for f in sorted(fam) for r in sorted(v.copies[f], key=lambda r: r['instance_id'])]


def draw(subs, redo):
    os.makedirs(OUT, exist_ok=True)
    for sub in subs:
        t0 = time.time(); files = [os.path.join(OUT, f'{sub}-{x}.json') for x in SEEDS]
        if any(map(os.path.exists, files)) and not redo:
            print(sub, 'is drawn already; --redo draws it again'); continue
        S = Subject(sub); used = set(); plans = []; ctl = dict(subject=sub, bank=len(S.bank) if os.path.exists(S.bank_file) else 'not there yet', pool=collections.Counter(), left_out=dict(S.why), papers={})
        for u in S.U:
            ctl['pool'][f"{u['type']}{' choice' if u['choice'] else ''}: {('reserve', 'free', 'free, quoted')[u['tier']]}"] += 1
        for x in SEEDS:
            paper, how = S.draw(x, used); plan = S.plan(x, paper); plans.append(plan)
            for i in paper:
                used |= S.same[i]
            ch = sum(S.U[i]['ch'] for i in paper); lv = sum(S.U[i]['lv'] for i in paper); c = collections.Counter(q['from'] + (', quoted' if q['quoted'] else '') for q in plan['places'])
            ctl['papers'][x] = dict(how, questions=len(paper), marks=float(sum(q['marks'] for q in plan['places'])), chapters={k: [round(float(a), 2), round(float(b), 2)] for k, a, b in zip(S.chs, ch, S.f)},
                                    levels={k: round(100 * float(a) / S.total, 1) for k, a in zip(LEVELS, lv)}, source=dict(c), years=dict(sorted(collections.Counter(S.v.by[us[0]]['year'] for q in plan['places'] for us in list(q['sides'].values())[:1]).items())),
                                    crops=sum(q['crop'] for q in plan['places']), crops_not_made_yet=sum(q['crop_ok'] == '?' for q in plan['places']), partly_repeated=sum(q['repeats'] > 0 for q in plan['places']))
            y = ctl['papers'][x]
            print(f"{sub} {x}: {y['questions']} questions, {half(y['marks'])} marks; furthest chapter {np.abs(ch - S.f).max():.2f} marks from the forecast; " + ' / '.join(f'{y["levels"][k]:g}' for k in LEVELS) +
                  f" % HIGH / MEDIUM / LOW; {', '.join(f'{n} {k}' for k, n in sorted(c.items()))}; {y['partly_repeated']} partly repeated; drawn {how['whole_papers_drawn']} times, {how['places_drawn_again']} places again; {'PASS' if how['off'] == 0 else 'FAIL, ' + str(how['off']) + ' marks off'}")
        for x, p, f in zip(SEEDS, plans, files):
            json.dump(p, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        H = [r for r in read_csv(HELD) if r['subject'] != sub or r['why'] != WHY] + held(sub, plans, S.v); write_csv(HELD, ['subject', 'uid', 'why'], sorted(H, key=lambda r: (r['subject'], r['uid'])))
        ctl['checks'] = check_one(sub, S.v, say=False); ctl['seconds'] = round(time.time() - t0, 1); json.dump(ctl, open(os.path.join(OUT, f'control-{sub}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        bad = [k for k, r in ctl['checks'].items() if not r.startswith('PASS')]
        print(f"{sub}: bank {'read, ' + str(len(S.bank)) + ' families' if os.path.exists(S.bank_file) else 'not there yet'}; {len(ctl['checks']) - len(bad)} of {len(ctl['checks'])} checks PASS{'; FAIL: ' + ', '.join(bad) if bad else ''}; {ctl['seconds']} s")


# ------------------------------------------------------------------------------------------------ the second look, from the files alone
class Words:
    """the same measure as Near, written again with plain dictionaries"""
    def __init__(self, corpus):
        self.n = len(corpus); self.df = collections.Counter(g for t in corpus for g in set(grams(t))); self.c = {}

    def vec(self, t):
        if t not in self.c:
            d = {g: n * (math.log((1 + self.n) / (1 + self.df[g])) + 1) for g, n in grams(t).items()}; z = math.sqrt(sum(x * x for x in d.values())); self.c[t] = {g: x / z for g, x in d.items()}
        return self.c[t]

    def near(self, a, b):
        for x in a:
            for y in b:
                p, q = sorted((self.vec(x), self.vec(y)), key=len)
                if sum(w * q[g] for g, w in p.items() if g in q) >= NEAR + 1e-4:
                    return True
        return False


def check_one(sub, v=None, say=True):
    """reads the three JSON files and the vault, nothing else of this run; -> {check: 'PASS …' | 'FAIL …'}"""
    v = v or Vault(sub); P = {x: json.load(open(os.path.join(OUT, f'{sub}-{x}.json'), encoding='utf-8')) for x in SEEDS}; R = collections.OrderedDict()
    rows = {(x, q['no']): [v.by[u] for us in q['sides'].values() for u in us] for x, p in P.items() for q in p['places']}; N = len(rows)

    def say_(name, bad, base):
        R[name] = f"{'PASS' if not bad else 'FAIL'} ({base - len(bad) if base else 0} of {base})"
    allq = [(x, q) for x, p in P.items() for q in p['places']]; rs = lambda x, q: rows[(x, q['no'])]
    # 1 the blueprint, straight from the sample paper's rows
    pid = blueprint.SQP[sub]; sq = collections.defaultdict(list)
    for r in v.I:
        if r['paper_id'] == pid and not r['instance_id'].endswith('-VI') and r['vi_alt'] != 'y':
            sq[int(r['q_no'])].append(r)
    pr = {q: float(next(r['q_marks_printed'] for r in s if num(r['q_marks_printed']))) for q, s in sq.items()}; two = lambda s: any(r['side'] == 'B' for r in s); ar = lambda s: s[0]['q_type'] == 'AR'; cs = lambda s: any(r['case_id'] for r in s)
    say_('as many questions as the sample paper, in its order', [x for x, p in P.items() if [q['no'] for q in p['places']] != sorted(sq)], 3)
    say_('section, marks, type and choice as in the sample paper', [1 for x, q in allq for s in [sq[q['no']]] if q['section'] != s[0]['section'] or num(rs(x, q)[0]['q_marks_printed']) != pr[q['no']] or q['marks'] != pr[q['no']]
         or cs(s) != cs(rs(x, q)) or (pr[q['no']] == 1 and ar(s) != ar(rs(x, q))) or (not cs(s) and two(s) != two(rs(x, q)))], N)
    M = lambda s, side: sum(v.marks(r) for r in s if r['side'] == side)
    say_('case questions cut as in the sample paper' + (' (Physics: with the choice the board puts inside)' if sub == 'PHY' else ''), [1 for x, q in allq if cs(sq[q['no']]) and not
         ((M(rs(x, q), ''), M(rs(x, q), 'A'), M(rs(x, q), 'B')) == (M(sq[q['no']], ''), M(sq[q['no']], 'A'), M(sq[q['no']], 'B')) or sub == 'PHY' and (M(rs(x, q), ''), M(rs(x, q), 'A'), M(rs(x, q), 'B')) == (3, 1, 1))], sum(cs(sq[q['no']]) for _, q in allq))
    say_('total marks', [x for x, p in P.items() if sum(q['marks'] for q in p['places']) != float(v.bp[pid]['total_marks'])], 3)
    # 2 real, whole, allowed
    whole = collections.defaultdict(set)
    for r in v.I:
        if r['vi_alt'] != 'y' and not r['instance_id'].endswith('-VI'):
            whole[(r['paper_id'], int(r['q_no']))].add(r['instance_id'])
    say_('the whole printed question, every side and part', [1 for x, q in allq if {r['instance_id'] for r in rs(x, q)} != whole[(q['paper_id'], q['q_no'])] or any(v.by[u]['side'] != s for s, us in q['sides'].items() for u in us)], N)
    qu = quarantined(sub)
    say_('regular board papers 2023 to 2026, nothing deleted or quarantined', [1 for x, q in allq if any(r['exam'] not in ('MAIN', 'COMPT') or '/B' in r['paper_code'] or r['vi_alt'] == 'y' or not '2023' <= r['year'] <= '2026' or v.deleted(r) for r in rs(x, q)) or q['paper_id'] in qu], N)
    bad = 0
    for x, q in allq:
        for s in ('A', 'B') if two(rs(x, q)) else ('',):
            part = [r for r in rs(x, q) if r['side'] in ('', s)]; st = [y for r in part for y in v.scheme(r)[0]]; t = sum(float(y['marks']) for y in st if num(y['marks']) is not None)
            bad += any(not v.scheme(r)[0] for r in part) or any(num(y['marks']) is None for y in st) or not (t == q['marks'] or t > q['marks'] and v.any_k(part))
    say_('scheme complete, its marks add up on every side', [1] * bad, N)
    # 3 nothing twice
    fam = {(x, q['no']): {v.family(r) for r in rs(x, q)} for x, q in allq}; c = collections.Counter(f for s in fam.values() for f in s)
    say_('no question, shuffle or variant in two places of the three papers', [f for f, n in c.items() if n > 1], len(c))
    mp = mock_papers(sub); F = lambda us: {v.family(v.by[u]) for u in us if u in v.by}; bankf = os.path.join(PRED, f'bank-{NAMES[sub].lower()}.csv')
    ban = {'a mock': {v.family(r) for r in v.I if r['paper_id'] in mp} | F(in_mocks(sub)), 'served.csv': F(uids_of(os.path.join(LEDGERS, 'served.csv'), sub))}
    if os.path.exists(bankf):
        ban['the bank'] = F(uids_of(bankf, sub, 'uids'))
    for n, s in ban.items():
        say_('none stands in ' + n, [f for f in c if f in s], len(c))
    code = {(x, q['no']): {v.code_of(r) for r in rs(x, q)} - {''} for x, q in allq}; K = sorted(rows)
    say_('no pattern code twice in one paper', [1 for i, a in enumerate(K) for b in K[:i] if a[0] == b[0] and code[a] & code[b]], N)
    Q = gather(v.I); W = Words({t for s in Q.values() for t in texts(s)}); tx = {k: texts(rows[k]) for k in K}; chap = {k: {r['chapter'] for r in rows[k]} for k in K}
    say_('no two read nearly the same, in one paper or two', [1 for i, a in enumerate(K) for b in K[:i] if chap[a] & chap[b] and W.near(tx[a], tx[b])], N * (N - 1) // 2)
    B = collections.defaultdict(set); allban = set().union(*ban.values())
    for s in Q.values():
        if kind(s[0]) in ('MAIN', 'COMPT') and any(v.family(r) in allban for r in s):
            for c_ in {r['chapter'] for r in s}:
                B[c_] |= set(texts(s))
    hit = {c_: (lambda x, z=B[c_]: W.near([x], z)) for c_ in B}; share = {k: repeats(rows[k], weigh(v, rows[k], float(rows[k][0]['q_marks_printed'])), float(rows[k][0]['q_marks_printed']), lambda x, k=k: any(hit[c_](x) for c_ in chap[k] if c_ in hit)) for k in K}
    say_('none repeats more than half of itself from ' + ', '.join(ban) + f' ({sum(0 < x for x in share.values())} repeat a part)', [1 for x in share.values() if x > .5], N)
    # 4 the forecast
    T = read_csv(os.path.join(PRED, f'{NAMES[sub].lower()}-topics.csv')); lev = {r['topic_id']: r['level'] for r in T}; want = collections.Counter(); far = off = 0; most = 0.
    for r in T:
        want[r['chapter']] += float(r['marks_expected'])
    want, unit = aims(v, want); wrong = 0
    for x, p in P.items():
        ch, lv = collections.Counter(), collections.Counter()
        for q in p['places']:
            z = rs(x, q); raw = M(z, '') + max(M(z, 'A'), M(z, 'B')); k = min(1, q['marks'] / raw)
            for r in z:
                y = v.marks(r) * k * (.5 if r['side'] else 1); ch[r['chapter']] += y; lv[lev[r['topic_id']]] += y
        wrong += sum(abs(sum(ch[c_] for c_ in cs) - m) > .011 for cs, m in unit.values()); far += sum(abs(ch[c_] - want[c_]) > SLACK + 1e-6 for c_ in want); d = [abs(100 * lv[k] / p['total'] - s) for k, s in zip(LEVELS, SHARE)]; off += sum(y > LIMIT for y in d); most = max(most, *d)
    say_("every unit carries the board's own marks", [1] * wrong, 3 * len(unit)); say_('chapter marks within one mark of the forecast', [1] * far, 3 * len(want)); say_('HIGH / MEDIUM / LOW about 60 / 27 / 13 % (never 5 points off)', [1] * off, 9)
    # 5 where from
    res = F(uids_of(os.path.join(LEDGERS, 'reserve.csv'), sub)); say_("'reserve' and 'free' said right", [1 for x, q in allq if (q['from'] == 'reserve') != bool(fam[(x, q['no'])] & res)], N)
    H = {r['uid'] for r in read_csv(HELD) if r['subject'] == sub and r['why'] == WHY}; need = {r['instance_id'] for x, q in allq if q['from'] == 'free' for f in fam[(x, q['no'])] for r in v.copies[f]}
    say_('held-2027.csv has every copy of the free ones and nothing else', sorted(H ^ need), len(need))
    if say:
        for n, r in R.items():
            print(f'  {r:22} {n}')
    return R


if __name__ == '__main__':
    a = sys.argv[1:]; subs = [x for x in a if x in NAMES] or ['PHY', 'CHE', 'MAT']
    if a[:1] == ['draw']:
        draw(subs, '--redo' in a)
    elif a[:1] == ['mend']:
        mend(subs)
    elif a[:1] == ['check']:
        ok = True
        for s_ in subs:
            t_ = time.time(); print(s_); r_ = check_one(s_); ok &= all(x.startswith('PASS') for x in r_.values()); print(f"  {'ALL PASS' if all(x.startswith('PASS') for x in r_.values()) else 'FAIL'}, {time.time() - t_:.0f} s")
        sys.exit(0 if ok else 1)
    else:
        raise SystemExit(__doc__)
