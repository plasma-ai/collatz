"""Exact author experiments for finite residual selectors; no gcd selection.

Full numerators are retained. Fixed point floors only prune candidates;
every positive result is checked on full integers. The modular quad test
is complete on its specified point list and its specified pair pool.
"""

from __future__ import annotations

import bisect
import heapq
import math

from tools import Checker

checker = Checker(quiet=True)


def require(condition, label):
    """Keep every exact guard active under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def valuation(n, p):
    n = abs(n)
    if not n:
        return None
    if p == 2:
        return (n & -n).bit_length() - 1
    if n % p:
        return 0
    ladder = []
    power, k = (p, 1)
    while n % power == 0:
        ladder.append((power, k))
        power *= power
        k *= 2
    t = 0
    for power, k in reversed(ladder):
        if n % power == 0:
            n //= power
            t += k
    return t


def norm(n, d, prime=3):
    if not n:
        return None
    a, b = (valuation(n, 2), valuation(n, prime))
    bare = abs(n) // (2**a * prime**b)
    return dict(v2=a, vp=b, value=bare / abs(d), fires=bare < abs(d))


def build(w, keep=None, extra=(), multiplier=3, offset=1, extended=False):
    d = (1 << sum(w)) - multiplier ** len(w)
    n, e = (0, 0)
    for t in w:
        n = multiplier * n + (1 << e)
        e += t
    n *= offset
    r = n
    heap, got = ([], {})
    extra = set(extra)
    blocks = {}
    if extended:
        ends = [j for j, e in enumerate(w) if e > 1]
        for t, end in enumerate(ends):
            start = (ends[t - 1] + 1) % len(w)
            blocks[start] = (end - start) % len(w) + 1
    if keep is None:
        keep = len(w) + len(blocks)
    for j, t in enumerate(w):
        if j in extra:
            got[j] = r
        key = r if d > 0 else -r
        if len(heap) < keep:
            heapq.heappush(heap, (-key, j, r))
        elif keep and key < -heap[0][0]:
            heapq.heapreplace(heap, (-key, j, r))
        if j in blocks:
            b = blocks[j]
            br = (multiplier - 2) * r + offset * d
            require(br % (1 << b) == 0, 'geometric selector: br % (1 << b) == 0')
            br >>= b
            require(br % 2 == 1, 'geometric selector: br % 2 == 1')
            bkey = br if d > 0 else -br
            if len(heap) < keep:
                heapq.heappush(heap, (-bkey, len(w) + j, br))
            elif keep and bkey < -heap[0][0]:
                heapq.heapreplace(heap, (-bkey, len(w) + j, br))
        tnum = multiplier * r + offset * d
        require(tnum % (1 << t) == 0, 'geometric selector: tnum % (1 << t) == 0')
        r = tnum >> t
    require(r == n, 'geometric selector: r == n')
    for _, j, r in heap:
        got[j] = r
    return (d, got)


def pair_test(d, nums, prime=3):
    best = None
    ids = sorted(nums)
    for t, p in enumerate(ids):
        for q in ids[t + 1 :]:
            n = nums[p] - nums[q]
            if n == 0:
                continue
            out = norm(n, d, prime)
            if best is None or out['value'] < best['value']:
                best = dict(out, indices=[p, q])
    return best


def quad_test(d, nums, pool=None, prime=3, verbose=False):
    """All d0 +/- d1 with unequal 2-valuations, on given pair pool.

    For fixed 2-level a and prime modulus p^b, match a higher-level pair
    residue and choose the closest real representative.  If any quad fires,
    multiply p until it first exceeds |quad|/2^a.  It has p^b <= 4*p*xmax;
    this supplies the finite complete modulus range, without gcds.
    """
    if d < 0:
        d, nums = (-d, {j: -n for j, n in nums.items()})
    scale = 1 << 60
    floors = {j: n * scale // d for j, n in nums.items()}
    xmax = max(floors.values()) // scale + 1
    bound = 4 * prime * xmax
    powers = [1]
    while powers[-1] <= bound:
        powers.append(powers[-1] * prime)
    modulus = powers[-1]
    residues = {j: n * pow(d, -1, modulus) % modulus for j, n in nums.items()}
    ids = sorted(nums)
    if pool is None:
        pool = [(p, q) for t, p in enumerate(ids) for q in ids[t + 1 :]]
    diffs = []
    for p, q in pool:
        if nums[p] == nums[q]:
            continue
        if nums[p] < nums[q]:
            p, q = (q, p)
        diffs.append(
            (
                floors[p] - floors[q],
                p,
                q,
                valuation(nums[p] - nums[q], 2),
                (residues[p] - residues[q]) % modulus,
            )
        )
    diffs.sort()
    levels = sorted({v[3] for v in diffs})
    checked = 0
    for a in levels:
        anchors = [v for v in diffs if v[3] == a]
        higher = [v for v in diffs if v[3] > a]
        if not higher:
            continue
        for b, mod in enumerate(powers):
            classes = {}
            for row in higher:
                classes.setdefault(row[4] % mod, []).append(row)
            threshold = (1 << a) * mod
            for row in anchors:
                for sign in [-1, 1]:
                    arr = classes.get(-sign * row[4] % mod)
                    if not arr:
                        continue
                    target = -sign * row[0]
                    radius = threshold * scale + 2
                    lo = bisect.bisect_left(arr, target - radius, key=lambda v: v[0])
                    hi = bisect.bisect_right(arr, target + radius, key=lambda v: v[0])
                    for at2 in range(lo, hi):
                        other = arr[at2]
                        approx = abs(row[0] + sign * other[0])
                        if approx >= threshold * scale + 2:
                            continue
                        checked += 1
                        n = (
                            nums[row[1]]
                            - nums[row[2]]
                            + sign * (nums[other[1]] - nums[other[2]])
                        )
                        require(
                            valuation(n, 2) == a,
                            'geometric selector: valuation(n, 2) == a',
                        )
                        out = norm(n, d, prime)
                        if out['fires']:
                            return dict(
                                out,
                                indices=[row[1], row[2], other[1], other[2]],
                                sign=sign,
                                matched_b=b,
                                checked=checked,
                                pairs=len(diffs),
                                max_b=len(powers) - 1,
                            )
            if verbose:
                print('level', a, 'modulus exponent', b, flush=True)
    return dict(fires=False, pairs=len(diffs), checked=checked, max_b=len(powers) - 1)


def walk_pool(w, ids):
    heights, exponents, e = ({}, {}, 0)
    for j, t in enumerate(w):
        heights[j] = j * math.log2(3) - e
        exponents[j] = e
        e += t
    ordered = sorted(ids, key=lambda j: heights[j])
    for p, q in zip(ordered, ordered[1:]):
        if p < q:
            require(
                3 ** (q - p) > 2 ** (exponents[q] - exponents[p]),
                'geometric selector: 3 ** (q - p) > 2 ** (exponents[q] - exponents[p])',
            )
        else:
            require(
                3 ** (p - q) < 2 ** (exponents[p] - exponents[q]),
                'geometric selector: 3 ** (p - q) < 2 ** (exponents[p] - exponents[q])',
            )
    return list(zip(ordered, ordered[1:]))


def greedy(d, nums, pool=None, steps=32):
    """Bounded nearest-multiple corrections, strictly higher 2-level.

    Each anchor is tried, but only the nearest integer multiple of each
    existing allowed pair is a candidate at each step.  No correction pool
    is expanded, no Bezout reduction is performed.
    """
    ids = sorted(nums)
    if pool is None:
        pool = [(p, q) for t, p in enumerate(ids) for q in ids[t + 1 :]]
    diffs = []
    for p, q in pool:
        n = nums[p] - nums[q]
        if n:
            diffs.append((abs(n), valuation(n, 2), p, q, 1 if n > 0 else -1))
    diffs.sort()
    best = None
    for n, a, p, q, sign in diffs:
        current = n
        coefs = {p: sign, q: -sign}
        for step in range(steps + 1):
            out = norm(current, d)
            if best is None or out['value'] < best['value']:
                best = dict(
                    out,
                    coefficients=coefs.copy(),
                    steps=step,
                    mass=sum((abs(c) for c in coefs.values())),
                )
            if out['fires']:
                return dict(
                    out,
                    coefficients=coefs.copy(),
                    steps=step,
                    mass=sum((abs(c) for c in coefs.values())),
                )
            candidates = []
            for correction, b, r, s, sg in diffs:
                if b <= a:
                    continue
                k = (2 * current + correction) // (2 * correction)
                rem = current - k * correction
                if abs(rem) < abs(current):
                    candidates.append((abs(rem), rem, k, r, s, sg))
            if not candidates:
                break
            _, current, k, r, s, sg = min(candidates)
            coefs[r] = coefs.get(r, 0) - k * sg
            coefs[s] = coefs.get(s, 0) + k * sg
            require(
                valuation(current, 2) == a,
                'geometric selector: valuation(current, 2) == a',
            )
    return best
