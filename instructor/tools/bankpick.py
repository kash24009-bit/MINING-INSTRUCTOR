#!/usr/bin/env python3
"""bankpick.py - picks the questions of the three banks "The most likely questions" (MI-00 D17, her order 37a part 3, a to e).
Selection and data only: no question text is written, only uids, labels and numbers. The page builder reads the files.

  python3 instructor/tools/bankpick.py physics chemistry maths     -> instructor/predictions/2027/bank-<subject>.csv
  python3 instructor/tools/bankpick.py --check physics ...         -> reads the files back and tests every rule on the vault

How many   expected marks x 1.2, rounded up, one at least, six at most.
Which      down the topic's kinds in the order of <subject>-kinds-in-topic.csv (a kind asked in two topics stands in both), one question each, then a second round; a kind that already
           stands in the bank as a part of another item of the topic counts as asked. Of a kind first the questions a Pack quotes
           or she was served, then free ones; among them the newest year, main paper before compartment, then the one with the
           larger share of the topic. Where the topic has carried 3 or 5 marks one item has that size, and one is an MCQ or
           assertion-reason if it was ever asked so (first another question of a chosen kind, else the lowest place is exchanged).
Item       the parts of one side of one printed question that belong to the topic; the whole side when a part needs the rest
           (case, cut stem "...", one sentence split in parts, words that point back) or needs the board's print (figure, drawing).
Never      a reserved question (any copy), a paper for the visually impaired only, deleted syllabus, a quarantined paper, a sample
           paper, a question without printed scheme lines, one that cannot be shown completely, two copies of one question; two
           questions that read the same (similarity 0.72) only when nothing else is left.
Star       the wording stood in three or more different board years: part labels off, numbers blanked, letter groups of 3 to 5
           (tf-idf, groups seen twice at least), cosine 0.72 or more. The same measure gives 12, 27 and 17% of the marks of 2026
           an older near-twin; her order (37a, 0d) says 11, 27 and 17. Reserved papers count for the years, their uids are not printed.
Half mark  in this order: a deduction printed in the question's own scheme, a loss named in the registry's note on the kind
           (pack.clean_trap), the lines that carry 1/2 in the scheme. Blank when the data shows nothing.
Needs scipy (pip install scipy)."""
import collections, csv, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path[:0] = [os.path.join(ROOT, 'tools'), HERE]
import numpy as np                                        # noqa: E402
import scipy.sparse as sp                                 # noqa: E402
import mi                                                 # noqa: E402
from milib import LEDGERS, Vault, is_vi, kind, label, read_csv, reserved_families, reserved_uids, write_csv   # noqa: E402
from pack import CITE, clean_trap                         # noqa: E402

PRED = os.path.join(ROOT, 'instructor', 'predictions', '2027'); SUB = dict(physics='PHY', chemistry='CHE', maths='MAT'); ASKED = dict(physics=143, chemistry=127, maths=124)
COLS = ('topic_rank topic_id item_no pattern_code kind uids scheme_uids side label marks type source_from star_years star_uids star_on kind_years_asked of_years has_figure needs_whole_side '
        'half_mark half_mark_basis round why marks_topic also_codes display why_whole paper_id q_no near_same').split()
NUM = re.compile(r'^\d+(?:\.\d+)?$'); SIM = .72; OBJ = ('MCQ', 'AR')
want = lambda m: min(6, max(1, math.ceil(float(m) * 1.2 - 1e-9)))
f1 = lambda x: f'{x:g}'
unlabel = lambda t: re.sub(r'^\s*(?:\((?:[a-zA-Z]|[ivxIVX]+|\d)\)\s*)+', '', t or '')
same = lambda t: re.sub(r'[^a-z0-9<>+\-*/=^|]+', '', unlabel(t).lower())


class Wording:
    """how alike two board questions read"""
    def __init__(self, rows):
        self.at = {r['instance_id']: i for i, r in enumerate(rows)}; voc, I, J, D = {}, [], [], []
        for i, r in enumerate(rows):
            t = re.sub(r'\s+', ' ', re.sub(r'\d+(?:\.\d+)?(?:e[+-]?\d+)?', '0', (unlabel(r['stem']) + ' ' + r['options']).lower())).strip()
            for g, c in collections.Counter(t[a:a + n] for n in (3, 4, 5) for a in range(len(t) - n + 1)).items():
                I.append(i); J.append(voc.setdefault(g, len(voc))); D.append(c)
        X = sp.csr_matrix((np.array(D, float), (I, J)), shape=(len(rows), len(voc))); X = X[:, np.bincount(X.indices, minlength=X.shape[1]) >= 2]
        X = X @ sp.diags(np.log((1 + X.shape[0]) / (1 + np.bincount(X.indices, minlength=X.shape[1]))) + 1)
        n = np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); n[n == 0] = 1; self.X = (sp.diags(1 / n) @ X).tocsr(); self.rows = rows

    def like(self, uid):
        s = (self.X @ self.X[self.at[uid]].T).toarray().ravel(); return [(self.rows[i], float(s[i])) for i in np.flatnonzero(s >= SIM - 1e-9)]

    def near(self, uids, chosen):
        if not chosen: return False
        return float((self.X[[self.at[u] for u in uids]] @ self.X[[self.at[u] for u in chosen]].T).max()) >= SIM


BACK = re.compile(r'\b(above|aforesaid|former|latter|previous part|earlier part|part \(?[a-z0-9]+\)?|said)\b', re.I)
PRO = re.compile(r'\b(it|its|they|them|their|this|these|those|the same)\b', re.I)
NOUNS = 'point points compound compounds metal metals curve curves region material sphere spheres lens lenses wire wires loop particle particles cell cells element elements solution solutions event events matrix line lines ion ions gas substance reaction species alcohol ester acid amine complex resistor capacitor coil rod plate plates medium student person'
NAMED = re.compile(r"\b(?:%s)\s+'?\(?([A-Z](?:_\w+)?)\b" % '|'.join(NOUNS.split()))
word1 = lambda w: w.lower().rstrip('s')


def pointing(r, before):
    """does this part point back to an earlier part of its question?"""
    t = unlabel(r['stem']); w = re.findall(r"[A-Za-z][\w'^-]*", t)
    if BACK.search(t) or re.match(r'(?:also|hence|thus|now|then|so|therefore|and|or|using (?:it|this|the))\b', t, re.I): return True
    if not re.match(r'(?:define|state|what (?:is|are|do)|name|write (?:the|two|any|one)|explain|mention|give|draw|derive|why|how)\b', t, re.I) or len(w) <= 7:
        m = PRO.search(t)
        if m and len([x for x in re.findall(r'[A-Za-z]{4,}', t[:m.start()]) if x.lower() not in ('calculate', 'find', 'what', 'when', 'will', 'write', 'draw', 'explain', 'obtain', 'show', 'name', 'state', 'define', 'give', 'which', 'does', 'determine')]) < (1 if re.match('define|state|name|what', t, re.I) else 2): return True
    old = ' '.join(unlabel(b['stem']) for b in before)
    new = {word1(x) for m in re.finditer(r'\b(?:an?|two|three|four|one|another)\s+((?:[\w-]+\s+){0,3}[\w-]+)', old, re.I) for x in m.group(1).split() if len(x) > 3}
    own = {word1(x) for m in re.finditer(r'\b(?:an?|two|three|four|one|another)\s+((?:[\w-]+\s+){0,3}[\w-]+)', t, re.I) for x in m.group(1).split() if len(x) > 3}
    for m in re.finditer(r'\bthe\s+((?:[\w-]+\s+){0,1}[\w-]+)', t, re.I):
        if {word1(x) for x in m.group(1).split() if len(x) > 3} & (new - own): return True
    return any(re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(m.group(1)), old) for m in NAMED.finditer(t))


UNIT = (r'(?:ohm|[kMGmunp]?(?:V|A|N|C|J|W|T|H|F|Hz|m|eV|S|Pa|L|g|s)|cm|km|rad|deg(?: C)?|°|Wb|kg|K|D|mol|atm|bar|min|hours?|years?|days?|micro\w|Ang\w*|sq\.? ?units?|units?|u|amu|dioptres?|kJ|dm)')
TAIL = re.compile(r'\d\)?\s*(?:x\s*10\S*\s*)?' + UNIT + r'(?:[\s.^/*-]*(?:' + UNIT + r'|-?\d+|\^))*\s*\.?$')
EL = dict(formula='the formula', substitution='the substitution', diagram='the diagram', graph='the graph', label='the labels', unit='the unit', reason='the reason', definition='the definition', condition='the condition',
          structure='the structure', reaction='the equation', mechanism='each step of the mechanism')
GERUND = re.compile(r'(?:Leaving|Using|Drawing|Missing|Adding|Taking|Treating|Forgetting|Confusing|Saying|Reading|Choosing|Ignoring|Counting|Writing|Giving|Mixing|Dropping|Stopping|Putting|Applying|Swapping|Omitting|No figure|A bare)\b')
LOSS = re.compile(r"\b(deduct\w*|loses?|lost|no credit|not awarded|only if|left out|leav\w+ out)\b", re.I)
NOLOSS = re.compile(r"\bsic\b|accept|full marks|\bfull [\d.]+ marks|penali[sz]ed|not deducted|no marks? deducted|of its own|awards? the mark|printed|no key|even without|every student|scheme slip|slip\b", re.I)
bare = lambda t: re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)', '', t or '').strip()


def half_mark(v, rows, code, res):
    """(at most 25 words, where it comes from) on how the half mark usually goes; nothing invented"""
    L = [(r, s) for r in rows for s in v.scheme(r)[0]]
    for r, s in L:                                        # 1. printed in this very scheme
        m = re.search(r'deducts?\s+(?:0\.5|1/2|½|half(?: an?| a)?)\s*(?:marks?)?\s*(for|if)\s+([^();.]+)', s['step_text'], re.I)
        if m:
            t = 'The scheme takes off ½ ' + m.group(1).lower() + ' ' + ' '.join(m.group(2).split()) + '.'
            if len(t.split()) <= 25: return t, f"deduction printed in the scheme, {s['award_id']}"
    g = v.reg.get(code)
    if g:                                                 # 2. a loss the registry names for this kind
        fams = {v.family(r) for r in v.I if v.code_of(r) == code}
        for seg in re.split(r';\s+(?![^()]*\))', clean_trap(v, g['traps'], fams, res)):
            t = re.sub(r'\s*\([^()]*(?:\([^()]*\)[^()]*)*\)', lambda m: '' if CITE.search(m.group(0)) or re.search(r'20\d\d|SQP', m.group(0)) else m.group(0), seg).strip(' .')
            t = re.sub(r'^\s*(?:Note\s*)?(?:(?:SQP )?20\d\d\S*(?: \w+)? [\w/]+ )?Q\w+(?:\(\w+\))*\s*:\s*', '', t)
            if not t or NOLOSS.search(t) or CITE.search(t) or re.search(r'20\d\d', t) or not (LOSS.search(t) or GERUND.match(t)): continue
            t = re.sub(r"(?<![\d/])1/2(?![\d/])|\b0\.5\b|\bhalf a mark\b", '½', t); t = re.sub(r'^Deduct ½', 'Schemes of this kind take off ½', re.sub(r'^½ (?:is )?deducted', 'Schemes of this kind take off ½', t)); t = t[:1].upper() + t[1:] + '.'
            if 3 <= len(t.split()) <= 25: return t, f'registry note on {code}'
    H = [(r, s, k) for r in rows for k, s in enumerate(v.scheme(r)[0], 1) if s['marks'] in ('0.5', '.5') and r['q_type'] not in OBJ]
    if not H: return '', ''
    el, method = [], 0                                    # 3. the lines that carry the halves
    for r, s, k in H:
        last = k == len(v.scheme(r)[0]); t = re.split(r'\s*(?:;|=>)\s*', bare(s['step_text']).rstrip(' .'))[-1]
        if s['step_kind'] == 'result':
            talk = r['q_type'] not in ('NUM', 'DRV', 'APP', 'PRF', 'SLV', 'EVL') and not TAIL.search(t)
            e = 'the answer itself' if talk else 'the value with its unit' if TAIL.search(t) else 'the last line with its constant C' if last and v.sub == 'MAT' and re.search(r'\+ ?[cC]\b', t) else 'the final result' if last else 'the result in the middle'
        elif s['step_kind'] in EL: e = EL[s['step_kind']]
        else: method += 1; continue
        if e not in el: el.append(e)
    basis = '½ lines of the scheme: ' + ' '.join(s['award_id'] for _, s, _ in H[:8])
    if not el: return (f"{method} working line{'s carry' if method > 1 else ' carries'} ½ {'each' if method > 1 else 'alone'}: write every step down.", basis) if method else ('', '')
    if len(el) == 1 and not method: return f'½ stands on {el[0]} alone: leave it out and it is lost.', basis
    if 'the value with its unit' in el: el = [e for e in el if e not in ('the final result', 'the result in the middle')]
    if 'the final result' in el: el = [e for e in el if e != 'the result in the middle']
    if el == ['the answer itself'] and not method: return '', ''   # says nothing she could use
    if len(el) > 3: el = [*el[:2], el[-1]]
    if method and len(el) < 3: el.append('the working lines')
    return ('½ each for ' + ', '.join(el[:-1]) + (' and ' if len(el) > 1 else '') + el[-1] + ': skip one and its ½ is lost.') if len(el) > 1 else f'½ for {el[0]}: leave it out and it is lost.', basis


class Bank:
    def __init__(self, s):
        self.s, self.sub = s, SUB[s]; v = self.v = Vault(self.sub); self.rfam = reserved_families(v); self.res = reserved_uids(self.sub)
        vd, kit = mi.kit(self.sub); self.quar = set(kit.validate(vd)[1])
        fam = lambda name: {v.family(v.by[r['uid']]) for r in read_csv(os.path.join(LEDGERS, name)) if r['uid'] in v.by}
        own = [r for r in read_csv(os.path.join(LEDGERS, 'served.csv')) if r['uid'] in v.by]; line = lambda a: {v.family(v.by[r['uid']]) for r in own if r['paper'].startswith(a)}
        self.pack, self.served, self.paper = fam('pack_used.csv'), {v.family(v.by[r['uid']]) for r in own if not r['paper'].startswith(('bank 2027', 'prediction paper'))}, line('prediction paper')
        self.crop = {r['figure_id']: r['ok'] for r in read_csv(os.path.join(ROOT, 'work', 'crops', 'log.csv'))}
        self.over = collections.Counter(); self.T = read_csv(os.path.join(PRED, s + '-topics.csv')); self.K = collections.defaultdict(list)
        for k in read_csv(os.path.join(PRED, s + '-kinds-in-topic.csv')): self.K[k['topic_id']].append(k)   # one row per topic and kind, in order
        self.W = Wording([r for r in v.I if kind(r) in ('MAIN', 'COMPT', 'VI')])
        q = collections.defaultdict(list)                 # one side of one printed question; a case keeps its common parts on both sides
        for r in v.I:
            if kind(r) in ('MAIN', 'COMPT') and r['vi_alt'] != 'y': q[(r['paper_id'], r['q_no'])].append(r)
        self.G = {}
        for (p, n), rs in q.items():
            for side in sorted({r['side'] for r in rs}):
                if side or not any(r['side'] for r in rs): self.G[(p, n, side)] = [r for r in rs if r['side'] in ('', side)]
        self.of = collections.defaultdict(list)
        for g, rs in self.G.items():
            for r in rs: self.of[r['instance_id']].append(g)
        self.bycode = collections.defaultdict(list)
        for r in v.I:
            if kind(r) in ('MAIN', 'COMPT') and r['vi_alt'] != 'y': self.bycode[v.code_of(r)].append(r)

    def lines(self, r):
        """the printed scheme lines of a row and the row that holds them"""
        v = self.v
        for u in dict.fromkeys((r['instance_id'], v.family(r))):
            st = v.steps.get(u)
            if st: return (st, u) if all(x['provenance'] == 'PRINTED' and NUM.match(x['marks'] or '') for x in st) else ([], '')
        return [], ''

    def item(self, g, r, topic):
        """the item that shows row r of side g for a topic, or the reason why it cannot stand in a bank"""
        v, rs = self.v, self.G[g]; mine = [x for x in rs if x['topic_id'] == topic or x is r]; rest = [x for x in rs if x not in mine]; why = ''
        table = lambda x: re.search(r'\b(?:figure|fig\.|diagram|circuit|graph|table|map)\b.{0,30}\b(?:shown|given|below|above|alongside)\b|\b(?:shown|given)\b.{0,24}\b(?:figure|fig\.|diagram|circuit|graph|table)\b|\bshown (?:below|above|alongside)\b', x['stem'], re.I)
        four = lambda x: x['q_type'] == 'MCQ' and len(re.findall(r'(?:^|\|)\s*[A-Da-d]\)', x['options'])) != 4
        note = lambda x: re.search(r'\([^()]*\b(?:arrow|ring|bond(?:ed)?|pasted|picture|struck|circled|handwritten|hexagon|written (?:above|below|under)|(?:above|below|under|over) the|to the (?:left|right)|vertical|horizontal|line through|drawn|column|row \d|printed)\b[^()]*\)', x['stem'] + ' ' + x['options'], re.I)
        printed = lambda xs: any(table(x) or four(x) or note(x) or x['has_figure'] == 'y' or x['case_id'] or re.search(r'\.\.\.|…|\bdrawn\b|\bUNK\b', x['stem'] + x['options']) for x in xs)
        crop = printed(mine)
        if rest:
            if any(x['case_id'] for x in rs): why = 'case'
            elif any(re.search(r'\.\.\.|…', x['stem']) for x in mine): why = 'cut stem'
            elif any(same(x['stem']) == same(y['stem']) for x in mine for y in rest): why = 'one sentence'
            elif any(pointing(x, [y for y in rs[:rs.index(x)] if y not in mine]) for x in mine if any(y in rest for y in rs[:rs.index(x)])): why = 'points back'
            elif crop: why = 'figure'
        show = rs if why else mine; crop = printed(show) or len(show) == len(rs) and v.any_k(rs) and len(rs) > 1
        if any(v.family(x) in self.rfam for x in show): return 'reserved'
        if any(v.family(x) in self.paper for x in show): return 'in a prediction paper'
        if any(v.deleted(x) for x in show): return 'deleted'
        if g[0] in self.quar: return 'quarantined'
        L = [self.lines(x) for x in show]
        if not all(a for a, _ in L): return 'no printed scheme'
        if crop and int(show[0]['year']) < 2023: return 'cannot be shown'   # the board's print is cut for 2023 to 2026 only
        if crop and self.crop.get(f"QN-{g[0]}-Q{int(g[1]):02d}{g[2]}") == 'n': return 'cannot be shown'
        mk = [v.marks(x) for x in show]; pay = [sum(float(s['marks']) for s in a) for a, _ in L]; tot = sum(mk); qp = [float(x['q_marks_printed']) for x in show if NUM.match(x['q_marks_printed'] or '')]
        if any(abs(a - b) > .01 for a, b in zip(mk, pay)) or not tot: return 'marks do not add up'
        if len(show) == len(rs) and qp and abs(tot - max(qp)) > .01:
            if tot > max(qp) and v.any_k(rs): tot = max(qp)
            else: return 'marks do not add up'
        fam = frozenset(v.family(x) for x in show); size = sum(v.marks(x) for x in mine); k = v.family(r)
        seen = 0 if k in self.pack | self.served else 1 if fam & (self.pack | self.served) else 2
        return dict(g=g, r=r, show=show, mine=mine, fam=fam, size=size, marks=tot, scheme=[u for _, u in L], own=all(u == x['instance_id'] for x, (_, u) in zip(show, L)), why_whole=why, crop=crop, seen=seen,
                    src='pack' if (k if seen == 0 else None) in self.pack or seen == 1 and fam & self.pack else 'served' if seen < 2 else 'free', type=r['q_type'], main=kind(r) == 'MAIN', year=int(r['year']),
                    codes=[c for c in dict.fromkeys(v.code_of(x) for x in mine) if c])

    def candidates(self, topic, code):
        rows = [r for r in self.bycode[code] if r['topic_id'] == topic]; best, no = {}, collections.Counter()
        for r in rows:
            gs = self.of[r['instance_id']]
            for g in gs:
                it = self.item(g, r, topic)
                if isinstance(it, str): no[it] += 1; continue
                it['key'] = (it['seen'], -it['year'], not it['main'], -round(it['size'] / sum(self.v.marks(x) for x in it['show']), 2), it['crop'], not it['own'], g)
                if it['fam'] not in best or (not it['own'], it['key']) < (not best[it['fam']]['own'], best[it['fam']]['key']): best[it['fam']] = it
        return sorted(best.values(), key=lambda i: i['key']), no

    def pick(self, t, used, chosen):
        T = t['topic_id']; n = want(t['marks_expected']); kinds = self.K[T]; C, why_not = {}, collections.Counter()
        for k in kinds:
            C[k['pattern_code']], no = self.candidates(T, k['pattern_code'])
            if not C[k['pattern_code']]: why_not[no.most_common(1)[0][0] if no else ('sample paper only' if any(kind(r) == 'SQP' for r in self.v.I if self.v.code_of(r) == k['pattern_code']) else 'visually-impaired paper only')] += 1
        order = {k['pattern_code']: i for i, k in enumerate(kinds)}; sz = lambda i: i['size'] in (3, 5); mc = lambda i: i['type'] in OBJ
        rows = [r for r in self.v.I if r['topic_id'] == T and kind(r) in ('MAIN', 'COMPT') and r['vi_alt'] != 'y' and not self.v.deleted(r)]
        carried = any(sum(self.v.marks(x) for x in self.G[g] if x['topic_id'] == T) in (3, 5) for g in {g for r in rows for g in self.of[r['instance_id']]}); objective = any(r['q_type'] in OBJ for r in rows)
        P = []
        free = lambda i, near, skip=(): not any(i['fam'] & p['fam'] for p in P if p not in skip) and not i['fam'] & used and (near or not self.W.near([x['instance_id'] for x in i['mine']], chosen + [x['instance_id'] for p in P if p not in skip for x in p['mine']]))
        def take(c, ok=lambda i: True, near=False, skip=()):
            return next((i for i in C[c] if ok(i) and free(i, near, skip)), None)
        if n == 1 and carried and objective:              # one place, two conditions: the first kind that meets either
            for c in C:
                i = take(c, lambda i: sz(i) or mc(i))
                if i: P.append(dict(i, code=c, round=1, why='order' if not order[c] else 'size or MCQ')); break
        for near in (False, True):
            for rd in range(1, 7):
                for c in C:
                    if len(P) >= n: break
                    if sum(c == p['code'] or c in p['codes'] for p in P) >= rd: continue
                    i = take(c, near=near)
                    if i: P.append(dict(i, code=c, round=rd, why='order', near='y' if near else ''))
        state = {}
        for name, has, test, other in (('size', carried, sz, mc), ('mcq', objective, mc, sz)):
            if not has: state[name] = 'does not apply'; continue
            if any(test(p) for p in P): state[name] = 'met'; continue
            oth = objective if name == 'size' else carried; sole = lambda p: oth and other(p) and sum(other(q) for q in P) == 1; done = False
            for p in sorted(P, key=lambda p: (p['round'], order[p['code']])):   # another question of a chosen kind
                i = take(p['code'], lambda i: test(i) and (not sole(p) or other(i)), skip=(p,))
                if i: P[P.index(p)] = dict(i, code=p['code'], round=p['round'], why='size 3 or 5' if name == 'size' else 'MCQ'); done = True; break
            if not done:                                  # else the lowest place goes to the first kind that can
                for p in sorted(P, key=lambda p: (-p['round'], -order[p['code']])):
                    if sole(p): continue
                    for c in C:
                        i = take(c, test, skip=(p,))
                        if i: P[P.index(p)] = dict(i, code=c, round=1 + sum(q['code'] == c for q in P if q is not p), why='size 3 or 5' if name == 'size' else 'MCQ'); done = True; break
                    if done: break
            state[name] = 'met by exchange' if done else 'one question only' if n == 1 and P else 'no free question of that kind left' if not any(test(i) for c in C.values() for i in c) else 'only by breaking the other'
        P.sort(key=lambda p: (p['round'], order[p['code']])); low = max([order[p['code']] for p in P if p['why'] == 'order'] or [-1]); got = {c for p in P for c in [p['code'], *p['codes']]}
        for c in C:                                       # the kinds passed over above the lowest one reached
            if order[c] < low and c not in got: self.over['no usable question' if not C[c] else 'its question stands under another topic, or place exchanged'] += 1
        return P, n, state, why_not

    def star(self, it):
        best = ([], [], '')
        for x in it['mine']:
            near = [(r, s) for r, s in self.W.like(x['instance_id'])]; ys = sorted({r['year'] for r, _ in near})
            if len(ys) > len(best[0]) and len(re.findall('[a-z]', unlabel(x['stem']).lower())) >= 25:
                fams = {}
                for r, s in sorted(near, key=lambda a: -a[1]):
                    if self.v.family(r) not in self.rfam: fams.setdefault((r['year'], self.v.family(r)), r['instance_id'])
                best = (ys, [fams[k] for k in sorted(fams)], x['instance_id'])
        return best if len(best[0]) >= 3 else ([], [], '')

    def build(self):
        v = self.v; out, used, chosen = [], set(), []; short, st, need = [], collections.defaultdict(collections.Counter), 0; tell = collections.defaultdict(list)
        for t in self.T:
            P, n, state, no = self.pick(t, used, chosen); need += n
            if len(P) < n: short.append((t['topic_id'], t['level'], n, len(P), dict(no)))
            for k, x in state.items(): st[k][x] += 1; tell[(k, x)].append(t['topic_id'])
            for i, p in enumerate(P, 1):
                k = next(k for k in self.K[t['topic_id']] if k['pattern_code'] == p['code']); ys, us, on = self.star(p); hm, hb = half_mark(v, p['mine'], p['code'], self.res); used |= p['fam']; chosen += [x['instance_id'] for x in p['mine']]
                one = dict(p['show'][0], part=re.sub(r'-?d\d+$', '', p['show'][0]['part'])) if len(p['show']) == 1 else dict(p['show'][0], part='', side=p['g'][2])   # d1, d2 are the miner's own split
                out.append(dict(topic_rank=t['rank'], topic_id=t['topic_id'], item_no=i, pattern_code=p['code'], kind=k['kind'], uids=' '.join(x['instance_id'] for x in p['show']), scheme_uids=' '.join(p['scheme']), side=p['g'][2], label=label(one),
                                marks=f1(p['marks']), type=p['type'], source_from=p['src'], star_years=' '.join(ys), star_uids=' '.join(us), star_on=on, kind_years_asked=k['years_asked'], of_years=k['of_years'], has_figure='y' if any(x['has_figure'] == 'y' for x in p['show']) else 'n',
                                needs_whole_side='y' if p['why_whole'] else 'n', half_mark=hm, half_mark_basis=hb, round=p['round'], why=p['why'], marks_topic=f1(p['size']), also_codes=' '.join(c for c in p['codes'] if c != p['code']),
                                display='crop' if p['crop'] else 'text', why_whole=p['why_whole'], paper_id=p['g'][0], q_no=p['g'][1], near_same=p.get('near', '')))
        write_csv(os.path.join(PRED, f'bank-{self.s}.csv'), COLS, out); c = lambda k: dict(collections.Counter(r[k] for r in out).most_common())
        print(f"{self.s}: {len(out)} questions for {len(self.T)} topics; the rule gives {need}, her order says about {ASKED[self.s]}")
        print('   kinds passed over on the way down:', dict(self.over))
        for x in short: print('   short:', *x[:2], f'needs {x[2]}, has {x[3]}; its kinds without a usable question:', x[4])
        for k, nm in (('size', '3 or 5 marks'), ('mcq', 'MCQ or assertion-reason')): print(f'   {nm}:', dict(st[k])); [print('      ', x, ' '.join(tell[(k, x)])) for x in st[k] if x not in ('met', 'met by exchange', 'does not apply')]
        print('   from', c('source_from'), '| year', dict(sorted(collections.Counter(r['paper_id'].split('-')[1][:4] if r['paper_id'].startswith('T2') else r['paper_id'][:4] for r in out).items())), '| why', c('why'), '| round', c('round'))
        print('   stars', sum(bool(r['star_years']) for r in out), collections.Counter(len(r['star_years'].split()) for r in out if r['star_years']), '| shown as', c('display'), '| whole side', c('why_whole'), '| near-same', sum(r['near_same'] == 'y' for r in out))
        print('   half mark: filled', sum(bool(r['half_mark']) for r in out), collections.Counter(r['half_mark_basis'].split(',')[0].split(':')[0].split(' on ')[0] for r in out), '| marks shown', f1(sum(float(r['marks']) for r in out)), 'on the topic', f1(sum(float(r['marks_topic']) for r in out)))
        return out


def check(s):
    """the file read back and every rule tested on the vault, with code of its own"""
    v = Vault(SUB[s]); R = read_csv(os.path.join(PRED, f'bank-{s}.csv')); T = {t['topic_id']: t for t in read_csv(os.path.join(PRED, s + '-topics.csv'))}; res = reserved_uids(SUB[s]); bad = []; seen = {}; n = collections.Counter()
    copies = collections.defaultdict(set)
    for r in v.I: copies[v.family(r)].add(r['instance_id'])
    for r in R:
        n[r['topic_id']] += 1; tot = 0; U = r['uids'].split(); S = r['scheme_uids'].split()
        if len(U) != len(S): bad.append((r['label'], 'a row without scheme'))
        for u, w in zip(U, S):
            x = v.by[u]; f = v.family(x)
            if copies[f] & res: bad.append((u, 'reserved'))
            if x['exam'] == 'SQP' or is_vi(x) or v.deleted(x): bad.append((u, 'sample paper, VI or deleted'))
            if f in seen and seen[f] != (r['topic_id'], r['item_no']): bad.append((u, 'twice'))
            seen[f] = (r['topic_id'], r['item_no']); pay = sum(float(z['marks']) for z in v.steps[w]); tot += pay
            if v.family(v.by[w]) != f or any(z['provenance'] != 'PRINTED' for z in v.steps[w]): bad.append((u, 'scheme not its own printed one'))
        if abs(tot - float(r['marks'])) > .01 and not v.any_k([v.by[u] for u in U]): bad.append((r['label'], 'marks', r['marks'], tot))
        if not any((v.code_of(v.by[u]) == r['pattern_code']) for u in U): bad.append((r['label'], 'kind not in the item'))
        if len(r['half_mark'].split()) > 25: bad.append((r['label'], 'half mark too long'))
    over = [t for t in T if n[t] > want(T[t]['marks_expected'])]
    print(('PASS' if not bad and not over else 'FAIL'), s, len(R), 'items', sum(len(r['uids'].split()) for r in R), 'question parts', bad[:6], over[:4])
    return not bad and not over


if __name__ == '__main__':
    a = sys.argv[1:]; subs = [x for x in a if x in SUB]
    if '--check' in a: sys.exit(0 if all([check(s) for s in subs]) else 1)
    for s in subs: Bank(s).build()
