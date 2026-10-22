#!/usr/bin/env python3
"""Independent finite AC checks: quadratic source coordinates and suffix order.

Run with python -I check_ac.py. Stdlib only; exact integer decisions.
No finite check here proves an infinite assertion. Expected time: seconds.
"""
from __future__ import annotations

import bisect
import itertools
import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != Path.cwd()]


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def base_bit(j):
    q = math.isqrt(8 * j + 17)
    return int(not (q * q == 8 * j + 17 and q >= 5))


def eligible(cursor, width):
    # Run n is [(n-1)(n+2)/2, n(n+3)/2-1); its terminal zero is excluded.
    n = max(21, math.isqrt(2 * cursor) - 3)
    while (n - 1) * (n + 2) // 2 < cursor:
        n += 1
    start = (n - 1) * (n + 2) // 2
    end = start + n
    return (start + end - 1) // 2 if end <= cursor + width else None


def construct(length, choice):
    # (output start, output end, base start, complement flag, flipped base site)
    segments = [(0, 64, 0, 0, None)]
    previous_w = segments[0]
    cursor, p, count = 64, 64, 0
    stages = []
    while p < length:
        ell = (p + 1) // 2 + 1
        copy_base = previous_w[2] + p - ell - previous_w[0]
        require(p - ell >= previous_w[0], "copy leaves preceding W")
        inherited_flip = previous_w[4]
        segments.append((p, p + ell, copy_base, 1, inherited_flip))
        site = eligible(cursor, p)
        flip = site if site is not None and choice(count) else None
        if site is not None:
            count += 1
        previous_w = (p + ell, 3 * p + ell, cursor, 0, flip)
        segments.append(previous_w)
        stages.append(dict(P=p, L=ell, r=p // 2, eligible=site, flip=flip,
                           cursor=cursor, copied_flip=inherited_flip))
        cursor += 2 * p
        p = 3 * p + ell
    word = []
    for left, right, source, invert, flip in segments:
        for j in range(left, min(right, length)):
            k = source + j - left
            word.append(base_bit(k) ^ invert ^ int(k == flip))
    require(len(word) == length, "coordinate coverage")
    return word, stages


def suffix_lpf(word):
    """Longest previous factor at each later start, via suffix neighbors.

    Among suffixes whose starts are smaller than t, a longest common prefix
    with suffix t is attained by a lexicographic predecessor or successor.
    """
    n = len(word)
    order = list(range(n))
    ranks = list(word)
    width = 1
    while width < n:
        order.sort(key=lambda i: (ranks[i], ranks[i + width] if i + width < n else -1))
        new = [0] * n
        for j in range(1, n):
            u, v = order[j - 1], order[j]
            new[v] = new[u] + int(
                (ranks[u], ranks[u + width] if u + width < n else -1)
                != (ranks[v], ranks[v + width] if v + width < n else -1))
        ranks = new
        if ranks[order[-1]] == n - 1:
            break
        width *= 2
    position = [0] * n
    for r, i in enumerate(order):
        position[i] = r
    lcp = [0] * n
    h = 0
    for i in range(n):
        r = position[i]
        if r == 0:
            h = 0
            continue
        j = order[r - 1]
        while max(i, j) + h < n and word[i + h] == word[j + h]:
            h += 1
        lcp[r] = h
        h = max(0, h - 1)
    sparse = [lcp]
    width = 1
    while 2 * width <= n:
        previous = sparse[-1]
        sparse.append([min(previous[i], previous[i + width])
                       for i in range(n - 2 * width + 1)])
        width *= 2

    def common(u, v):
        lo, hi = sorted((u, v))
        lo += 1
        k = (hi - lo + 1).bit_length() - 1
        return min(sparse[k][lo], sparse[k][hi - (1 << k) + 1])

    inserted = []
    answer = []
    for t in range(n):
        rank = position[t]
        i = bisect.bisect_left(inserted, rank)
        candidates = inserted[max(0, i - 1):i + 1]
        best = max(((common(rank, r), order[r]) for r in candidates), default=(0, -1))
        answer.append(best)
        inserted.insert(i, rank)
    return answer


def brute_lpf(word):
    result = []
    for t in range(len(word)):
        best = 0
        for s in range(t):
            r = 0
            while t + r < len(word) and word[s + r] == word[t + r]:
                r += 1
            best = max(best, r)
        result.append(best)
    return result


def witness_ok(word, p, ell, r, sign=1):
    a = [1 - 2 * b for b in word]
    return all(a[j] + sign * a[j - ell] == 0 for j in range(2 * r + 1, 3 * r + 1))


def exact_larger(N, D, old_N, old_D):
    a, b = N - old_N, D - old_D
    if b >= 0:
        return a > 0 and (1 << a) > 3 ** b
    return a >= 0 or 3 ** (-b) > (1 << (-a))


def exact_collision_max(depth_bits, lpf):
    # Actual coordinates: N_(t+M) - D_t log_2(3). A coarse certified
    # bracket discards candidates before expensive exact power comparisons.
    require(3 ** 12 > 2 ** 19 and 3 ** 5 < 2 ** 8, "log bracket")
    D = [0]
    for bit in depth_bits:
        D.append(D[-1] + 2 + bit)
    best = None
    for t, (length, s) in enumerate(lpf):
        if length == 0:
            continue
        n, d = D[t + length] + t + length, D[t]
        if best is not None:
            old_n, old_d = best[:2]
            if 5 * (12 * n - 19 * d) < 12 * (5 * old_n - 8 * old_d):
                continue
            if not exact_larger(n, d, old_n, old_d):
                continue
        best = (n, d, s, t, length)
    require(best is not None, "no collision candidates")
    return best


def main():
    require(243 ** 10 > 2 ** 79 and 243 < 256, "rational logarithm bracket")
    for word in ([0] * 80, [i % 2 for i in range(80)],
                 [base_bit(i) for i in range(96)]):
        require([r for r, _ in suffix_lpf(word)] == brute_lpf(word), "suffix oracle")
    constant = [0] * 96
    require(max(70 * r - 9 * t for t, (r, _) in enumerate(suffix_lpf(constant))) >= 1000,
            "constant source must fail score ceiling")
    require(min(constant.count(0), constant.count(1)) * 12 <= len(constant),
            "constant source must fail density check")
    prefixes = set()
    controls = 0
    coordinates = None
    for bits in itertools.product((0, 1), repeat=3):
        word, stages = construct(10000, lambda i, b=bits: b[i] if i < 3 else 0)
        prefixes.add(bytes(word))
        coords = [(s["P"], s["L"], s["r"]) for s in stages]
        if coordinates is None:
            coordinates = coords
        require(coords == coordinates, "schedule depends on choices")
        for stage in stages:
            p, ell, r = (stage[k] for k in ("P", "L", "r"))
            if 3 * r >= len(word):
                continue
            require(ell <= 2 * r and witness_ok(word, p, ell, r), "unshifted witness")
            require(word[p:p + ell] == [1 - x for x in word[p - ell:p]], "actual copy")
            require(not witness_ok(word, p, ell, r, -1), "wrong sign undetected")
            controls += 1
            for j in (2 * r + 1, 3 * r):
                bad = word[:]
                bad[j] ^= 1
                require(not witness_ok(bad, p, ell, r), "endpoint mutation undetected")
                controls += 1
    require(len(prefixes) == 8, "eligible choices not distinct")
    require(coordinates[:4] == [(64, 33, 32), (225, 114, 112),
                                (789, 396, 394), (2763, 1383, 1381)],
            "stage coordinates")
    rows = []
    for name, choice in (("zero", lambda i: 0), ("one", lambda i: 1),
                         ("alternating", lambda i: i % 2)):
        word, stages = construct(9000, choice)
        lpf = suffix_lpf(word)
        candidates = [(70 * r - 9 * t, s, t, r)
                      for t, (r, s) in enumerate(lpf) if r > 0]
        maximum = max(candidates)
        late = max(v for v in candidates if 4 * v[2] >= len(word))
        require(maximum[0] < 1000 and late[0] < 0, "source score ceiling")
        depth = [x for bit in word for x in (bit, 1 - bit)]
        lp_depth = suffix_lpf(depth)
        depth_max = max((70 * r - 9 * t, s, t, r)
                        for t, (r, s) in enumerate(lp_depth) if r > 0)
        require(depth_max[0] < 2000, "depth collision main term")
        exact_maximum = exact_collision_max(depth, lp_depth)
        target = bytes(base_bit(i) for i in range(55))
        require(bytes(word).find(target, 64) == -1, "forbidden prefix occurs")
        planted = bytes(word[:64]) + target + bytes(word[119:])
        require(planted.find(target, 64) >= 64, "planted prefix must fail absence check")
        zeros = word.count(0)
        require(min(zeros, len(word) - zeros) * 12 > len(word), "finite density")
        # All complete unshifted windows checked again for these streams.
        require(all(witness_ok(word, s["P"], s["L"], s["r"]) for s in stages
                    if 3 * s["r"] < len(word)), "long stream witness")
        rows.append(dict(source=name, source_max_x10=maximum,
                         late_max_x10=late, depth_max_x20=depth_max,
                         actual_collision_max_N_D_s_t_M=exact_maximum, zeros=zeros))
    print(json.dumps(dict(AC="pass", choice_prefixes=8, source_scan_length=9000,
                          depth_scan_length=18000, rejected_controls=controls,
                          exact_maxima=rows), indent=2))


if __name__ == "__main__":
    main()
