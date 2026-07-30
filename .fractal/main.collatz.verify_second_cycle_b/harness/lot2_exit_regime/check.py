#!/usr/bin/env python3
"""Independent exact-integer attack on the frozen L594 statement.

This is deliberately not an implementation of the frozen census.  It
exhausts a rectangular family of source anchors directly from the definition
of shortcut-T, and separately constructs near-critical landing-depth hops.
"""

from __future__ import annotations

from math import gcd


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def hop(d: int, m: int) -> tuple[int, int, int, int]:
    """Return (g,d',m',x') for the anchor x=2^d*m-1."""
    if d < 1 or m < 1 or m % 2 == 0:
        raise ValueError("source anchor data must have d>=1 and positive odd m")
    terminal = pow(3, d) * m - 1
    g = v2(terminal)
    xp = terminal >> g
    if xp % 2 == 0:
        raise AssertionError(("landing-not-odd", d, m, g, xp))
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    return g, dp, mp, xp


def construct_critical_hop(d: int) -> tuple[int, int, int]:
    """Construct m,m',d' with g=1 and d'=ceil(log2(3^d)).

    The two lifts modulo 2^(d'+2) are checked rather than assuming which one
    has exact valuation d'+1.
    """
    three_d = pow(3, d)
    dp = three_d.bit_length()  # 3^d is never a power of two.
    base_modulus = 1 << (dp + 1)
    residue = (-pow(three_d, -1, base_modulus)) % base_modulus
    candidates = (residue, residue + base_modulus)
    exact = [m for m in candidates if m > 0 and v2(three_d * m + 1) == dp + 1]
    if len(exact) != 1:
        raise AssertionError(("critical-lift-not-unique", d, dp, candidates, exact))
    m = exact[0]
    mp = (three_d * m + 1) >> (dp + 1)
    return m, mp, dp


def main() -> int:
    ok = True

    # Leg A: an exhaustive rectangular source-anchor family, independent of
    # any orbit seed corpus or parser used by the artifact.
    d_max = 24
    m_max = 8191
    hops = 0
    theorem_u_failures = []
    cofactor_failures = []
    gap1_coprime_failures = []
    gap1_hops = 0
    gcd_gt_one = 0
    gcd_gt_one_at_gap1 = 0
    wrong_plus_fires = 0
    g_hist: dict[int, int] = {}
    for d in range(1, d_max + 1):
        for m in range(1, m_max + 1, 2):
            g, dp, mp, xp = hop(d, m)
            hops += 1
            g_hist[g] = g_hist.get(g, 0) + 1
            lhs = mp << (dp + g)
            rhs = pow(3, d) * m + ((1 << g) - 1)
            if lhs != rhs:
                theorem_u_failures.append((d, m, g, dp, mp, lhs, rhs))
            s = gcd(m, mp)
            carry = (1 << g) - 1
            if carry % s:
                cofactor_failures.append((d, m, g, dp, mp, s, carry))
            if s > 1:
                gcd_gt_one += 1
                if g == 1:
                    gcd_gt_one_at_gap1 += 1
            if g == 1:
                gap1_hops += 1
                if s != 1:
                    gap1_coprime_failures.append((d, m, dp, mp, s))
            # "Firing" means that the deliberately wrong divisor law is
            # detected as false.
            if ((1 << g) + 1) % s:
                wrong_plus_fires += 1
            # Rebuild the landing from shortcut-T's d odd steps and g even
            # steps, without using THEOREM U.
            x = (1 << d) * m - 1
            for _ in range(d):
                if x % 2 != 1:
                    raise AssertionError(("odd-run-ended-early", d, m, x))
                x = (3 * x + 1) // 2
            for _ in range(g):
                if x % 2 != 0:
                    raise AssertionError(("even-run-ended-early", d, m, g, x))
                x //= 2
            if x != xp or x % 2 != 1:
                raise AssertionError(("shortcut-rebuild-mismatch", d, m, g, x, xp))

    print(
        "LEG_A_DOMAIN",
        f"d=1..{d_max}",
        f"odd_m=1..{m_max}",
        f"hops={hops}",
    )
    print("LEG_A_G_HIST", " ".join(f"g{g}={g_hist[g]}" for g in sorted(g_hist)))
    print(
        "LEG_A_COUNTS",
        f"gap1={gap1_hops}",
        f"gcd_gt_1={gcd_gt_one}",
        f"gcd_gt_1_at_gap1={gcd_gt_one_at_gap1}",
        f"wrong_plus_fires={wrong_plus_fires}",
    )
    print(
        "LEG_A_FAILURE_INPUT",
        "any printed (d,m) for which shortcut rebuilding, THEOREM_U, "
        "gcd|(2^g-1), or g=1=>gcd=1 fails",
    )
    print(
        "LEG_A_RESULT",
        "PASS"
        if not theorem_u_failures
        and not cofactor_failures
        and not gap1_coprime_failures
        else "FAIL",
        f"theorem_u_failures={len(theorem_u_failures)}",
        f"cofactor_failures={len(cofactor_failures)}",
        f"gap1_coprime_failures={len(gap1_coprime_failures)}",
    )
    ok = ok and not theorem_u_failures and not cofactor_failures
    ok = ok and not gap1_coprime_failures

    # Leg B: construct the exact landing-depth witness family from scratch.
    # It tests the two strict inequalities, exact gap, and exact valuation.
    d_lo = 2
    d_hi = 128
    witness_failures = []
    max_m_bits = 0
    for d in range(d_lo, d_hi + 1):
        m, mp, dp = construct_critical_hop(d)
        g, got_dp, got_mp, _ = hop(d, m)
        max_m_bits = max(max_m_bits, m.bit_length())
        checks = {
            "gap_is_one": g == 1,
            "landing_depth": got_dp == dp,
            "landing_mantissa": got_mp == mp,
            "strict_decrease": mp < m,
            "four_bracket": m < 4 * mp,
            "power_bracket_lower": (1 << (dp - 1)) < pow(3, d),
            "power_bracket_upper": pow(3, d) < (1 << dp),
        }
        if not all(checks.values()):
            witness_failures.append((d, m, mp, dp, checks))
    print(
        "LEG_B_DOMAIN",
        f"d={d_lo}..{d_hi}",
        f"constructed_hops={d_hi-d_lo+1}",
        f"max_source_m_bits={max_m_bits}",
    )
    print(
        "LEG_B_FAILURE_INPUT",
        "any printed d whose unique exact modular lift fails g=1, "
        "d'=ceil(log2(3^d)), m'<m, or m<4m'",
    )
    print(
        "LEG_B_RESULT",
        "PASS" if not witness_failures else "FAIL",
        f"failures={len(witness_failures)}",
    )
    if witness_failures:
        print("LEG_B_FIRST_FAILURE", witness_failures[0])
    ok = ok and not witness_failures

    # Leg C records the logical composition being audited.  The conclusion
    # is conditional on L579(iv): an eventual g=1, non-increasing positive
    # integer mantissa tail has G=1 and M=m_N, exactly its forbidden corner.
    print(
        "LEG_C_DERIVATION",
        "eventual(g=1 and m_next<=m) => G=1 and M=m_N => "
        "bounded-(g,m) anchor tail",
    )
    print(
        "LEG_C_FAILURE_INPUT",
        "a positive-integer tail satisfying g=1 and m_next<=m but with "
        "some later m>m_N, or a valid use of L579(iv) without its "
        "divergent-orbit hypothesis",
    )
    print("LEG_C_RESULT PASS arithmetic implication; L579(iv) remains external")

    print("LOT2_RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
