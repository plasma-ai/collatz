"""Exact norm-one Pell power tests on eight retained bases and two odd primes."""

from __future__ import annotations

import json
from pathlib import Path

from checks import check


def v2(n: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    check(n, 'n')
    return (n & -n).bit_length() - 1


rows = []
tests = 0
for D, a, b in (
    (2, 3, 2),
    (5, 9, 4),
    (6, 5, 2),
    (8, 3, 1),
    (14, 15, 4),
    (20, 9, 2),
    (26, 51, 10),
    (35, 6, 1),
):
    check(a * a - D * b * b == 1, 'a * a - D * b * b == 1')
    an, bn = (1, 0)
    seen = {3: set(), 5: set()}
    for n in range(1, 257):
        an, bn = (a * an + D * b * bn, b * an + a * bn)
        check(an * an - D * bn * bn == 1, 'an * an - D * bn * bn == 1')
        for p in (3, 5):
            check(
                (an % p == 0) == (a % p == 0 and n % 2 == 1),
                '(an % p == 0) == (a % p == 0 and n % 2 == 1)',
            )
            if an % p == 0 and an % 2:
                E = v2(D * bn * bn)
                check(v2(D * b * b) == E, 'E == v2(D * b * b)')
                seen[p].add(E)
            tests += 1
    rows.append(
        {
            'D': D,
            'a': a,
            'b': b,
            'positive_norm_one_E_by_q': {
                str(p): sorted(vals) for p, vals in seen.items()
            },
        }
    )
out = {'checked_coordinate_prime_conditions': tests, 'units': rows}
check(tests == 4096, 'Complete Pell-base, power and prime domain')
(Path(__file__).resolve().parents[1] / 'output' / 'pell_powers.json').write_text(
    json.dumps(out, indent=2) + '\n'
)
print(json.dumps(out, indent=2))
