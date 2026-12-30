#!/usr/bin/env python3
"""ledger_eng.py - after a full run of build_eng_units.py: what the English Packs and Banks quote now takes the place of their old rows in
instructor/ledgers/pack_used.csv (as pack.py does for the sciences). The rows of the two first English Packs (21 Dec 2026, other names)
stay: they are the record of what she was given then."""
import csv, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ledgers', '')
new = [r for r in list(csv.reader(open(R + 'incoming/pe-english-pack_used.csv')))[1:] if r[1].startswith('English')]
b = list(csv.reader(open(R + 'pack_used.csv'))); h, b = b[0], b[1:]; units = {r[1] for r in new}; assert len(units) == 21, len(units)
at = next(i for i, r in enumerate(b) if r[1] in units); keep = [r for r in b if r[1] not in units]; at -= sum(r[1] in units for r in b[:at]); out = keep[:at] + new + keep[at:]
with open(R + 'pack_used.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(h); w.writerows(out)
print(f'pack_used.csv: {len(b) - len(keep)} English rows -> {len(new)}; {len(out)} rows in all')
