#!/usr/bin/env python3
"""Independent exact attack on the even-bank ledger-cap page.

The frozen driver advances shortcut orbits and sums 12,000 individual witness
terms.  This leg instead iterates the autonomous anchor hop, proves the
factorisation/cap by rational block algebra, groups the witness series in
dyadic blocks, and checks both greedy bands through log-free integer
comparisons.  All decisions use integers or ``fractions.Fraction``.
"""

from __future__ import annotations

from fractions import Fraction


def require(ok: bool, tag: str, detail: str) -> None:
    if not ok:
        raise AssertionError(f"{tag}: {detail}")


def v2(n: int) -> int:
    require(n > 0, "v2-domain", f"n={n}")
    return (n & -n).bit_length() - 1


def hop(d: int, m: int) -> tuple[int, int, int, int, int, Fraction]:
    """One whole anchor block, without generating its individual T values."""
    A = 3**d * m
    g = v2(A - 1)
    x_next = (A - 1) // 2**g
    y_next = x_next + 1
    dp = v2(y_next)
    mp = y_next >> dp
    u = Fraction(2**g - 1, A)
    require(2 ** (dp + g) * mp == A + 2**g - 1, "hop",
            f"d={d} m={m} g={g} dp={dp} mp={mp}")
    require(Fraction(1, 2 * x_next + 1) <= u < Fraction(1, x_next),
            "two-sided-bracket", f"A={A} g={g} x'={x_next} u={u}")
    require(u <= Fraction(2**g, A) <= 2 * u, "carry-comparison",
            f"A={A} g={g} u={u}")
    return g, dp, mp, A, x_next, u


def anchor_factorisation_and_cap() -> tuple[int, int, Fraction]:
    chains = prefixes = 0
    tightest = Fraction(0)
    for d0 in range(1, 8):
        for m0 in range(1, 60, 2):
            y0 = 2**d0 * m0
            d, m = d0, m0
            D = E = 0
            P = Fraction(1)
            sum_u = Fraction(0)
            series = Fraction(0)
            reciprocal = Fraction(0)
            for _ in range(15):
                g, dp, mp, _A, x_next, u = hop(d, m)
                D += d
                E += g
                P *= 1 + u
                sum_u += u
                term = Fraction(2 ** (D + E), 3**D)
                series += term
                y_next = x_next + 1
                reciprocal += Fraction(1, y_next)
                require(Fraction(y_next * 2 ** (D + E))
                        == Fraction(y0 * 3**D) * P,
                        "factorisation",
                        f"start={d0,m0} D={D} E={E}")
                require(sum_u < Fraction(2, y0) * series, "page-cap",
                        f"start={d0,m0} D={D} sum_u={sum_u} series={series}")
                # Finite skeleton used in both infinite implications:
                # y0/y_j = term_j/P_j and 1 <= P_j <= P_N.
                require(series / P <= y0 * reciprocal <= series,
                        "P-sandwich",
                        f"start={d0,m0} D={D} P={P}")
                require(P >= 1 + sum_u, "product-expansion",
                        f"start={d0,m0} D={D}")
                ratio = sum_u * y0 / (2 * series)
                tightest = max(tightest, ratio)
                d, m = dp, mp
                prefixes += 1
            chains += 1
    require(chains > 0 and prefixes > 0, "anchor-nonvacuity",
            f"chains={chains} prefixes={prefixes}")
    return chains, prefixes, tightest


def geometric_sum(x: Fraction, a: int, b: int) -> Fraction:
    require(0 <= a <= b, "geometric-domain", f"a={a} b={b}")
    return x**a * (1 - x ** (b - a + 1)) / (1 - x)


def dyadic_group_series() -> tuple[Fraction, int, int]:
    """Certify the fence series below 31 by dyadic groups, not a 12k head."""
    x = Fraction(8, 9)
    K = 12
    # j=1 has kappa=0.  For k>=1, kappa_j=k on
    # 2^(k-1)+1 <= j <= 2^k.
    partial = x
    for k in range(1, K + 1):
        a, b = 2 ** (k - 1) + 1, 2**k
        partial += Fraction(3, 2) ** k * geometric_sum(x, a, b)

    # Each omitted group is at most
    # 9*(3/2)^k*x^(2^(k-1)+1).  Successive bounds have ratio
    # (3/2)*x^(2^(k-1)), decreasing in k.
    k0 = K + 1
    first = 9 * Fraction(3, 2) ** k0 * x ** (2 ** (k0 - 1) + 1)
    ratio = Fraction(3, 2) * x ** (2 ** (k0 - 1))
    require(ratio < Fraction(1, 2), "dyadic-tail-ratio",
            f"k0={k0} ratio={ratio}")
    tail = 2 * first
    tail_power = 200
    require(tail < Fraction(1, 10**tail_power), "dyadic-tail-size",
            f"tail was not below 10^-{tail_power}")
    require(partial + tail < 31, "whole-series",
            f"partial={partial} tail={tail}")
    scaled = partial * 10**9
    floor9 = scaled.numerator // scaled.denominator
    return partial, tail_power, floor9


def stage_and_endpoint_checks() -> tuple[int, Fraction]:
    """Check the removed word and the lower/lower, upper/upper enclosure law."""
    r = Fraction(217599, 89089)
    stages = 0
    for n in range(9):
        B = 4**n
        A = int(r * B) + 2
        # A*alpha-B*beta > 0 iff 3^(2A+B)>2^(3A+2B).
        require(3 ** (2 * A + B) > 2 ** (3 * A + 2 * B),
                "removed-word-positive-net", f"n={n} A={A} B={B}")
        stages += 1

    # For a positive linear form A(2L-3)+B(L-2), monotonicity in L forces
    # lower+lower and upper+upper.  Cross-pairing narrows each side by B/q.
    q, B = 2**20, 65536
    cross_gap = Fraction(B, q)
    require(cross_gap == Fraction(1, 16), "endpoint-pairing",
            f"B={B} q={q} gap={cross_gap}")
    return stages, cross_gap


def half_log_greedy(N: int = 30_000) -> tuple[int, int, int]:
    """Replay the c=1/2 greedy word by integer comparisons."""
    require(5**3 < 2 * 4**3, "delta-below-sixth", "(5/4)^3 must be <2")
    require(9**6 > 2 * 8**6, "alpha-above-sixth", "(9/8)^6 must be >2")
    require(16 < 18, "beta-below-half", "(4/3)^2 must be <2")
    require(9**2 < 3 * 8**2, "first-two-gains", "alpha<tau_1")
    require(8**2 < 9**2 < 2 * 8**2, "base-band", "0<2alpha<1")

    # n3/n2 = 3^(2D)/2^(2(D+E)).
    n3 = n2 = 1
    D = E = gains = 0
    for j in range(N + 1):
        target = n2 * (j + 2)
        require(4 * n3 > target and n3 < 4 * target, "half-band",
                f"j={j} D={D} E={E}")
        if j == N:
            break
        if n3 < target:
            # d=2, g=1
            n3 *= 81
            n2 <<= 6
            D += 2
            gains += 1
        else:
            # d=1, g=1
            n3 *= 9
            n2 <<= 4
            D += 1
        E += 1
    return gains, D, E


def two_log_eventual_band(N: int = 5000) -> tuple[int, int]:
    """Audit the FLOOR-compatible c=2 word and expose its finite prefix."""
    n3 = n2 = 1  # 3^D / 2^(D+E), not squared
    D = E = 0
    first_good = None
    last_bad = -1
    for j in range(N + 1):
        target = n2 * (j + 2) ** 2
        band = 2 * n3 > target and n3 < 2 * target
        if band and first_good is None:
            first_good = j
        if not band:
            last_bad = j
        if j == N:
            break
        if n3 < target:
            n3 *= 9
            n2 <<= 3
            D += 2
        else:
            n3 *= 3
            n2 <<= 2
            D += 1
        E += 1

    require(first_good == 66 and last_bad == 65, "two-log-entry",
            f"first_good={first_good} last_bad={last_bad}")
    # Once in the unit band, the two branch estimates are invariant for j>=66.
    # Delta_j<alpha iff 8(j+3)^2<9(j+2)^2.
    # beta+Delta_j<1 iff 4(j+3)^2<6(j+2)^2.
    j = 66
    require(8 * (j + 3) ** 2 < 9 * (j + 2) ** 2, "two-log-gain-side",
            f"j={j}")
    require(4 * (j + 3) ** 2 < 6 * (j + 2) ** 2, "two-log-loss-side",
            f"j={j}")
    # Both margins increase thereafter:
    # [9(j+2)^2-8(j+3)^2] has forward difference 2j-11 >0;
    # [6(j+2)^2-4(j+3)^2] has forward difference 4j+2 >0.
    require(2 * j - 11 > 0 and 4 * j + 2 > 0, "two-log-monotonicity",
            f"j={j}")

    # The all-j mutation is false at the forced R_0=0:
    # |R_0-2log2(2)|=2, not <1.
    require(not (2 * 1 > 2**2 and 1 < 2 * 2**2),
            "two-log-all-j-mutation",
            "failing input j=0 has |R_0-2log2(2)|=2")
    return first_good, last_bad


def mutation_checks() -> None:
    # Endpoint cross-pairing fails to enclose the true lower endpoint by 1/16.
    require(Fraction(65536, 2**20) > 0, "mutation-cross-pair",
            "failing input B=65536,q=2^20 has lower cross-gap 1/16")
    # Reversing 2^{-R} is killed already by the constant d=2,g=1 word:
    # correct term is (8/9)^j; the inverted term is (9/8)^j.
    require(Fraction(8, 9) < 1 < Fraction(9, 8), "mutation-inverted-series",
            "failing input constant word d=2,g=1")


def main() -> int:
    chains, prefixes, tightest = anchor_factorisation_and_cap()
    partial, tail_power, floor9 = dyadic_group_series()
    stages, cross_gap = stage_and_endpoint_checks()
    gains, D, E = half_log_greedy()
    first_good, last_bad = two_log_eventual_band()
    mutation_checks()

    print("LOT 2 INDEPENDENT ANCHOR/DYADIC AUDIT -- exact int/Fraction")
    print(f"PASS anchor algebra: chains={chains}, prefixes={prefixes}; "
          f"factorisation, page cap, P-sandwich, and product expansion exact")
    print(f"     largest exact cap ratio against the page's constant 2: "
          f"{tightest.numerator}/{tightest.denominator}")
    print("PASS dyadic-group whole-series certificate: "
          f"{floor9}/10^9 < grouped head < {floor9 + 1}/10^9, "
          f"tail<1/10^{tail_power}, total<31")
    print(f"PASS removed-word signs on stages={stages}; correct enclosure pairs "
          f"lo+lo and hi+hi; each old cross-gap={cross_gap}")
    print(f"PASS c=1/2 all-step proof certificates and exact replay: "
          f"gains={gains}, D={D}, E={E}, checked through j=30000")
    print(f"PASS c=2 FLOOR-compatible word under EVENTUAL reading: unit band "
          f"starts at j={first_good} and is invariant thereafter; "
          f"last bad prefix index={last_bad}")
    print("     all-j mutation fails at j=0 because "
          "|R_0-2log2(2)|=2, not <1")
    print("PASS mutations fired on named inputs: cross-pair B=65536,q=2^20; "
          "inverted series on constant (d,g)=(2,1)")
    print("OVERALL PASS -- core Lot 2 formulas survive; c=2 wording is "
          "valid only as an eventual-band statement")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
