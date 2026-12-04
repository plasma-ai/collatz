"""Reallocate one generator into the prefix; test both free endpoints exactly.

An indexed residue interval eliminates the endpoint product without walking
all 2,910,075 endpoint pairs or the 22 intervening binary choices.
"""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from functools import reduce
from math import gcd
import json

from residue_switches import HERE, halves, need, numerator, all_solutions
from terminal_repair import affine_filter, ceildiv
from transport_search import pairs


def run(data):
    a, _, _ = halves(0, set(data['source_flags']))
    q = data['unit_residuals'][0]
    U0 = numerator(a) + 2 * (1 << 517)
    middle = data['vectors'][1:23]
    g = reduce(gcd, (abs(u) for u, _ in middle))
    low = sum(min(0, u) for u, _ in middle)
    high = sum(max(0, u) for u, _ in middle)
    bases, tails = pairs(12, 23, 2, True), pairs(14, 22, 2, False)
    starts = [3**314 * (b['numerator'] - numerator(a[:12])) for b in bases]
    ends = [(1 << 495) * (t['numerator'] - numerator(a[-14:])) for t in tails]
    h = gcd(g, q)
    modulus = g // h
    inverse = pow(q // h, -1, modulus)
    mlo = ceildiv(U0 + min(starts) + min(ends) + low, q)
    mhi = (U0 + max(starts) + max(ends) + high) // q
    need(0 <= mlo <= mhi < modulus, 'one short global integer interval')
    bins = defaultdict(list)
    for ti, end in enumerate(ends):
        bins[end % h].append((((end // h) * inverse) % modulus, ti))
    for bucket in bins.values():
        bucket.sort()
    hits = []
    indexed_candidates = 0
    unsigned_count = 0
    for bi, start in enumerate(starts):
        U = U0 + start
        residue = U % h
        want = -residue % h
        bucket = bins[want]
        carry = (residue + want) // h
        shift = ((U // h + carry) * inverse) % modulus
        # Locate every tail whose candidate m could lie in [mlo,mhi].
        left, right = (mlo - shift) % modulus, (mhi - shift) % modulus
        intervals = [(left, right)] if left <= right else [(left, modulus-1), (0, right)]
        for x, y in intervals:
            lo = bisect_left(bucket, (x, -1))
            hi = bisect_right(bucket, (y, len(tails)))
            for _, ti in bucket[lo:hi]:
                indexed_candidates += 1
                fullU = U + ends[ti]
                ms = affine_filter(fullU, low, high, g, q)
                if not ms:
                    continue
                number, masks = all_solutions(middle, (q, 1), (-fullU, 0))
                unsigned_count += number
                hits.append(dict(base_index=bi, tail_index=ti,
                                 integer_candidates=ms, words=number, masks=masks))
    # Check the indexed exclusion on a deliberately small independent product.
    sample_hits = []
    for bi in range(min(17, len(bases))):
        for ti in range(len(tails)):
            ms = affine_filter(U0 + starts[bi] + ends[ti], low, high, g, q)
            if ms:
                sample_hits.append((bi, ti, ms))
    need(sample_hits == [(r['base_index'], r['tail_index'], r['integer_candidates'])
                         for r in hits if r['base_index'] < 17],
         'indexed arithmetic filter agrees with direct endpoint product')
    need(h == 1, 'held test permits a simple independent complete residue check')
    start_residues = [((U0 + start) * inverse) % modulus for start in starts]
    end_residues = [(end * inverse) % modulus for end in ends]
    direct_candidates = sum(mlo <= (s + e) % modulus <= mhi
                            for s in start_residues for e in end_residues)
    need(direct_candidates == indexed_candidates,
         'independent full endpoint product agrees with indexed candidate count')
    out = dict(prefix_clocks=[12, 23], terminal_clocks=[14, 22],
        complete_half_clocks=[326, 517], base_count=len(bases), tail_count=len(tails),
        endpoint_pairs=len(bases) * len(tails), middle_switches=len(middle),
        total_distinct_words=len(bases) * len(tails) * (1 << len(middle)),
        middle_increment_gcd=g, gcd_with_unit_sum_conductor=h,
        integer_residue_modulus=modulus, global_integer_interval=[mlo, mhi],
        indexed_candidates=indexed_candidates, direct_candidates=direct_candidates,
        filter_survivors=len(hits), unit_unsigned_count=unsigned_count, hits=hits)
    (HERE / 'expanded_endpoint_repair.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))

    return out
