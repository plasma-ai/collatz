"""Regenerate the complete declared clearing input for the optional GMP scan.

The retained two-row witness replaces this discovery search for acceptance.
Run this file from any directory; products go to ignored evidence/output/.
"""

from pathlib import Path

from literal_inverse import lit

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
n = 59718906902231428199135911
hs, D = lit.complete_history(n)
end = next(z['t'] for z in hs if z['x'] < n)
rows = []
for i in range(n.bit_length(), end):
    z = {k: hs[i][k] for k in ('n', 'N', 'X', 's', 'C', 'floor')}
    for off in range(i + 1):
        for q, r in lit.partial_rows(z, off).items():
            if q:
                rows.append(
                    (
                        q,
                        i,
                        off,
                        z['s'],
                        2 ** (i + r['k']) * r['p'],
                        3 ** z['s'],
                        2**i * z['X'],
                    )
                )
rows.sort()
with (OUT / 'replacement_input.txt').open('w') as f:
    f.write(f'{n} 71 {hs[71]["s"]} {hs[71]["x"]} {len(rows)}\n')
    for row in rows:
        f.write(' '.join(map(str, row)) + '\n')
lit.need(len(rows) == 179913, 'complete declared clearing domain')
print('Complete input', len(rows), 'endpoints', n.bit_length(), end - 1, flush=True)
