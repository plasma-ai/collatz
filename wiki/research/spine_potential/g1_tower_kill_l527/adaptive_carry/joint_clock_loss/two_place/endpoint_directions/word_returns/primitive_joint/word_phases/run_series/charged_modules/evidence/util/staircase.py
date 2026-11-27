"""Normalized full-prefix Hankel margins on p-phase staircase run words.

r_l = d + floor(l/p): plateaus of length p, unit steps. p=1 is the ladder.
Every coefficient, the full content and the exact source-class fixed divisor
are paid (normalized_hankel.test). Finite diagnostic only.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json, sys
from normalized_hankel import test

def main():
    out = []
    for d in (3,):
        for p in (1, 2, 3, 4, 6, 8):
            runs = [d + l // p for l in range(80)]
            for n in (4, 8, 12, 16):
                row = test(runs, n, True)
                row.update(p=p, d=d, n=n)
                if not row.get('identically_zero'):
                    row['total'] = round(row['margin_per_degree'] * row['degree'], 3)
                out.append(row)
                print(row, flush=True)
                (OUT / 'staircase.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
