#!/usr/bin/env python3
"""pack_ideas.py - what a chapter's rules file does, question by question (LESSONS L-43: after a rules change read every idea's
questions once by eye; a word match is not a verdict).

  python3 instructor/tools/pack_ideas.py MAT 03 --codes    before the rules exist: every question by syllabus topic and pattern code
  python3 instructor/tools/pack_ideas.py MAT 03            after: every idea in NCERT order with each question under it
  python3 instructor/tools/pack_ideas.py MAT 03 --short    after: only the ideas with their counts

A question reserved for a mock or held for a prediction paper is never shown (MI-00 D17, D18): only its pattern code and the rule that
placed it, so nothing of those papers reaches a chat or a command's output."""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import label, fmt, kind
import pack


def why(C, f):
    """the number of the rule (from 1) that places a question, and the rule's own words"""
    v, r = C.v, C.v.by[f]
    text, c = r['stem'] + ' ' + r['options'], C.v.code_of(C.v.by[f])
    for n, ru in enumerate(C.rules, 1):
        if ru['keywords'].startswith('uid:') and re.fullmatch(ru['keywords'][4:], f):
            return n, ru['keywords']
    for n, ru in enumerate(C.rules, 1):
        if ru['keywords'].startswith('code:'):
            cre, _, kre = ru['keywords'][5:].partition(' ')
            if c and re.fullmatch(cre, c) and (not kre or re.search(kre, text, re.I)):
                return n, ru['keywords']
    for n, ru in enumerate(C.rules, 1):
        if ru['topic_id'] == r['topic_id'] and not ru['keywords'].startswith(('code:', 'uid:')) and re.search(ru['keywords'], text, re.I):
            return n, ru['keywords']
    return 0, 'no rule'


def line(C, f, secret, n=330):
    v, r, s = C.v, C.v.by[f], C.show(f)
    c = v.code_of(r) or 'no code'
    if f in secret:
        return f"  - (reserved or held) {c} · {r['q_type']} · {r['topic_id']} · rule {why(C, f)[0]}"
    t = ' '.join((s['stem'] or r['stem']).split()) + (' — ' + ' '.join(s['options'].split()) if s['options'] else '')
    st, _ = v.scheme(s)
    tail = '' if len(t) > 60 else ' ‖ scheme: ' + ' / '.join(x['step_text'] for x in st)[:200]
    return (f"  - {label(s)} [{fmt(v.marks(s) or v.marks(r))}] {r['q_type']} · {c} · {r['topic_id']} · rule {why(C, f)[0]}"
            + (' · DELETED' if v.deleted(r) else '') + (' · FIGURE' if s['has_figure'] == 'y' else '') + (' · CASE' if r['case_id'] else '')
            + (' · VI only' if not C.regular(f) and any(kind(x) == 'VI' for x in C.copies(f)) else '') + f": {t[:n]}{'…' if len(t) > n else ''}{tail}")


def main():
    sub, ch = sys.argv[1], sys.argv[2]
    C = pack.Chapter(sub, ch); v = C.v
    secret = {f for f in C.fams if C.reserved(f)}               # pack.py counts the held ones with the reserved
    print(f"{sub} Ch {ch} {C.name}: {len(C.fams)} questions (each once), {sum(f in secret for f in C.fams)} reserved or held, {len(C.rules)} rules")
    if '--codes' in sys.argv:
        g = collections.defaultdict(list)
        for f in C.fams:
            g[(v.by[f]['topic_id'], v.code_of(v.by[f]) or '-')].append(f)
        for (t, c), fs in sorted(g.items()):
            print(f"\n## {t} {v.syl.get(t, {}).get('topic', '')[:90]} · {c} {v.reg.get(c, {}).get('name', '')} ({len(fs)})")
            for f in fs:
                print(line(C, f, secret))
        return
    ideas = collections.defaultdict(list)
    for f in C.fams:
        (sno, sname), iname, _ = C.idea_of(f)
        ideas[iname].append((sno, sname, f))
    def place(k):
        cnt = collections.Counter((s, n) for s, n, _ in ideas[k]); (s, n), _ = max(cnt.items(), key=lambda x: (x[1], x[0]))
        return s, n
    order = sorted(ideas, key=lambda k: (pack.sec_key(place(k)[0]) if place(k)[0] != '?' else [99], C.order.get(k, 10**6), -len(ideas[k])))
    for i, k in enumerate(order, 1):
        fs = [f for _, _, f in ideas[k]]
        secs = collections.Counter(s for s, _, _ in ideas[k])
        reg = [f for f in fs if C.regular(f) and not v.deleted(v.by[f])]
        print(f"\n## {i}. §{place(k)[0]} {place(k)[1]} · {k} · {len(fs)} questions, {len(reg)} asked in regular papers, sections {dict(secs)}")
        if '--short' in sys.argv:
            continue
        for f in sorted(fs, key=lambda f: (v.code_of(v.by[f]) or '', f)):
            print(line(C, f, secret))


if __name__ == '__main__':
    main()
