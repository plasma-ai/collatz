#!/usr/bin/env python3
"""Row-3 rung table: exact rung data and the analytic onsets at six rungs.

At the recorded rungs (19,12), (27,17), (46,29), (65,41), (84,53) and
(149,94) this leg checks, from D = |2^A - 3^K| and the factorization
stated below:

  * the stated factorization, verified rather than computed (product equals
    D; every factor a strong probable prime to the first twelve prime bases
    and below psi_12 = 318665857834031151167461, the least strong
    pseudoprime to all twelve (Sorenson-Webster, Theorem 1.1), so the test
    is a proof);
  * phi(D), P = ord_D(2) (2^P = 1 and 2^(P/q) != 1 for every prime q | P),
    and the index h = phi(D)/P of <2>;
  * the deep cut: v_deep is the least v with 2^v >= P, and y_deep the
    largest y with 2^v_deep * y < D; c = #{n <= y_deep : gcd(n, D) = 1};
  * the orthogonality barrier: for y < D the nonprincipal characters mod D
    satisfy sum |S_chi(y)|^2 = c (phi - c), so one bound valid for all of
    them is at least sqrt(c (phi - c)/(phi - 1)), and inserting it into the
    h - 1 nonprincipal terms of a coset count controls that count only if
    (h - 1)^2 (phi - c) < c (phi - 1); the leg checks that this fails at
    y_deep, that y_deep < (h - 1)^2, and that c <= h, so the main term
    c/h of a coset count over [1, y_deep] is at most one element;
  * Lamzouri-Li-Soundararajan Theorem 1.1 (q >= 3000): A(D), B(D) and the
    existence onset E = (ln D + B(D))^2;
  * Lamzouri-Li-Soundararajan Theorem 1.4 (q >= 20000, index h > 1): the
    fill-in ceiling C = max(10^9, ((h-1) ln D + 3(h+1) + 2.5 (ln ln D)^2)^2),
    which clause gives it, and the largest depth v with 2^v * C < D, up to
    which every coset of <2> holds a v-bad chain head (an odd member x with
    2^v x < D);
  * the per-factor Burgess gaps log2 P - (log2 D - (1/4) log2 p_max) quoted
    on the page;
  * the window barrier quoted on the L568 dlog_avoidance_count lead: rho_k
    = ceil(log2(D_k D_(k-1))), the longest window the Zone-II statement
    uses, and 2 bitlength(D), above 2 log2 D, are at most the largest
    W <= P with W^2 (phi - 1) <= (phi - W)^2, below which a character
    expansion of a window of W offsets with one bound for all
    nonprincipal characters controls no count for y <= (D - 1)/2.

Arithmetic: exact Python integers for every item except the logarithms in
E, C and the displayed bit gaps, which are IEEE doubles; each comparison of
such a value clears its decision boundary by at least 3e-4 (the closest is
the (65,41) barrier bits, 7.0497 against the rounding boundary 7.05), far
above double rounding error, and the fill-in
depth is checked to be the same for C(1 - 1e-9) and C(1 + 1e-9).

Expected runtime well under a second. Standard library and the shared
tools.Checker. Writes nothing; exits 0 only if every registered figure
reproduces.
"""

from __future__ import annotations

import math

from tools import Checker

PSI_12 = 318665857834031151167461
SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

RUNGS = (
    {
        "name": "(19,12)",
        "A": 19,
        "K": 12,
        "prev": (8, 5),
        "factors": {23: 1, 311: 1},
    },
    {
        "name": "(27,17)",
        "A": 27,
        "K": 17,
        "prev": (19, 12),
        "factors": {5: 1, 71: 1, 14303: 1},
    },
    {
        "name": "(46,29)",
        "A": 46,
        "K": 29,
        "prev": (27, 17),
        "factors": {39409: 1, 44110909: 1},
    },
    {
        "name": "(65,41)",
        "A": 65,
        "K": 41,
        "prev": (46, 29),
        "factors": {19: 1, 29: 1, 17021: 1, 44835377399: 1},
    },
    {
        "name": "(84,53)",
        "A": 84,
        "K": 53,
        "prev": (65, 41),
        "factors": {11: 1, 467: 1, 11979433: 1, 657030219467: 1},
    },
    {
        "name": "(149,94)",
        "A": 149,
        "K": 94,
        "prev": (84, 53),
        "factors": {
            7: 3,
            30809: 1,
            1765553: 1,
            1009273943: 1,
            353617911534038093791: 1,
        },
    },
)

# figures stated on the page, in rung order
REGISTERED = {
    "h": [4, 4, 48, 112, 32, 1920],
    "y_deep": [3, 4, 25, 93, 34, 1223],
    "coprime_below_y_deep": [3, 4, 25, 86, 31, 1049],
    "existence_floor": [173, 400, 857, 1818, 2836, 9722],
    "lls14_applies": [False, True, True, True, True, True],
    "lls14_clause": [None, "1e9", "1e9", "1e9", "1e9", "square"],
    "ceiling_floor_149_94": 38039726242,
    "fill_depth": [None, None, 10, 28, 45, 107],
    "barrier_bits_1dp": [1.6, 1.2, 6.5, 7.0, 4.8, 11.6],
    "existence_bits_1dp": [5.9, 6.6, 5.1, 4.3, 6.4, 3.0],
    "ceiling_bits_floor": 23,
    "burgess_gaps_2dp": [0.00, 1.11, 0.76, 1.91, 4.67, 5.94],
    "rho": [17, 36, 63, 100, 134, 218],
    "window_bound_19_12": 81,
}


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in SMALL_PRIMES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor_small(n: int) -> dict[int, int]:
    """Trial division; the last cofactor is prime when no divisor reaches it."""
    ans: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans[n] = ans.get(n, 0) + 1
    return ans


def fill_depth(d: int, bound: int) -> int | None:
    """Largest v >= 0 with 2^v * bound < d, or None when bound >= d."""
    if bound >= d:
        return None
    v = 0
    while (bound << (v + 1)) < d:
        v += 1
    return v


def window_bound(phi: int, order: int) -> int:
    """Largest W <= P with W^2 (phi - 1) <= (phi - W)^2, exactly."""
    lo, hi = 0, min(order, phi)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * (phi - 1) <= (phi - mid) ** 2:
            lo = mid
        else:
            hi = mid - 1
    return lo


def rung_data(spec: dict) -> dict:
    d = abs((1 << spec["A"]) - 3 ** spec["K"])
    d_prev = abs((1 << spec["prev"][0]) - 3 ** spec["prev"][1])
    rho = (d * d_prev - 1).bit_length()
    fs = spec["factors"]
    phi = math.prod((p - 1) * p ** (e - 1) for p, e in fs.items())
    phi_primes: set[int] = set()
    for p, e in fs.items():
        phi_primes |= set(factor_small(p - 1))
        if e > 1:
            phi_primes.add(p)
    order = phi
    for q in phi_primes:
        while order % q == 0 and pow(2, order // q, d) == 1:
            order //= q
    v_deep = (order - 1).bit_length()
    y_deep = (d - 1) >> v_deep
    coprime = sum(1 for n in range(1, y_deep + 1) if math.gcd(n, d) == 1)
    h = phi // order
    ln_d = math.log(d)
    lnln_d = math.log(ln_d)
    a_q = max(0.0, 2 * lnln_d - 8 / 5 - sum(math.log(p) / (p - 1) for p in fs))
    b_q = max(
        0.0, 2 * lnln_d + 3 + 2 * len(fs) * lnln_d**2 / ln_d - 2 * a_q
    )
    existence = (ln_d + b_q) ** 2
    core = ((h - 1) * ln_d + 3 * (h + 1) + 2.5 * lnln_d**2) ** 2
    ceiling = max(1e9, core)
    depths = [fill_depth(d, math.floor(ceiling * s)) for s in (1 - 1e-9, 1 + 1e-9)]
    p_max = max(fs)
    burgess_gap = math.log2(order) - (math.log2(d) - 0.25 * math.log2(p_max))
    return {
        "D": d,
        "phi": phi,
        "P": order,
        "phi_primes": phi_primes,
        "h": h,
        "v_deep": v_deep,
        "y_deep": y_deep,
        "coprime": coprime,
        "A_q": a_q,
        "B_q": b_q,
        "existence": existence,
        "core": core,
        "ceiling": ceiling,
        "fill_depth": depths[0],
        "fill_stable": depths[0] == depths[1],
        "rho": rho,
        "window_bound": window_bound(phi, order),
        "burgess_gap": burgess_gap,
    }


def main() -> int:
    checks: list[tuple[str, bool]] = []
    rows = []
    for i, spec in enumerate(RUNGS):
        tag = spec["name"]
        r = rung_data(spec)
        rows.append(r)
        d, fs, order, h = r["D"], spec["factors"], r["P"], r["h"]
        y, c, phi = r["y_deep"], r["coprime"], r["phi"]
        checks.extend(
            [
                (
                    tag + " factor product",
                    math.prod(p**e for p, e in fs.items()) == d,
                ),
                (
                    tag + " factors prime (below psi_12)",
                    all(p < PSI_12 and is_prime(p) for p in fs),
                ),
                (tag + " 2^P = 1", pow(2, order, d) == 1),
                (
                    tag + " P minimal",
                    all(
                        pow(2, order // q, d) != 1
                        for q in r["phi_primes"]
                        if order % q == 0
                    ),
                ),
                (tag + " index h", h == REGISTERED["h"][i]),
                (
                    tag + " v_deep least with 2^v >= P",
                    (1 << r["v_deep"]) >= order > (1 << (r["v_deep"] - 1)),
                ),
                (
                    tag + " y_deep largest with 2^v_deep y < D",
                    (y << r["v_deep"]) < d <= ((y + 1) << r["v_deep"]),
                ),
                (tag + " y_deep registered", y == REGISTERED["y_deep"][i]),
                (
                    tag + " coprime count registered",
                    c == REGISTERED["coprime_below_y_deep"][i],
                ),
                (tag + " y_deep < D", y < d),
                (
                    tag + " orthogonality barrier fails to control at y_deep",
                    (h - 1) ** 2 * (phi - c) >= c * (phi - 1),
                ),
                (tag + " y_deep < (h-1)^2", y < (h - 1) ** 2),
                (tag + " coset main term c/h at most 1 at y_deep", c <= h),
                (
                    tag + " rho = ceil(log2(D D_prev)) registered",
                    r["rho"] == REGISTERED["rho"][i],
                ),
                (
                    tag + " window barrier: rho <= W bound",
                    r["rho"] <= r["window_bound"],
                ),
                (
                    tag + " window barrier: 2 log2 D <= W bound",
                    2 * d.bit_length() <= r["window_bound"],
                ),
                (tag + " LLS 1.1 applies (D >= 3000)", d >= 3000),
                (
                    tag + " existence onset floor",
                    math.floor(r["existence"]) == REGISTERED["existence_floor"][i],
                ),
                (
                    tag + " existence onset above y_deep",
                    r["existence"] > 1.01 * y,
                ),
                (
                    tag + " LLS 1.4 applicability",
                    (d >= 20000) == REGISTERED["lls14_applies"][i],
                ),
                (
                    tag + " Burgess gap",
                    round(r["burgess_gap"], 2) == REGISTERED["burgess_gaps_2dp"][i],
                ),
                (
                    tag + " barrier bits",
                    round(math.log2((h - 1) ** 2 / y), 1)
                    == REGISTERED["barrier_bits_1dp"][i],
                ),
                (
                    tag + " existence bits",
                    round(math.log2(r["existence"] / y), 1)
                    == REGISTERED["existence_bits_1dp"][i],
                ),
            ]
        )
        if d >= 20000:
            clause = "square" if r["core"] > 1e9 * 1.01 else "1e9"
            checks.extend(
                [
                    (
                        tag + " LLS 1.4 clause",
                        r["core"] < 1e9 * 0.99 or r["core"] > 1e9 * 1.01,
                    ),
                    (
                        tag + " LLS 1.4 clause registered",
                        clause == REGISTERED["lls14_clause"][i],
                    ),
                    (tag + " ceiling above y_deep", r["ceiling"] > 1.01 * y),
                    (
                        tag + " ceiling bits above registered floor",
                        math.log2(r["ceiling"] / y)
                        > REGISTERED["ceiling_bits_floor"],
                    ),
                    (tag + " fill depth stable", r["fill_stable"]),
                    (
                        tag + " fill depth registered",
                        r["fill_depth"] == REGISTERED["fill_depth"][i],
                    ),
                ]
            )
    ceiling_bits = [
        math.log2(r["ceiling"] / r["y_deep"]) for r in rows if r["D"] >= 20000
    ]
    checks.extend(
        [
            (
                "least ceiling bits registered",
                math.floor(min(ceiling_bits)) == REGISTERED["ceiling_bits_floor"],
            ),
            (
                "(149,94) ceiling floor registered",
                math.floor(rows[-1]["ceiling"])
                == REGISTERED["ceiling_floor_149_94"],
            ),
            ("(149,94) B(D) = 0", rows[-1]["B_q"] == 0.0),
            (
                "(19,12) window bound registered",
                rows[0]["window_bound"] == REGISTERED["window_bound_19_12"],
            ),
            (
                "(27,17) ceiling exceeds D (Theorem 1.4 vacuous there)",
                rows[1]["ceiling"] > rows[1]["D"],
            ),
        ]
    )
    print(
        "rung      h     v_deep  y_deep  c   (lnD+B)^2   (h-1)^2   "
        "ceiling        fill  burgess_gap"
    )
    for spec, r in zip(RUNGS, rows):
        ceiling = f"{r['ceiling']:.4e}" if r["D"] >= 20000 else "n/a"
        print(
            f"{spec['name']:9s} {r['h']:5d} {r['v_deep']:6d} {r['y_deep']:7d} "
            f"{r['coprime']:4d} {r['existence']:10.2f} {(r['h'] - 1) ** 2:9d} "
            f"{ceiling:>12s} {str(r['fill_depth']):>5s} {r['burgess_gap']:8.3f}"
        )
        print(
            f"          A(D)={r['A_q']:.4f} B(D)={r['B_q']:.4f} "
            f"core={r['core']:.4e} "
            f"bits: barrier={math.log2((r['h'] - 1) ** 2 / r['y_deep']):.3f} "
            f"existence={math.log2(r['existence'] / r['y_deep']):.3f} "
            f"ceiling={math.log2(r['ceiling'] / r['y_deep']):.3f} "
            f"rho={r['rho']} window_bound={r['window_bound']}"
        )
    checker = Checker()
    for name, ok in checks:
        checker.check(name, ok)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
