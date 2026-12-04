"""Test whether repeated-word rigidity survives replacing words by total exponent."""
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
examples, above_cut = ({}, {})
for n in range(3, 16384, 2):
    v, aa, vv = (n, [], [n])
    for _ in range(32):
        t = 3 * v + 1
        a = (t & -t).bit_length() - 1
        v = t >> a
        aa.append(a)
        vv.append(v)
    for r in range(2, 17):
        A = sum(aa[:r])
        if A == sum(aa[r:2 * r]) and 2 ** A > 3 ** r and (aa[:r] != aa[r:2 * r]) and (n <= 2 ** (A + 1)):

            def C(word):
                c, a = (0, 0)
                for x in word:
                    c = 3 * c + 2 ** a
                    a += x
                return c
            C0, C1 = (C(aa[:r]), C(aa[r:2 * r]))
            require(C0 != C1, 'failed check at source line 27')
            require(2 ** A * (vv[r] - vv[2 * r]) == 3 ** r * (n - vv[r]) + C0 - C1, 'failed check at source line 28')
            row = dict(source=n, r=r, A=A, word0=aa[:r], word1=aa[r:2 * r], C0=C0, C1=C1, path=vv[:2 * r + 1], repeated_word_lower_bound=2 ** (A + 1))
            examples.setdefault(r, row)
            if min(vv[:2 * r + 1]) >= 1025 and n % 3:
                above_cut.setdefault(r, row)
require(examples, 'failed check at source line 35')
rows = [examples[r] for r in sorted(examples)]
(BASE / 'equal_slope.json').write_text(json.dumps(dict(first=rows, above_cut=list(above_cut.values())), indent=2))
print('Equal-slope counterexamples:', len(rows), 'first:', rows[0], flush=True)
require(above_cut, 'failed check at source line 40')
print('Above-cut witnesses:', len(above_cut), 'first:', next(iter(above_cut.values())), flush=True)
