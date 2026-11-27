"""Finite strict-slope inverse supplier, retaining offsets and guards."""
from paths import OUT, ASSETS
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
E = int(sys.argv[1]) if len(sys.argv) > 1 else 9
start = time.monotonic()
B = (3 ** E - 1).bit_length() - 1
rows = []
nodes = 0

def visit(a, b, c, word):
    global nodes
    nodes += 1
    if b + (E - a) > B:
        return
    if 1 << b < 3 ** a:
        residue = -c * pow(1 << b, -1, 3 ** a) % 3 ** a
        rows.append(dict(e=a, b=b, c=c, word=word, residue=residue, threshold=str(F(c, 3 ** a - (1 << b)))))
        return
    if a < E:
        visit(a + 1, b + 1, 2 * c - 3 ** a, word + 'V')
        visit(a + 1, b + 2, 4 * c, word + 'U')
    if b + 2 <= B:
        visit(a, b + 2, 4 * c + 2 * 3 ** a, word + 'P')
visit(0, 0, 0, '')
modulus = 3 ** E
period = 2 * 3 ** max(0, E - 3)
covered = []
missing = []
for h in range(1, period, 2):
    nmod = (pow(64, pow(2, h - 1, 3 ** max(0, E - 2)), modulus) - 3) % modulus
    hits = [row for row in rows if nmod % 3 ** row['e'] == row['residue']]
    if hits:
        chosen = min(hits, key=lambda row: F(row['threshold']))
        covered.append(dict(h=h, nmod=nmod, certificate=chosen))
    else:
        missing.append(h)
out = dict(E=E, binary_cap=B, nodes=nodes, heads=rows, period=period, covered=covered, missing=missing, seconds=time.monotonic() - start)
(OUT / f'inverse_price.{E}.json').write_text(json.dumps(out, indent=1))
print(json.dumps(dict(E=E, nodes=nodes, heads=len(rows), period=period, covered=len(covered), missing=len(missing), first_missing=missing[:20], seconds=out['seconds'])))
