"""p1_same.py - unreserved questions that print the same question as a reserved one from another paper (lane P1, 25 Dec 2026).
The reserve lists papers, so a question the board printed again elsewhere stays quotable and would show a mock's question early.
same(C) -> {free family: reserved family}. Two questions are the same when their maths reads the same: instruction words, part letters and
punctuation dropped, every number, letter and maths sign kept (and the options, for an MCQ against an MCQ)."""
import collections, difflib, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
WORDS = r"\b(find|solve|the|following|differential|equation|equations|general|particular|solution|of|given|that|by|when|where|is|are|for|a|an|and|if|then|value|show|prove|obtain|write|in|to|with|hence|using|its|which|at|or|it|also|determine|verify|above|function|functions)\b"


EXTRA = {'2024-65B-Q37-ii': '2024-6541-Q37-ii'}   # the VI paper's copy of a reserved case part, one letter changed (compared by code, 25 Dec)


def body(r):
    t = re.sub(r'^\s*(or\s*:?\s*)?(\((?:[a-e]|i{1,3}|iv|v)\)\s*)*', '', r['stem'].lower())
    return re.sub(r'[^a-z0-9+\-*/^=<>|]+', '', re.sub(WORDS, ' ', t).replace('lambda', 'λ').replace('λ', 'k'))


def opts(r):
    return tuple(sorted(re.sub(r'[^a-z0-9+\-*/^=<>]+', '', re.sub(r'^\s*\(?[a-d]\)', '', o.strip().lower())) for o in re.split(r'\s*\|\s*(?=[A-Da-d]\))', r['options'] or '') if o.strip()))


def same(C, near=0.0):
    v = C.v
    res = [f for f in C.fams if C.reserved(f)]
    out = {f: g for f, g in EXTRA.items() if f in C.fams and g in res}
    B = [(f, {(body(x), opts(x)) for x in C.copies(f)}) for f in res]
    for f in C.fams:
        if C.reserved(f):
            continue
        for b, o in {(body(x), opts(x)) for x in C.copies(f)}:
            if len(b) < 9:
                continue
            for g, bs in B:
                if any(b == b2 and (o == o2 or not (o and o2) or len(b) > 16) for b2, o2 in bs) or near and any(difflib.SequenceMatcher(None, b, b2).ratio() >= near for b2, o2 in bs):
                    out.setdefault(f, g)
    return out


if __name__ == '__main__':
    import pack
    near = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    for ch in sys.argv[1].split(','):
        C = pack.Chapter('MAT', ch)
        s = same(C, near)
        set1 = lambda f: any(re.fullmatch(r'65/\d/1', c['paper_code']) and c['exam'] == 'MAIN' for c in C.copies(f))
        print(ch, 'same question as a reserved one:', len(s), '| the reserved one stands in a set 1:', sum(set1(g) for g in s.values()))
        for f, g in s.items():
            print('   ', f, '=', g, '(set 1)' if set1(g) else '')
