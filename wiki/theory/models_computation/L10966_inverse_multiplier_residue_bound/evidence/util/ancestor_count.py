"""Exact valuation-word census, without a floating point shrinking predicate."""
from math import comb
from fractions import Fraction
from pathlib import Path
import json

def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
OUTDIR = Path(__file__).resolve().parents[1] / 'output'
OUTDIR.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def words(length, budget, prefix=()):
    if length == 0:
        yield prefix
        return
    for a in range(1, budget - length + 2):
        yield from words(length - 1, budget - a, prefix + (a,))
data = []
for j in range(2, 11):
    for s in (1, 2, 3):
        q = 3 ** j
        cap = q.bit_length() - 1 - s
        classes, number = (set(), 0)
        for aa in words(j, cap):
            A, B = (0, 0)
            for i, a in enumerate(aa):
                B = (1 << a) * B + 3 ** i
                A += a
            require(1 << A + s < q, '1 << A + s < q')
            r = B * pow(1 << A, -1, q) % q
            require(r % 3, 'r % 3')
            y = r + (q if r % 2 == 0 else 0) + 2 * q
            for a in aa:
                z = (1 << a) * y - 1
                require(z % 3 == 0, 'z % 3 == 0')
                x = z // 3
                require(x > 1 and x % 2 and (3 * x + 1 == (1 << a) * y), 'x > 1 and x % 2 and (3 * x + 1 == (1 << a) * y)')
                y = x
            classes.add(r)
            number += 1
        require(number == (comb(cap, j) if cap >= j else 0), 'number == (comb(cap, j) if cap >= j else 0)')
        size = 2 * 3 ** (j - 1)
        require(len(classes) <= number, 'len(classes) <= number')
        data.append({'depth': j, 's': s, 'valuation_cap': cap, 'words': number, 'classes': len(classes), 'fraction': str(Fraction(len(classes), size)), 'first_moment': str(Fraction(number, size))})
(OUTDIR / 'ancestor_count.json').write_text(json.dumps({'scope': 'Multiplier at most 2^-s; final inverse vertex may be divisible by three; not binary-length equivalence', 'rows': data}, indent=2) + '\n')
print(json.dumps(data, indent=2))


expected = json.loads((ASSETS / 'multiplier_counts.json').read_text())
require(data == expected, 'exact word and distinct-class counts')
