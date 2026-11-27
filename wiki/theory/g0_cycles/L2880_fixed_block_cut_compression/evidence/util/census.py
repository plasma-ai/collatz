"""Secondary census: complete small positive cells, stopping at a nonradical pass."""

from __future__ import annotations

import itertools
import math
from collections import Counter

from checking import require
from construction import deflated_all
from search import WordCuts
from sign_cut import data
from sympy import factorint


def words(a, k):
    for seams in itertools.combinations(range(1, a), k - 1):
        endpoints = (0,) + seams + (a,)
        w = tuple(y - x for x, y in zip(endpoints, endpoints[1:]))
        if all(w <= w[i:] + w[:i] for i in range(1, k)):
            yield w


def run():
    rows = []
    stop = None
    for a in range(3, 22):
        for k in range(1, a + 1):
            delta = (1 << a) - 3**k
            if delta <= 0:
                break
            factors = {int(p): e for p, e in factorint(delta).items()}
            oddrad = math.prod(p for p, e in factors.items() if e % 2)
            counts = Counter()
            witnesses = []
            for w in words(a, k):
                rho = data(w)[2]
                saturated = rho % oddrad == 0
                integral = rho % delta == 0
                counts['necklaces'] += 1
                if integral:
                    counts['integral'] += 1
                    require(
                        WordCuts(w).first_failure() is None,
                        'WordCuts(w).first_failure() is None',
                    )
                    continue
                category = 'oddrad_saturated' if saturated else 'not_oddrad_saturated'
                counts[category] += 1
                fail = WordCuts(w).first_failure()
                if fail is None:
                    counts[category + '_passes'] += 1
                    if k >= 5 and not saturated:
                        repaired = deflated_all(w)
                        witnesses.append(
                            {
                                'word': w,
                                'rho': rho,
                                'delta': delta,
                                'deflated_pass': all(r['pass'] for r in repaired),
                            }
                        )
            row = {
                'K': k,
                'A': a,
                'delta': delta,
                'factors': factors,
                'rad_odd': oddrad,
                'counts': dict(counts),
                'nonradical_passing_witnesses': witnesses,
            }
            rows.append(row)
            if witnesses:
                stop = row
                break
        if stop:
            break
    return {
        'scope': "Positive-exponent necklaces, all positive cells in lexicographic (A,K) order starting A=3, max A=21. Complete each cell; stop after first cell with K>=5 containing a nonintegral, non-odd-radical-saturated word passing every original chord. This tests a strict characterization, not an undefined probabilistic threshold.",
        'cells': rows,
        'stop': stop,
    }
