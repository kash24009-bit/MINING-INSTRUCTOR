#!/usr/bin/env python3
"""Append every row of a delivered paper's plan file to instructor/ledgers/served.csv (MI-03 §10), once.
Usage: python3 instructor/tools/mark_served.py <date> "<dir>/<paper name>"   (reads <paper name>.plan.csv)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from milib import ROOT, LEDGERS, read_csv, write_csv  # noqa: E402

date, base = sys.argv[1], sys.argv[2]
plan = read_csv(os.path.join(ROOT, base + '.plan.csv'))
name = os.path.basename(base)
led = os.path.join(LEDGERS, 'served.csv')
rows = read_csv(led)
have = {(r['paper'], r['uid']) for r in rows}
new = [{'date': date, 'paper': name, 'uid': p['uid'], 'label': p['label'], 'marks': p['marks'], 'her result': ''}
       for p in plan if (name, p['uid']) not in have]
write_csv(led, ['date', 'paper', 'uid', 'label', 'marks', 'her result'], rows + new)
print(f'served.csv: {len(new)} rows added for {name} ({len(rows) + len(new)} in all)')
