from __future__ import annotations

from array import array
from fractions import Fraction
from itertools import combinations
from math import comb


def word_atoms():
    emax, omax = (18, 12)
    prior = [array('Q', [1]) for _ in range(emax + 1)]
    rows = []
    for o in range(1, omax + 1):
        m = 3**o
        inv2 = pow(2, -1, m)
        current = []
        for e in range(emax + 1):
            a = array('Q', [0]) * m
            if e:
                for r, count in enumerate(current[e - 1]):
                    a[r * inv2 % m] += count
            for r, count in enumerate(prior[e]):
                a[(1 + 3 * r) * inv2 % m] += count
            if not sum(a) == comb(e + o, o):
                raise ValueError('sum(a) == comb(e + o, o)')
            if o <= 4 and e <= 4:
                brute = array('Q', [0]) * m
                for locs in combinations(range(1, e + o + 1), o):
                    r = (
                        sum(
                            (
                                3**i * pow(pow(2, j, m), -1, m)
                                for i, j in enumerate(locs)
                            )
                        )
                        % m
                    )
                    brute[r] += 1
                if not a == brute:
                    raise ValueError('a == brute')
            if e in {0, o, 2 * o, 18}:
                peak = max(a)
                average = Fraction(comb(e + o, o), m)
                rows.append(
                    dict(
                        e=e,
                        o=o,
                        modulus=m,
                        total=comb(e + o, o),
                        max_atom=peak,
                        first_max_root=a.index(peak),
                        occupied=sum(bool(x) for x in a),
                        avg=str(average),
                        ratio=str(Fraction(peak, 1) / average),
                        max_over_one_plus_average=str(
                            Fraction(peak, 1) / (1 + average)
                        ),
                    )
                )
            current.append(a)
        prior = current
    return rows
