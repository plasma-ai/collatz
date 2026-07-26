"""Claim-local builders for the L128 evidence: forward reachable
carry values, backward endpoint closure, binding/effective endpoint
tables, the A/B sandwich (behavior signatures vs endpoint atoms),
certified separation chains, and exact periodic-word certificates.

All arithmetic is exact (int / Fraction). The independent
re-decisions (pure-integer rho walks) live in main.py, not here.
"""

import bisect
from fractions import Fraction

STATE_CAP = 300_000     # forward BFS distinct-value cap
AB_STATE_MAX = 30_000   # sandwich runs only under this state count
SIG_LEVEL = 6           # sandwich: values first reached by level <= 6
SIG_DEPTH = 8           # sandwich: signature depth / endpoint depth


def f_step(r, letter, m, b):
    """Normalized-carry step: f_0(r) = r/2, f_1(r) = (m r + b)/2."""
    return r / 2 if letter == 0 else (m * r + b) / 2


def g_step(y, letter, m, b):
    """Inverse endpoint maps: g_0(y) = 2y, g_1(y) = (2y - b)/m."""
    return 2 * y if letter == 0 else (2 * y - b) / m


def t_step(n, m, b):
    """Shortcut map on odd integers: n/2 if even else (m n + b)/2."""
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def cycle_word(n0, m, b):
    """LSB-first coding word of the T-cycle through n0."""
    per, n = [], n0
    while True:
        per.append(n & 1)
        n = t_step(n, m, b)
        if n == n0:
            return tuple(per)


def forward_reach(C, m, b, lmax):
    """Distinct reachable r-values from r = 0 with first-reach
    witness words: dict r -> (level, word tuple), plus a truncation
    flag (STATE_CAP)."""
    bound = Fraction(C)
    values = {Fraction(0): (0, ())}
    frontier = [Fraction(0)]
    truncated = False
    for level in range(1, lmax + 1):
        nxt = []
        for r in frontier:
            word = values[r][1]
            for letter in (0, 1):
                r2 = f_step(r, letter, m, b)
                if abs(r2) <= bound and r2 not in values:
                    values[r2] = (level, word + (letter,))
                    nxt.append(r2)
                    if len(values) >= STATE_CAP:
                        truncated = True
                        break
            if truncated:
                break
        frontier = nxt
        if truncated or not frontier:
            break
    return values, truncated


def backward_endpoints(C, m, b, dmax):
    """Endpoint closure of {+C, -C} under the g-maps:
    dict y -> (g-depth, g-path tuple)."""
    eps = {Fraction(C): (0, ()), Fraction(-C): (0, ())}
    frontier = [Fraction(C), Fraction(-C)]
    for depth in range(1, dmax + 1):
        nxt = []
        for y in frontier:
            path = eps[y][1]
            for letter in (0, 1):
                y2 = g_step(y, letter, m, b)
                if y2 not in eps:
                    eps[y2] = (depth, path + (letter,))
                    nxt.append(y2)
        frontier = nxt
        if not frontier:
            break
    return eps


def binding(e, word, C, m, b):
    """Is e a boundary of J_w, the intersection of the per-prefix
    constraint intervals of its (forward) word? Only binding
    endpoints can separate behaviors."""
    lo = hi = None
    ones, rho, power = 0, 0, 1
    for letter in word:
        if letter:
            ones, rho = ones + 1, m * rho + b * power
        power <<= 1
        mh = Fraction(m) ** ones
        lo_t = (Fraction(-C) * power - rho) / mh
        hi_t = (Fraction(C) * power - rho) / mh
        lo = lo_t if lo is None or lo_t > lo else lo
        hi = hi_t if hi is None or hi_t < hi else hi
    return lo <= hi and (e == lo or e == hi)


def effective_table(values, eps, C, m, b, dmax):
    """Per-depth cumulative effective-endpoint counts and the
    effective list. An endpoint is effective when it is binding and
    reachable values lie strictly on both sides. Returns
    (counts list indexed by depth 1..dmax, eff list of (e, word))."""
    reach_sorted = sorted(values)
    counts, eff = [], []
    for depth in range(1, dmax + 1):
        batch = sorted((y, eps[y][1]) for y in eps
                       if eps[y][0] == depth and -C < y < C)
        for y, path in batch:
            word = tuple(reversed(path))
            if not binding(y, word, C, m, b):
                continue
            index = bisect.bisect_left(reach_sorted, y)
            if 0 < index < len(reach_sorted):
                eff.append((y, word))
        counts.append(len(eff))
    return counts, sorted(eff)


def sig_classes(values, C, m, b, depth):
    """Sandwich side A: depth-limited behavior signatures,
    hash-consed. Returns dict r -> class id."""
    bound = Fraction(C)
    memo, interned = {}, {}

    def sig(r, d):
        if abs(r) > bound:
            return -1
        if d == 0:
            return 0
        key = (r, d)
        if key in memo:
            return memo[key]
        raw = (sig(f_step(r, 0, m, b), d - 1),
               sig(f_step(r, 1, m, b), d - 1))
        class_id = interned.setdefault(raw, len(interned) + 1)
        memo[key] = class_id
        return class_id

    return {r: sig(r, depth) for r in values}


def atom_classes(values, endpoints, C, depth):
    """Sandwich side B: bucket values by the number of endpoints
    (g-depth 1..depth, inside (-C, C)) strictly below. Well-defined
    because a reachable value never equals an endpoint (Lemma A2)."""
    eps = sorted(y for y, (d, _) in endpoints.items()
                 if 1 <= d <= depth and -C < y < C)
    return {r: bisect.bisect_left(eps, r) for r in values}


def sim_word(r0, word, C, m, b):
    """First bound-violation index (1-based) along word from state
    r0, or 0 if the walk stays in [-C, C] throughout."""
    bound = Fraction(C)
    r = r0
    for i, letter in enumerate(word):
        r = f_step(r, letter, m, b)
        if abs(r) > bound:
            return i + 1
    return 0


def separate(r_lo, r_hi, word, C, m, b):
    """If word (or a prefix) separates the two states, return the
    separating prefix; else None."""
    d_lo = sim_word(r_lo, word, C, m, b)
    d_hi = sim_word(r_hi, word, C, m, b)
    if d_lo == d_hi:
        return None
    plen = min(d for d in (d_lo, d_hi) if d)
    return word[:plen]


def build_chain(values, eff, C, m, b, cap):
    """Certified chain: reachable values x_0 < x_1 < ... with a kept
    effective endpoint (and its witness word) between consecutive
    points, then a separation word for EVERY pair via the endpoints
    between them; points whose pairs fail to certify are dropped.

    Returns (chain points, matrix dict (i, j) -> separating word);
    every chain point carries its reaching word via `values`."""
    reach_sorted = sorted(values)
    kept, pts = [], []
    for e, word in eff:
        if len(kept) >= cap:
            break
        if kept and e <= kept[-1][0]:
            continue
        index = bisect.bisect_left(reach_sorted, e)
        if index == 0 or index == len(reach_sorted):
            continue
        below = reach_sorted[index - 1]
        if kept and below <= kept[-1][0]:
            continue  # no reachable strictly between the endpoints
        kept.append((e, word))
        pts.append(below)
    if not kept:
        return [], {}
    index = bisect.bisect_left(reach_sorted, kept[-1][0])
    pts.append(reach_sorted[index])
    while True:
        matrix, bad = {}, None
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                found = None
                for k in range(i, j):
                    found = separate(pts[i], pts[j], kept[k][1],
                                     C, m, b)
                    if found is not None:
                        matrix[(i, j)] = found
                        break
                if found is None:
                    bad = j
                    break
            if bad is not None:
                break
        if bad is None:
            return pts, matrix
        del pts[bad]
        del kept[min(bad, len(kept) - 1)]
        if len(pts) < 2:
            return [], {}


def first_exit(per, C, m, b, cap):
    """First 1-based index with |r| > C along per^infinity from
    r = 0 (0: none within cap steps)."""
    bound = Fraction(C)
    r = Fraction(0)
    for i in range(cap):
        r = f_step(r, per[i % len(per)], m, b)
        if abs(r) > bound:
            return i + 1
    return 0
