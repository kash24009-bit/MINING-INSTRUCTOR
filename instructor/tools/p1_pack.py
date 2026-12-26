"""p1_pack.py <chapter>  -  the shared pack.py with seven small mends (lane P1, 26 Dec 2026), until lane ONE has them in pack.py itself:
  1. a model question never carries a printed slip ("(sic ...)" in its stem or scheme) while a clean one is usable;
  2. a miner's note with brackets inside brackets ("(sic; ((sin (x/2))/(x/2))^2 ...)") is marked as a note too;
  3. "(the scheme marks Q38 as 2 + 2 ...)" is a note as well;
  4. a part of a case question is the model only when no question that stands alone is usable;
  5. the kind the board asks most comes before the newest year: the model is the idea's plain form, a reversed one stays a twist; the example of a
     twist follows 4 and 5 too;
  6. notes files are read together: <SUB>-pack-notes.csv and <SUB>-pack-notes-<lane>.csv, so two lanes of one subject never write one file;
  7. a part's lead-in is printed with a shortened model question too.
Each mend is a text swap that stops with an error when pack.py no longer holds the old text, so an adopted mend is noticed."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(os.path.join(HERE, 'pack.py'), encoding='utf-8').read()


def swap(old, new):
    global src
    if new in src:
        return
    assert src.count(old) == 1, f'pack.py changed: {src.count(old)} x {old[:80]}'
    src = src.replace(old, new)


swap(r"NOTE_RE = re.compile(r'\((?:[^()]|\([^()]*\))*\)')",
     "_IN = r'[^()]'\nfor _ in range(4):                    # brackets inside brackets, four deep\n    _IN = rf'(?:[^()]|\\((?:{_IN})*\\))'\nNOTE_RE = re.compile(rf'\\((?:{_IN})*\\)')")
swap(r"the scheme (?:prints|writes)\b", r"the scheme (?:prints|writes|marks)\b")
swap("C.show(f)['stem'].lstrip().startswith('...'), C.worth(f) < 1,",
     "C.show(f)['stem'].lstrip().startswith('...'), C.worth(f) < 1, slip(f), bool(v.by[f]['case_id']),")
swap("C.worth(f) != usual, -int(C.show(f)['year']),\n            -C.worth(f), v.scheme(C.show(f))[1] != 'own', -often[v.code_of(v.by[f])]))",
     "C.worth(f) != usual, -often[v.code_of(v.by[f])], -int(C.show(f)['year']),\n            -C.worth(f), v.scheme(C.show(f))[1] != 'own'))")
swap("    def models(fs):\n", "    def slip(f):\n        \"\"\"a printed slip in the question or its scheme: no model for her\"\"\"\n"
     "        return '(sic' in C.show(f)['stem'] or any('(sic' in s['step_text'] for s in v.scheme(C.show(f))[0])\n\n    def models(fs):\n")

swap("return sorted((f for f in fs if usable(f)), key=lambda f: (v.marks(C.show(f)) or 9, -int(C.show(f)['year'])))",
     "often = collections.Counter(v.code_of(v.by[f]) for f in fs)\n        return sorted((f for f in fs if usable(f)), key=lambda f: (bool(v.by[f]['case_id']), v.marks(C.show(f)) or 9, "
     "-often[v.code_of(v.by[f])], -int(C.show(f)['year'])))")
swap("for r in read_csv(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes.csv')) if r['kind'] == 'lead' and r['key'] in v.by}",
     "for p in sorted(glob.glob(os.path.join(ROOT, f'instructor/packs/{sub}-pack-notes*.csv'))) for r in read_csv(p) if r['kind'] == 'lead' and r['key'] in v.by}")
swap("import sys, os, re, csv, collections, datetime\n", "import sys, os, re, csv, glob, collections, datetime\n")
swap("if full and r['instance_id'] in C.lead:", "if (full or n > 100) and r['instance_id'] in C.lead:")

if __name__ == '__main__':
    g = {'__name__': 'pack_p1', '__file__': os.path.join(HERE, 'pack.py')}
    exec(compile(src, 'pack.py (p1)', 'exec'), g)
    sys.exit(0 if g['main']('MAT', sys.argv[1]) else 1)
