"""Exact endpoint repairs after the interior-switch sum obstruction.

All positive-word pairs at the specified endpoint clocks are enumerated.
The intervening binary switches stay implicit via a necessary exact gcd
and interval test, followed by meet-in-the-middle only when needed.
"""
from functools import reduce
from math import gcd
import json

from residue_switches import (BASE_A, BASE_B, HERE, halves, need, numerator,
                             all_solutions)
from transport_search import pairs


def ceildiv(a, b):
    return -(-a // b)


def affine_filter(U, lo_delta, hi_delta, g, q):
    # q*m lies in the actual numerator interval and is congruent to U mod g.
    h = gcd(q, g)
    if U % h:
        return []
    mod = g // h
    residue = ((U // h) * pow(q // h, -1, mod)) % mod if mod > 1 else 0
    lo = ceildiv(U + lo_delta, q)
    hi = (U + hi_delta) // q
    first = residue + ceildiv(lo - residue, mod) * mod
    return list(range(first, hi + 1, mod))


def run(data):
    original_flags = set(data['source_flags'])
    a, b, _ = halves(0, original_flags)
    X, Y = 1 << 517, 3**326
    U0 = numerator(a) + 2 * X
    q = data['unit_residuals'][0]
    vectors = data['vectors']
    # Prove the complete interior finite obstruction by a necessary arithmetic
    # condition, independently of the exhaustive residue-path computation.
    g_all = reduce(gcd, (abs(u) for u, _ in vectors))
    all_ms = affine_filter(U0, sum(min(0, u) for u, _ in vectors),
                           sum(max(0, u) for u, _ in vectors), g_all, q)
    # Exclude the last switch: its whole final 14-letter group is now variable.
    middle = vectors[:23]
    g = reduce(gcd, (abs(u) for u, _ in middle))
    lo_delta = sum(min(0, u) for u, _ in middle)
    hi_delta = sum(max(0, u) for u, _ in middle)
    bases = pairs(6, 13, 2, True)
    tails_small = pairs(6, 9, 2, False)
    tails = pairs(14, 22, 2, False)
    need(len(tails_small) == 1, 'the final three N pieces alone admit no repair')
    survivors = []
    ordinary_unsigned = 0
    for bi, base in enumerate(bases):
        start_delta = 3**320 * (base['numerator'] - numerator(BASE_A))
        for ti, tail in enumerate(tails):
            end_delta = (1 << 495) * (tail['numerator'] - numerator(a[-14:]))
            U = U0 + start_delta + end_delta
            ms = affine_filter(U, lo_delta, hi_delta, g, q)
            if not ms:
                continue
            # A necessary terminal/prefix congruence alone is not accepted as
            # an actual word. Check the entire remaining binary support.
            count, masks = all_solutions(middle, (q, 1), (-U, 0))
            ordinary_unsigned += count
            survivors.append(dict(base_index=bi, tail_index=ti, multipliers=ms,
                                  unsigned_count=count, masks=masks))
    out = dict(interior_gcd=g_all, interior_integer_candidates=all_ms,
        terminal_only_small_pairs=len(tails_small),
        bases=len(bases), tails=len(tails), endpoint_pairs=len(bases) * len(tails),
        total_distinct_words=len(bases) * len(tails) * (1 << 23),
        middle_gcd=g, middle_switches=23,
        gcd_interval_survivors=len(survivors), survivors=survivors,
        unit_unsigned_count=ordinary_unsigned,
        base_pairs=bases, terminal_pairs=tails)
    (HERE / 'terminal_repair.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ['base_pairs', 'terminal_pairs', 'survivors']}, indent=2))

    return out
