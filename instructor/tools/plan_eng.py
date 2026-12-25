#!/usr/bin/env python3
"""plan_eng.py - who gets which English question: three whole papers for the mocks, prediction papers A and B (seeds 2027, 2028), the
bank (MI-00 D17 3a, 4). In a prediction paper the chapters are drawn at random by code, because they can't be told; a chapter comes
back only when every other chapter that fits has been used. Then a question on that chapter is drawn. No question, and none that
reads nearly the same, stands in two places. Writes instructor/predictions/2027/eng-plan.json; prints counts only.
A prediction paper: {"3": [uid of (A), uid of (B)], "10": [six uids], ...}"""
import collections, csv, json, os, random
import eng_core as E
US = E.US
used = {r['uid'] for r in csv.DictReader(open(os.path.join(E.ROOT, 'instructor/ledgers/pack_used.csv')))}; n = collections.Counter(r['paper_id'] for r in E.V.I if r['instance_id'] in used)
MOCKS = sorted((p for p in {u.pid for u in US} if p.startswith('2026-') and p.endswith('1')), key=lambda p: (n[p], p))[:3]   # first sets of the newest main papers, those the Packs quote least
kept = [u for u in US if u.pid in MOCKS]; good = [u for u in US if u.exam != 'SQP' and u.ok and u.crop and u.crop['words'] >= .85 and not E.near(u, kept)]
rank = lambda u: (-int(u.year), u.exam == 'COMPT', u.pid)
KINDS = {3: 2, 4: 2, 5: 2, 6: 2}

def paper(seed, taken):
    rng = random.Random(seed); pool = [u for u in good if not E.near(u, taken)]; seen = collections.Counter(); got = {}
    one = lambda L: rng.choice(sorted((min(g, key=rank) for g in E.groups(L)), key=lambda u: u.uid))   # one of the different questions, its newest print
    def put(q, u): got.setdefault(str(q), []).append(u.uid); pool[:] = [x for x in pool if not E.near(x, [u])]; [seen.update([c]) for c in u.ch if q > 2]
    for q in (1, 2): put(q, one([u for u in pool if u.q == q]))
    for q in (3, 4, 5, 6):                                   # the two sides are two kinds, as the board pairs them: invitation and reply, editor and job, article and report
        a = one([u for u in pool if u.q == q and u.side == 'A']); put(q, a); L = [u for u in pool if u.q == q and u.side == 'B']; put(q, one([u for u in L if q == 3 or u.kind.split(':')[0] != a.kind.split(':')[0]] or L))
    def chapter(q, chs):
        L = [u for u in pool if u.q == q and all(c in chs or q == 12 for c in u.ch) and not (q in (7, 8, 9, 13) and any(E.BY[x].ch == u.ch for x in got.get(str(q), [])))]
        can = sorted({c for u in L for c in u.ch}); low = min(seen[c] for c in can); c = rng.choice([c for c in can if seen[c] == low]); L = [u for u in L if c in u.ch]
        if q == 12: m = min(sum(seen[x] for x in u.ch) for u in L); L = [u for u in L if sum(seen[x] for x in u.ch) == m]
        put(q, one(L))
    for q, chs, k in ((7, E.POEM, 2), (9, E.PROSE, 2), (8, E.VISTAS, 2), (10, E.PROSE, 4), (10, E.POEM, 2), (11, E.VISTAS, 3), (12, E.PROSE + E.POEM, 2), (13, E.VISTAS, 2)):
        for _ in range(k): chapter(q, chs)
    rng.shuffle(got['10']); rng.shuffle(got['11']); return got, seen

def bank(taken):
    """ten different questions for every kind, spread over the chapters: each round takes the chapter used least so far, its newest question"""
    out, note = [], []; pool = [u for u in good if not E.near(u, taken)]; ks = collections.OrderedDict()
    for u in sorted(good, key=lambda u: u.q): ks.setdefault((u.q, u.kind if (u.q, u.kind) not in ((10, 'evaluation'), (11, 'evaluation'), (11, 'application')) else 'other'), 0)
    for q, k in ks:
        L = [min(g, key=rank) for g in E.groups([u for u in pool if u.q == q and (u.kind == k or k == 'other' and u.kind in ('evaluation', 'application'))])]; c = collections.Counter(); pick = []; yr = collections.Counter()
        while L and len(pick) < 10:
            u = min(L, key=lambda u: (sum(c[x] for x in u.ch) / len(u.ch) if q > 2 else 0, rank(u), u.uid)); L.remove(u)
            if E.near(u, pick): continue
            pick.append(u); c.update(u.ch if q > 6 else [])
        out += pick; note.append((q, k, len(pick)))
    return out, note

if __name__ == '__main__':
    plan = dict(mocks={str(i + 1): p for i, p in enumerate(MOCKS)}, papers={}); taken = []
    for name, seed in (('A', 2027), ('B', 2028)):
        got, seen = paper(seed, taken); us = [E.BY[x] for v in got.values() for x in v]; taken += us; plan['papers'][name] = {k: got[k] for k in sorted(got, key=int)}
        print(f'paper {name}: seed {seed}, {len(us)} units, chapters used {len(seen)} of {len(E.CH) - 6}, most often {max(seen.values())} times')
        assert [len(plan['papers'][name][str(q)]) for q in range(1, 14)] == [1, 1, 2, 2, 2, 2, 2, 2, 2, 6, 3, 2, 2]
    b, note = bank(taken); plan['bank'] = [u.uid for u in b]; allu = [x for p in plan['papers'].values() for v in p.values() for x in v] + plan['bank']; assert len(allu) == len(set(allu))
    L = [E.BY[x] for x in allu]; assert not any(E.near(L[i], L[:i]) for i in range(len(L)) if L[i] in taken or True and i < len(taken)); json.dump(plan, open(os.path.join(E.ROOT, 'instructor/predictions/2027/eng-plan.json'), 'w'), indent=0)
    print('bank', len(b), 'questions in', len(note), 'kinds; under ten:', [x for x in note if x[2] < 10]); print('chapters in the bank', dict(sorted(collections.Counter(E.CH[c] for u in b if u.q > 6 for c in u.ch).items())))
