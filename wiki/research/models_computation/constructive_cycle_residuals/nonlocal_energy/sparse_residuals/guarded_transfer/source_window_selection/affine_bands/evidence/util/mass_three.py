"""Exhaust odd mass-three forms with exact-verified outward value windows.

Binary64 brackets only select a superset; residues and final images are exact.
The caller fixes all numerical library threads to one before importing this.
"""

import math
import time
import gmpy2
import numpy as np
from gmpy2 import mpq
from .source import need


def bounds(n, d):
    x = float(mpq(n, d))
    lo = math.nextafter(x, -math.inf)
    hi = math.nextafter(x, math.inf)
    need(math.isfinite(lo) and math.isfinite(hi), 'finite value bracket')
    while mpq(lo) * d > n:
        lo = math.nextafter(lo, -math.inf)
    while mpq(hi) * d < n:
        hi = math.nextafter(hi, math.inf)
    need(mpq(lo) * d <= n <= mpq(hi) * d, 'exact outward value bracket')
    return lo, hi


def scan_rows(d, rows, p=3, progress=False, return_fires=False):
    rows = sorted(rows, key=lambda row: row[1])
    size = len(rows)
    nums = [n for _, n in rows]
    need(d > 0 and all(n > 0 and n % 2 for n in nums), 'positive odd source data')
    t = max(1, int(1.8 * math.log(max(2, size), p)))
    modulus = p ** (t + 1)
    band = p**t
    need(2 * modulus < 2**63 and band < 2**53, 'exact machine integers')
    residues = np.array([int(n % modulus) for n in nums], dtype=np.int64)
    resorder = np.argsort(residues, kind='stable')
    sortedres = residues[resorder]
    bh = [bounds(n, d) for n in nums]
    lo = np.array([r[0] for r in bh], dtype=np.float64)
    hi = np.array([r[1] for r in bh], dtype=np.float64)
    need(
        bool(np.all(lo[1:] >= lo[:-1]) and np.all(hi[1:] >= hi[:-1])),
        'monotone brackets',
    )
    need(
        bool(np.all(np.isfinite(lo + lo)) and np.all(np.isfinite(hi + hi + band))),
        'finite interval arithmetic',
    )
    tested = 0
    fire_count = 0
    best = None
    fire_set = set()
    t0 = time.monotonic()

    def check(n, terms, code):
        nonlocal tested, fire_count, best
        tested += 1
        need(n % 2 == 1, 'odd numerator')
        z, tp = gmpy2.remove(abs(n), p)
        if best is None or z < best[0]:
            best = z, terms, int(tp)
        if z < d:
            fire_count += 1
            if return_fires:
                fire_set.add(code)

    for a, n in enumerate(nums):
        check(n, [(1, rows[a][0])], ('single', a))
    for a in range(size):
        rr = (residues[a] + residues[a:]) % modulus
        neg = (-rr) % modulus
        rl = np.searchsorted(sortedres, rr, side='left')
        rh = np.searchsorted(sortedres, rr, side='right')
        pl = np.searchsorted(sortedres, neg, side='left')
        ph = np.searchsorted(sortedres, neg, side='right')
        addlo = np.nextafter(lo[a] + lo[a:], -np.inf)
        addhi = np.nextafter(hi[a] + hi[a:], np.inf)
        windowlo = np.nextafter(addlo - float(band), -np.inf)
        windowhi = np.nextafter(addhi + float(band), np.inf)
        wl = np.searchsorted(hi, windowlo, side='right')
        wh = np.searchsorted(lo, windowhi, side='left')
        positivehi = np.nextafter(float(band) - addlo, np.inf)
        pw = np.searchsorted(lo, positivehi, side='left')
        active = np.flatnonzero(
            (rl < rh) | (pl < ph) | (wl < wh) | (pw > np.arange(a, size))
        )
        for offset in active:
            b = a + int(offset)
            total = nums[a] + nums[b]
            cc = set(range(int(wl[offset]), int(wh[offset])))
            cc.update(int(j) for j in resorder[rl[offset] : rh[offset]])
            for c in cc:
                if c == a or c == b:
                    continue
                check(
                    total - nums[c],
                    [(1, rows[a][0]), (1, rows[b][0]), (-1, rows[c][0])],
                    ('mixed', a, b, c),
                )
            cc = set(range(b, max(b, int(pw[offset]))))
            cc.update(int(j) for j in resorder[pl[offset] : ph[offset]] if j >= b)
            for c in cc:
                check(
                    total + nums[c],
                    [(1, rows[a][0]), (1, rows[b][0]), (1, rows[c][0])],
                    ('positive', a, b, c),
                )
    out = dict(
        selected=size,
        threshold=t,
        candidates=tested,
        fires=fire_count,
        zeros=0,
        candidate_minimum=str(mpq(best[0], d)),
        terms=[[c, list(key)] for c, key in best[1]],
        level=best[2],
        seconds=time.monotonic() - t0,
    )
    if return_fires:
        return out, fire_set, rows
    return out


def brute_rows(d, rows, p):
    rows = sorted(rows, key=lambda row: row[1])
    nums = [n for _, n in rows]
    out = set()

    def check(n, code):
        need(n % 2 == 1, 'brute odd numerator')
        if gmpy2.remove(abs(n), p)[0] < d:
            out.add(code)

    for a, n in enumerate(nums):
        check(n, ('single', a))
    for a in range(len(rows)):
        for b in range(a, len(rows)):
            for c in range(len(rows)):
                if c != a and c != b:
                    check(nums[a] + nums[b] - nums[c], ('mixed', a, b, c))
                if c >= b:
                    check(nums[a] + nums[b] + nums[c], ('positive', a, b, c))
    return out
