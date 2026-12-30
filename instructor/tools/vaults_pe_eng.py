#!/usr/bin/env python3
"""vaults_pe_eng.py - load the newest PE (048) and English (301) vaults, read only, into work/vaults/PHE and work/vaults/ENG.
tools/mi.py knows only Physics, Maths and Chemistry; this uses its own mirror, sha256 check and unpacking for the other two.
usage: python3 instructor/tools/vaults_pe_eng.py            then in code: import vaults_pe_eng; from milib import Vault; Vault('PHE')"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'instructor', 'tools')]
import mi  # noqa: E402
mi.SUBJECTS.setdefault('PHE', ('phe-instructions', 'PHE-VAULT', 'Physical Education (048)', 2))
mi.SUBJECTS.setdefault('ENG', ('ENGLISH-CORE-MINING-INSTRUCTONS-', 'ENG-VAULT', 'English Core (301)', 2))

if __name__ == '__main__':
    for sub in ('PHE', 'ENG'):
        m = mi.mirror(sub)
        best = mi.newest_vault(sub, m)
        if not best:
            raise SystemExit(f'{sub}: no vault found')
        (batch, stamp, rows), ref, path = best
        v, state = mi.unpack(sub, m, ref, path)
        n = len(mi.load_table(sub, 'l1/INSTANCES.csv')); s = len(mi.load_table(sub, 'l1/STEP-AWARDS.csv'))
        print(f"{sub} {mi.SUBJECTS[sub][2]}: {os.path.basename(path)} on {ref}; {n} question rows, {s} scheme lines; sha256 of every file checked")
