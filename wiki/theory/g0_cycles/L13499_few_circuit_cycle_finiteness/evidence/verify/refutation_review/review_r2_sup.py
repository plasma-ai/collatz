#!/usr/bin/env python3
"""Reviewer leg 2: an attack on claim (i) at r = 2 with lam near 1.

Model: x -> (3x + q)/2 for odd x, x/2 for even x, q odd and prime to 3
(q = 1 is T). In the coordinate y = x + q an odd z has depth d_0 = v2(z + q),
bank a_0 = (z + q)/2^d_0, exit 3^d_0 a_0 - q, gap G = v2(3^d_0 a_0 - q), and
2^(G + d_1) a_1 = 3^d_0 a_0 + q (2^G - 1). With h_q(z) = log2(z + q),

    E(z) = D_2(z) - h_q(z) = d_1 - log2 a_0.

Exact reduction used here. For fixed d_0 and G, and M >= G + 1, a bank a_0
has gap exactly G and second depth >= M - G if and only if
a_0 = alpha (mod 2^M), alpha = q (1 - 2^G) 3^(-d_0) in Z_2. Both E and
E - (lam - 1) h_q decrease in a_0, so over all z with this (d_0, G) the
supremum of D_2 - lam h_q is the supremum over M of the value at the least
member a = alpha mod 2^M, attained where a run of zero bits of alpha ends.
A least member that gives z <= 0 is skipped: every z of that class then has
a_0 >= 2^M, so E(z) <= -G < 0, below the positive supremum found.

Elementary ceiling: a_1 >= 1 gives E < log2(3^d_0 / 2^G + q), so every G with
2^(G-1) > 3^d_0 has E < log2(q + 1/2), and any z with
(lam - 1) h_q(z) > log2(3^d_0/2 + q) has D_2 - lam h_q < 0. The scan below
therefore covers, for each lam, every odd z with first depth d_0 <= A
(all gaps, all second depths, all sizes), and returns the supremum over them
up to the rounding of one float log2 per candidate.
"""

import math
import sys


def step_q(x: int, q: int) -> int:
    """Return the image of x under x -> (3x + q)/2 or x/2."""
    return (3 * x + q) // 2 if x & 1 else x // 2


def two_runs(z: int, q: int) -> tuple[int, int, int]:
    """Follow the map from odd z; return (d_0, G, d_1) by stepping."""
    x, d0 = z, 0
    while x & 1:
        x, d0 = step_q(x, q), d0 + 1
    g = 0
    while not x & 1:
        x, g = step_q(x, q), g + 1
    d1 = 0
    while x & 1:
        x, d1 = step_q(x, q), d1 + 1
    return d0, g, d1


def log2_prefix(bits_msb: str, top: int, hb: int) -> float:
    """Return log2 of X mod 2^(hb+1), X given MSB first with `top` bits."""
    i = top - 1 - hb
    if hb < 60:
        return math.log2(int(bits_msb[i:], 2))
    return hb - 59 + math.log2(int(bits_msb[i : i + 60], 2))


def scan(q: int, d0_max: int, lams: tuple[float, ...]):
    """Return best[d0][lam] = (value, witness) over all z with first depth d0."""
    lam_min = min(lams)
    best = {}
    for d0 in range(1, d0_max + 1):
        best[d0] = {lam: (-math.inf, None) for lam in lams}
        p3 = 3**d0
        ceiling = math.log2(p3 / 2 + q)
        g_top = 1
        while (1 << (g_top - 1)) <= p3:
            g_top += 1
        span = int(ceiling / (lam_min - 1)) + 2 * g_top + int(ceiling) + 256
        mod = 1 << span
        inv = pow(p3, -1, mod)
        for g in range(1, g_top):
            X = (q * (1 - (1 << g)) * inv) % mod
            bits = format(X, "b").zfill(span)
            ones = [k for k, ch in enumerate(reversed(bits)) if ch == "1"]
            pruned = False
            for hb, p in zip(ones, ones[1:]):
                if p < g + 1:
                    continue
                la = log2_prefix(bits, span, hb)
                if hb < 8 and (int(bits[span - 1 - hb :], 2) << d0) - q < 1:
                    continue
                e_val = p - g - la
                h_val = d0 + la
                if (lam_min - 1) * h_val > ceiling:
                    pruned = True
                    break
                for lam in lams:
                    val = e_val - (lam - 1) * h_val
                    if val > best[d0][lam][0]:
                        best[d0][lam] = (val, (d0, g, p, e_val, h_val))
            if not pruned:
                raise RuntimeError(f"scan window too short at q={q}, d0={d0}, G={g}")
    return best


def witness(q: int, d0: int, g: int, p: int) -> tuple[int, int, int, int]:
    """Return z and its stepped (d_0, G, d_1) for the least bank alpha mod 2^p."""
    mod = 1 << p
    a = (q * (1 - (1 << g)) * pow(3**d0, -1, mod)) % mod
    z = (a << d0) - q
    return (z, *two_runs(z, q))


def main() -> int:
    ok = True
    plan = ((1, 26, (14, 18, 22, 26), (1.1, 1.01, 1.001)),
            (5, 18, (10, 14, 18), (1.1, 1.01)),
            (7, 18, (10, 14, 18), (1.1, 1.01)))
    for q, d0_max, cuts, lams in plan:
        best = scan(q, d0_max, lams)
        for lam in lams:
            for cut in cuts:
                val, (d0, g, p, e_val, h_val) = max((best[d][lam] for d in range(1, cut + 1)),
                                                    key=lambda t: t[0])
                z, sd0, sg, sd1 = witness(q, d0, g, p)
                stepped = sd0 + sd1 - math.log2(z + q)
                good = val > 0 and (sd0, sg) == (d0, g) and sd1 >= p - g and stepped >= e_val - 1e-9
                ok &= good
                print(f"q={q} lam={lam} d_0<={cut:2d}: sup(D_2 - lam h) = {val:8.4f}"
                      f" at d_0={d0}, G={g}, M={p}, h={h_val:9.3f}, D_2-h={e_val:7.4f};"
                      f" stepped d_1={sd1}, D_2-h={stepped:7.4f} {'ok' if good else 'MISMATCH'}")
        print(f"q={q} per-d_0 sup of D_2 - lam h, lam={lams[-1]}: "
              + " ".join(f"{best[d][lams[-1]][0]:.2f}" for d in range(1, d0_max + 1)))
    # the elementary ceiling against the family of Section 8, q = 1, in integers:
    # D_2 - h = d_1 - log2 a_0, so
    #   D_2 - h > d_0 log2 3 - 1        <=>  2^(d_1 + 1) > 3^d_0 a_0
    #   D_2 - h < log2(3^d_0 / 2 + 1)   <=>  2^(d_1 + 1) < (3^d_0 + 2) a_0
    for d0 in range(2, 10):
        d1 = 2 * 3 ** (d0 - 1) - 1
        a0, rest = divmod((1 << (d1 + 1)) - 1, 3**d0)
        z = (a0 << d0) - 1
        sd0, sg, sd1 = two_runs(z, 1)
        good = (rest == 0 and (sd0, sg, sd1) == (d0, 1, d1)
                and (1 << (d1 + 1)) > 3**d0 * a0 and (1 << (d1 + 1)) < (3**d0 + 2) * a0)
        ok &= good
        print(f"family d_0={d0}: h = {math.log2(z + 1):9.3f}, D_2 - h = {d1 - math.log2(a0):.6f};"
              f" exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): {'ok' if good else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
