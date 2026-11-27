"""Small exact first tests for the repaired ladder and Pascal bank."""

from checks import require
import json
from fractions import Fraction as F
from math import comb


def beta(h, m, d):
    out = [0] * (h + 1)
    for i in range(d + 1):
        out[h + 1 - m - d + i] = (-1) ** i * comb(d, i)
    return out


count = 0
for h in range(1, 18):
    for d in range(1, h + 1):
        for m in range(1, h + 2 - d):
            target = beta(h, m, d)
            got = [0] * (h + 1)
            for j in range(m):
                for i, z in enumerate(beta(h, 1, d + j)):
                    got[i] += comb(m - 1, j) * z
            require('bank_identities: got == target', got == target)
            count += 1
print(json.dumps(dict(test='Bernstein_diagonal_positive_identity', cases=count)))
for a, b in ((9, 8), (243, 128), (2187, 2048), (3, 2), (5, 2)):
    ratio = F(4 * a * a, b**3)
    for K in (10, 30, 80):
        h = 2 * K
        mass = sum(((h + 1 - d) * (1 + 2 ** (d - 1)) for d in range(2, h + 1)))
        require(
            'bank_identities: mass <= h * (h + 2 ** h - 3)', mass <= h * (h + 2**h - 3)
        )
    print(
        json.dumps(
            dict(
                test='all_order_representation_rate',
                a=a,
                b=b,
                geometric_factor=str(ratio),
                decays=ratio < 1,
            )
        )
    )
for a, b in ((9, 8), (243, 128), (2187, 2048)):
    r = F(a, b)
    for delta in (F(1, 10), F(1, 100), F(1, 1000)):
        alphabet = delta < F(a - b, a + b)
        m = 0
        if alphabet:
            while delta * (r ** (m + 1) + 1) < r - 1:
                m += 1
        if m >= 2:
            bound = F(b**m - 1, 1) / r ** (m + 1)
        else:
            bound = None
        print(
            json.dumps(
                dict(
                    test='finite_width_ladder',
                    a=a,
                    b=b,
                    delta=str(delta),
                    two_letter_range=alphabet,
                    maximum_pair_length=m,
                    source_lower_bound=str(bound) if bound else None,
                )
            )
        )
