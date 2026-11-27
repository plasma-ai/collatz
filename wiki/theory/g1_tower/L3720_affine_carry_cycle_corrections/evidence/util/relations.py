"""Exact full-support arithmetic; all checks remain active under -O."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
import time

from arithmetic import orbit, mul, norm, require, solve_bareiss
from itertools import combinations_with_replacement
from math import factorial


def find(a, length, maximum):
    begun = time.monotonic()
    ys = [a**j * 2 ** (length - 1 - j) for j in range(length)]
    rows = []
    first = None
    for r in range(1, maximum + 1):
        seen = {}
        witnesses = []
        multiplicity = Counter()
        for inds in combinations_with_replacement(range(length), r):
            key = (sum(inds), sum((ys[j] for j in inds)))
            if key in seen:
                before = seen[key]
                if len(witnesses) < 8:
                    diff = Counter(inds)
                    diff.subtract(before)
                    coeffs = [diff[j] for j in range(length)]
                    require(
                        sum(coeffs) == sum((j * v for j, v in enumerate(coeffs))) == 0,
                        'sum(coeffs) == sum((j * v for j, v in enumerate(coeffs))) == 0',
                    )
                    require(
                        sum((y * v for y, v in zip(ys, coeffs))) == 0,
                        'sum((y * v for y, v in zip(ys, coeffs))) == 0',
                    )
                    witnesses.append(
                        {'left': list(before), 'right': list(inds), 'relation': coeffs}
                    )
            else:
                seen[key] = inds
            weight = factorial(r)
            for count in Counter(inds).values():
                weight //= factorial(count)
            multiplicity[key] += weight
        moment = sum((v * v for v in multiplicity.values()))
        free_moment = 0
        for inds in combinations_with_replacement(range(length), r):
            den = 1
            for count in Counter(inds).values():
                den *= factorial(count)
            free_moment += (factorial(r) // den) ** 2
        rows.append(
            {
                'r': r,
                'unique_sums': len(seen),
                'moment': moment,
                'free_character_moment': free_moment,
                'excess': moment - free_moment,
                'witnesses': witnesses,
            }
        )
        if witnesses:
            first = r
            break
    return {
        'a': a,
        'length': length,
        'first_order': first,
        'tested_through': rows[-1]['r'],
        'rows': rows,
        'seconds': time.monotonic() - begun,
    }
