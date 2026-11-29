#!/usr/bin/env python3
"""Reviewer leg 3: the cycle side of claim (ii) on the maps x -> (3x + q)/2, x/2.

For q odd and prime to 3 (q = 1 is T), every cycle met from a start below
START_LIMIT is checked, in exact integers unless marked:

  c1  the least element is odd and its predecessor in the cycle is even;
  c2  K equals the sum of the depths v2(z_i + q) over the circuit starts;
  c3  the cycle identity 2^n prod(odd x) = prod(odd x)(3x + q);
  c4  2^n > 3^K and 2^n x_min^K <= (3 x_min + q)^K, the two exact steps of
      0 < n - K log2 3 <= K log2(1 + q/(3 x_min));
  c5  the height step (F2) in the coordinate x + q, for every circuit i and
      every j <= r around the cycle: (z_(i+j) + q) 2^s <= 3^s (z_i + q), with
      s the odd steps in between;
  c6  (floats, tolerance 1e-9) the block chaining of Section 5 with the
      cycle's own constant C = max(0, max_i (D_r(z_i) - 2 h_i)), w = C/2,
      Q = 1 + 2b: h_i + w <= Q^(floor(i/r) + 1) (h_0 + w) for every i, with
      r = 2, 3, 5, so that r > m occurs.

It also prints how far the least elements stay below the bound (L) in the form
q (120/ln 2) K^(143/10), and builds the family q = 2^n - 3^K, z = 3^K - 2^K:
a one-circuit cycle with K odd elements on the map with that q, for every K.
"""

import math
import sys

START_LIMIT = 2000
STEP_LIMIT = 20000
B = math.log2(1.5)
QQ = 1 + 2 * B


def step_q(x: int, q: int) -> int:
    """Return the image of x under x -> (3x + q)/2 or x/2."""
    return (3 * x + q) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def cycles(q: int) -> tuple[list[list[int]], int]:
    """Return the cycles met from starts below START_LIMIT, and the starts cut off."""
    found: dict[int, list[int]] = {}
    cut = 0
    for start in range(1, START_LIMIT):
        seen = set()
        x = start
        for _ in range(STEP_LIMIT):
            if x in seen:
                cyc = [x]
                y = step_q(x, q)
                while y != x:
                    cyc.append(y)
                    y = step_q(y, q)
                low = min(cyc)
                i = cyc.index(low)
                found.setdefault(low, cyc[i:] + cyc[:i])
                break
            seen.add(x)
            x = step_q(x, q)
        else:
            cut += 1
    return [found[k] for k in sorted(found)], cut


def check_cycle(cyc: list[int], q: int) -> list[str]:
    """Return the failed checks for one cycle listed from its least element."""
    fails = []
    n = len(cyc)
    odd = [x for x in cyc if x & 1]
    K = len(odd)
    x_min = cyc[0]
    if not (x_min & 1 and not cyc[-1] & 1):
        fails.append("c1")
    idx = [i for i in range(n) if cyc[i] & 1 and not cyc[i - 1] & 1]
    zs = [cyc[i] for i in idx]
    m = len(zs)
    depths = [v2(z + q) for z in zs]
    if sum(depths) != K:
        fails.append("c2")
    if (1 << n) * math.prod(odd) != math.prod(3 * x + q for x in odd):
        fails.append("c3")
    if not ((1 << n) > 3**K and (1 << n) * x_min**K <= (3 * x_min + q) ** K):
        fails.append("c4")
    h = [math.log2(z + q) for z in zs]
    for r in (2, 3, 5):
        for i in range(m):
            s = 0
            for j in range(1, r + 1):
                s += depths[(i + j - 1) % m]
                if (zs[(i + j) % m] + q) << s > 3**s * (zs[i] + q):
                    fails.append(f"c5 r={r}")
        D = [sum(depths[(i + j) % m] for j in range(r)) for i in range(m)]
        C = max(0.0, max(D[i] - 2 * h[i] for i in range(m)))
        w = C / 2
        for i in range(m):
            t = i // r
            if h[i] + w > QQ ** (t + 1) * (h[0] + w) * (1 + 1e-9):
                fails.append(f"c6 r={r}")
        nb = -(-m // r)
        if max(h) > QQ**nb * (1 + w) * h[0] * (1 + 1e-9):
            fails.append(f"c6 hmax r={r}")
    return fails


def main() -> int:
    bad = total = cut_total = 0
    worst = -math.inf
    seen_m = set()
    for q in range(1, 100, 2):
        if q % 3 == 0:
            continue
        found, cut = cycles(q)
        cut_total += cut
        for cyc in found:
            total += 1
            fails = check_cycle(cyc, q)
            if fails:
                bad += 1
                print("FAIL", q, cyc[:5], fails)
            K = sum(x & 1 for x in cyc)
            m = sum(1 for i in range(len(cyc)) if cyc[i] & 1 and not cyc[i - 1] & 1)
            seen_m.add(m)
            ratio = math.log2(cyc[0]) - math.log2(q * 120 / math.log(2)) - 14.3 * math.log2(K)
            worst = max(worst, ratio)
    print(f"cycles of 3x + q, q odd < 100 and prime to 3, from starts < {START_LIMIT}:"
          f" {total} checked, {bad} failed; starts cut off by the step limit: {cut_total}")
    print(f"circuit counts m met: {sorted(seen_m)}")
    print(f"largest log2(x_min / (q (120/ln 2) K^14.3)) over them: {worst:.2f}")
    fam_bad = 0
    for K in range(1, 61):
        n = (3**K).bit_length()
        q = (1 << n) - 3**K
        z = 3**K - 2**K
        cyc = [z]
        y = step_q(z, q)
        while y != z and len(cyc) <= n:
            cyc.append(y)
            y = step_q(y, q)
        odd = sum(x & 1 for x in cyc)
        m = sum(1 for i in range(len(cyc)) if cyc[i] & 1 and not cyc[i - 1] & 1)
        fam_bad += not (y == z and len(cyc) == n and odd == K and m == 1 and min(cyc) == z)
    print(f"family q = 2^n - 3^K, z = 3^K - 2^K, K = 1..60: one-circuit cycles with K odd"
          f" elements, failures: {fam_bad}")
    return 0 if bad == 0 and fam_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
