#!/usr/bin/env python3
"""bank_eng_add.py - fills the kinds of the English bank that hold fewer than ten questions, from all 93 papers of 2022 to 2026 (MI-00
D20). Nothing that stands in the bank, the papers or the mocks moves. A question comes in only when the scheme pays its marks, its
picture is whole (85% of its words), nothing kept reads like it (the Packs' own filter), a reader has read it against the kept ones
of its chapter and found that none asks the same or lies inside it (shared words find only a part of those: 65 of 100 at best; so a
question nobody has read stays out: the readings are SECRET-parts/-relations-English of 26 Dec for 2024 to 2026 and SECRET-read-
2022-2023.csv for the older years), and it is not near one already in the bank. Newest first, the least used chapter first. Long answers on one text (2022, 2023) stay out: every paper
since 2024 joins two. Writes 'bank' and 'bank_added' into eng-plan.json. Prints counts only.
usage: python3 instructor/tools/bank_eng_add.py [write]"""
import collections, csv, json, os, re, sys
import eng_core as E, build_eng_units as B
PF = os.path.join(E.ROOT, 'instructor/predictions/2027/eng-plan.json'); PLAN = json.load(open(PF)); D = os.path.join(E.ROOT, 'instructor/packs/checks-pe-english')
OLD = [x for x in PLAN['bank'] if x not in PLAN.get('bank_added', [])]; KEPT = B.SECRET

def ties():
    """{uid: uids the reading of 26 Dec found to ask the same, or one inside the other}; X: marked by the reader as not to be used alone"""
    N = collections.defaultdict(list); T = collections.defaultdict(set); X = set()
    for r in csv.reader(open(os.path.join(D, 'SECRET-parts-English.csv'))):
        if len(r) > 1 and r[0].isdigit(): N[int(r[0])].append(r[1])
    for l in open(os.path.join(D, 'SECRET-relations-English.txt'), encoding='utf-8'):
        h = l.split('|')[0].strip(); g = [int(x) for x in re.findall(r'\d+', h)]
        if h[:2] == 'S ': pairs = [(a, b) for a in g for b in g if a != b]
        elif h[:2] == 'P ': pairs = [(g[0], b) for b in g[1:]] + [(b, g[0]) for b in g[1:]]
        elif h[:2] == 'X ': X |= set(N[g[0]]); continue
        else: continue
        for a, b in pairs:
            for u in N[a]: T[u] |= set(N[b])
    return T, X, {u for L in N.values() for u in L}
READ2 = os.path.join(D, 'SECRET-read-2022-2023.csv')        # uid, ok | same | inside | no: a reader's word on each older question
def older(): return {r[0]: r[1] for r in csv.reader(open(READ2))} if os.path.exists(READ2) else {}
WORDS = lambda t: {w for w in re.findall(r"[a-z']{4,}", t.lower()) if w not in STOP}
STOP = set('what does that this with from they their have which about answer explain describe discuss comment support would were been being them than there these those your when into upon also only more most very such other another both between poem poet story lesson chapter text author writer narrator reader according based reference context'.split())
def share(a, b): a, b = WORDS(a), WORDS(b); return len(a & b) / max(1, min(len(a), len(b)))
steps = lambda u: ' '.join(s['step_text'] + ' ' + s['alt_accepted'] for st in u.steps for s in st)

def usable():
    T, X, read = ties(); keep = {u.uid for u in KEPT}; inb = set(OLD); out = []; why = collections.Counter(); O = older(); word = lambda u: next((O[x] for x in [u.uid] + sorted(E.TW[u.uid]) if x in O), '')
    for u in E.US:
        if u.exam == 'SQP' or u.uid in inb: continue
        r = 'kept or like a kept one' if u.uid in B.HID else 'one text only' if u.q == 12 and u.kind in ('one poem', 'one prose text') else 'scheme' if not u.ok else 'no whole picture' if not u.crop or u.crop['words'] < .85 else 'tied to a kept one' if T[u.uid] & keep else 'tied to a bank one' if T[u.uid] & inb else 'marked by the reader' if u.uid in X else ''
        if not r and u.q > 9 and u.uid not in read: r = {'ok': '', '': 'not read yet'}.get(word(u), 'the reader said no')
        why[(u.q, r or 'usable')] += 1
        if not r: out.append(u)
    return out, why

def add():
    can, why = usable(); T, X, read = ties(); O = older(); bank = [E.BY[x] for x in OLD]; new = []; note = []; rank = lambda u: (-int(u.year), u.exam == 'COMPT', u.pid); kinds = collections.OrderedDict(((u.q, u.kind), 0) for u in sorted(E.US, key=lambda u: u.q) if u.exam != 'SQP' and not (u.q == 12 and u.kind.startswith('one ')))
    for q, k in kinds:
        have = [u for u in bank if (u.q, u.kind) == (q, k)]
        if q < 10 and len(have) >= 10 or len(have) >= 10: continue
        c = collections.Counter(x for u in have for x in u.ch); L = [min(g, key=rank) for g in E.groups([u for u in can if (u.q, u.kind) == (q, k)])]; got = []
        while L and len(have) + len(got) < 10:
            u = min(L, key=lambda u: (sum(c[x] for x in u.ch) / len(u.ch), rank(u), u.uid)); L.remove(u)
            if E.near(u, bank + new) or T[u.uid] & {x.uid for x in bank + new} or any(set(u.ch) & set(x.ch) and x.q == u.q and share(u.text, x.text) >= .6 for x in bank + new): continue
            got.append(u); new.append(u); c.update(u.ch)
        note.append((q, k, len(have), len(have) + len(got)))
    return new, note, why

if __name__ == '__main__':
    new, note, why = add()
    for q in (10, 11, 12, 13): print(q, {r: n for (a, r), n in sorted(why.items()) if a == q})
    for x in note: print(x[0], x[1], ':', x[2], '->', x[3])
    print('added', len(new), 'years', dict(collections.Counter(u.year for u in new)), 'bank', len(OLD) + len(new))
    if 'write' in sys.argv: PLAN['bank_added'] = [u.uid for u in new]; PLAN['bank'] = OLD + PLAN['bank_added']; json.dump(PLAN, open(PF, 'w'), indent=0); print('written')
