#!/usr/bin/env python3
"""ledger_eng.py - puts the English rows of instructor/ledgers/incoming/ in the place of their old rows in the main ledgers (as pack.py
does for the sciences): after a full run of build_eng_units.py what the Packs and Banks quote (pack_used.csv), after build_eng_2027.py
ledger the questions of the 2027 bank and the prediction papers (served.csv) and their pictures (figures.csv). The pack_used rows of the
two first English Packs (21 Dec 2026, other names) stay: they are the record of what she was given then."""
import csv, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ledgers', '')

def swap(ledger, incoming, mine, check=lambda new: None):
    """mine(row): does this row belong to the English part; the new rows come in at the place of the first old one"""
    new = [r for r in list(csv.reader(open(R + 'incoming/' + incoming)))[1:] if mine(r)]; check(new)
    b = list(csv.reader(open(R + ledger))); h, b = b[0], b[1:]; at = next((i for i, r in enumerate(b) if mine(r)), len(b)); keep = [r for r in b if not mine(r)]; out = keep[:at] + new + keep[at:]
    end = '\r\n' if open(R + ledger, 'rb').readline().endswith(b'\r\n') else '\n'      # each ledger keeps its own line ends
    with open(R + ledger, 'w', newline='') as f: w = csv.writer(f, lineterminator=end); w.writerow(h); w.writerows(out)
    print(f'{ledger}: {len(b) - len(keep)} English rows -> {len(new)}; {len(out)} rows in all')

if __name__ == '__main__':
    units = {r[1] for r in list(csv.reader(open(R + 'incoming/pe-english-pack_used.csv')))[1:] if r[1].startswith('English')}; assert len(units) == 21, len(units)
    swap('pack_used.csv', 'pe-english-pack_used.csv', lambda r: r[1] in units)
    swap('served.csv', 'pe-english-served.csv', lambda r: r[1] == 'bank 2027 English' or r[1].startswith('Prediction paper English'))
    swap('figures.csv', 'pe-english-figures.csv', lambda r: r[0].startswith('ENG-'))
