#!/usr/bin/env python3
"""fcfix.py - forecast.py exactly as Kashvi gave it (MI-00 D17, order 37a part 1), with ONE date in its input put right.
What was wrong (second-helper check of the Physics list, 25 Dec 2026, checked again by the main session): forecast.py lets the year
2022 count only for the chapters the 2022 papers covered ("Term 2, half the syllabus"). It finds them from every paper dated 2022, and
the index dates the Term 1 sample paper of 2021-22 (T1-2022-SQP, Chapters 1, 2, 3, 4, 6, 7) as 2022 too. So these chapters got 2022 as
a year with no marks at all: Physics Chapters 1 to 7 came out 2.9 marks too low.
What is done: that one sample paper is dated 2021, the winter it was made for. It carries no marks in the count either way. The program
itself is not touched (forecast.py stays word for word), Chemistry and Maths have no 2022 paper and don't change by a hundredth.
Proof, marks of the units told for 2027 / the board's own: as given 14.7 15.6 19.4 13.1 7.1, mended 16.5 17.3 17.8 12.0 6.5, official
16 17 18 12 7. The control numbers of the order come from the program as given; its files stay in instructor/predictions/2027/as-given/.
    from fcfix import fc            the program as a module, with the right date
    python3 instructor/tools/fcfix.py physics chemistry maths       writes <subject>-topics.csv, <subject>-kinds.csv, proof.json"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE)


def dated(load):
    def f(s):
        P, T, K = load(s)
        for pid, p in P.items():
            if pid.startswith('T1-') and p['kind'] == 'SQP' and p['year'] == 2022:
                p['year'] = 2021
        return P, T, K
    return f


_av, sys.argv = sys.argv, ['forecast.py']                # forecast.py reads its options at import
import forecast as fc                                    # noqa: E402
sys.argv = _av
fc.IDX = os.path.join(ROOT, 'instructor', 'index'); fc.load = dated(fc.load)

if __name__ == '__main__':
    src = open(os.path.join(HERE, 'forecast.py'), encoding='utf-8').read(); gate = "if __name__ == '__main__':"; assert src.count(gate) == 1
    sys.argv[0] = 'forecast.py'; exec(compile(src.replace(gate, 'load = _dated(load)\n' + gate), 'forecast.py', 'exec'), {'__name__': '__main__', '_dated': dated})
