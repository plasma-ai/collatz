"""Literal equal-unit counterexample to lower-height uniqueness."""
from obligations import require
from itertools import product
from pathlib import Path
import json
from source import literal, uod_word, val
from top_coefficients import oriented, desc
src = literal(uod_word(4)[0])
hs = src['h']
J = min(hs) + 22
a = src['byh'][J][0]
found = None
for b, c, bp, cp in product(src['byh'][J - 6], src['byh'][J - 8], src['byh'][J - 6], src['byh'][J - 9]):
    if b == bp:
        continue
    c1, z1 = oriented(src, (a, b, c), a)
    c2, z2 = oriented(src, (a, bp, cp), a)
    require(c1[a] == c2[a] == 64, 'exact obligation: c1[a] == c2[a] == 64')
    if not z1 or not z2:
        continue
    if (val(z1, 2), val(z1, 3), z1 > 0) != (val(z2, 2), val(z2, 3), z2 > 0):
        continue
    found = dict(seed=4, J=J, first=desc(src, c1, z1), second=desc(src, c2, z2), common_labels=sorted(set(c1) & set(c2)))
    require(found['common_labels'] == [a], "exact obligation: found['common_labels'] == [a]")
    break
require(found, 'exact obligation: found')
(Path(__file__).resolve().parents[1] / 'output' / 'height_witness.json').write_text(json.dumps(found, indent=2))
print(json.dumps(found))
