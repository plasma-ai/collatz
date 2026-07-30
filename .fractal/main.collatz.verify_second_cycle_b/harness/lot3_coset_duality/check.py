#!/usr/bin/env python3
"""Independent exact-integer attack on the frozen L596 duality lemma.

The artifact walks a small seed-orbit stream.  This verifier instead
enumerates source-anchor coordinates, enumerates canonical L561 windows in
the opposite direction, and checks the overlap of the two domains.

The attack distinguishes a congruence modulo 2^h (valuation at least h)
from an exact valuation (the congruence at h plus failure at h+1).  A
printed (d,m,h) with the bare congruence true but h unequal to the actual
valuation is the input that falsifies the frozen sentence if "exactly" is
read literally.
"""

from __future__ import annotations


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def least_positive_rep(a: int, modulus: int) -> int:
    r = a % modulus
    if r == 0:
        raise ValueError("the requested residue is zero")
    return r


def M(n: int, k: int) -> int:
    modulus = pow(3, n)
    return pow((2 * pow(8, k, modulus)) % modulus, -1, modulus)


def R2(d: int, g: int, dp: int) -> int:
    modulus = 1 << (dp + g)
    return least_positive_rep(
        pow(pow(3, d), -1, modulus) * (1 - (1 << g)),
        modulus,
    )


def hop(d: int, m: int) -> tuple[int, int, int]:
    terminal = pow(3, d) * m - 1
    g = v2(terminal)
    xp = terminal >> g
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    return g, dp, mp


def main() -> int:
    ok = True

    # Leg A: reconstruct every asserted number independently.
    examples = [
        # d, m, g, d', m', n, k
        (6, 663, 1, 12, 59, 6, 4),
        (16, 11028287, 1, 27, 1768513, 16, 9),
    ]
    example_failures = []
    for d, m, g, dp, mp, n, k in examples:
        got = hop(d, m)
        e = 3 * k + 1
        checks = {
            "slot_e": e == dp + 1,
            "identity": (mp << (dp + 1)) == pow(3, d) * m + 1,
            "actual_hop": got == (g, dp, mp),
            "M_event": M(n, k) == mp,
        }
        if d == 6:
            checks["R2_event"] = R2(d, g, dp) == m
        if not all(checks.values()):
            example_failures.append((d, m, g, dp, mp, checks))
    m6_segment = [M(6, j) for j in range(5)]
    m16_prefix = [M(16, j) for j in range(10)]
    minimum6_ok = min(m6_segment) == 59 and [
        j for j, value in enumerate(m6_segment) if value == 59
    ] == [4]
    print("LEG_A_EXAMPLES", f"failures={len(example_failures)}")
    print("LEG_A_M6_SEGMENT", m6_segment, f"minimum={min(m6_segment)}")
    print(
        "LEG_A_M16_PREFIX",
        m16_prefix,
        f"minimum={min(m16_prefix)}",
        "minimum_indices="
        + str([j for j, value in enumerate(m16_prefix) if value == min(m16_prefix)]),
        f"M16_9={M(16, 9)}",
    )
    print(
        "LEG_A_FAILURE_INPUT",
        "either asserted tuple if its identity, M value, R2 value, actual "
        "hop, or the explicit M6[0..4] minimum fails",
    )
    print(
        "LEG_A_RESULT",
        "PASS" if not example_failures and minimum6_ok else "FAIL",
    )
    ok = ok and not example_failures and minimum6_ok

    # Leg B: exhaustive source-anchor grid.  It verifies the corrected exact
    # two-sign formulas and deliberately hunts counterexamples to either bare
    # congruence being an exact-level characterization.
    d_max = 16
    m_max = 8191
    hops = 0
    gap1_hops = 0
    identity_failures = []
    plus_exact_failures = []
    minus_exact_failures = []
    target_floor_failures = []
    source_floor_failures = []
    bare_plus_counterexample = None
    bare_minus_counterexample = None
    l561_overlap = 0
    d1_gap1 = 0
    for d in range(1, d_max + 1):
        three_d = pow(3, d)
        for m in range(1, m_max + 1, 2):
            g, dp, mp = hop(d, m)
            hops += 1
            lhs = mp << (dp + g)
            rhs = three_d * m + ((1 << g) - 1)
            if lhs != rhs:
                identity_failures.append((d, m, g, dp, mp, lhs, rhs))

            inv_plus = pow(three_d, -1, 1 << (g + 1))
            plus_at_g = m % (1 << g) == inv_plus % (1 << g)
            plus_at_next = m % (1 << (g + 1)) == inv_plus
            if not plus_at_g or plus_at_next:
                plus_exact_failures.append((d, m, g, plus_at_g, plus_at_next))
            if bare_plus_counterexample is None:
                for h in range(1, g):
                    inv_h = pow(three_d, -1, 1 << h)
                    if m % (1 << h) == inv_h:
                        bare_plus_counterexample = {
                            "d": d,
                            "m": m,
                            "claimed_level_h": h,
                            "actual_gap": g,
                        }
                        break

            if g == 1:
                gap1_hops += 1
                if d == 1:
                    d1_gap1 += 1
                e = dp + 1
                modulus = 1 << e
                inv_minus_next = (-pow(three_d, -1, 1 << (e + 1))) % (
                    1 << (e + 1)
                )
                minus_at_e = m % modulus == inv_minus_next % modulus
                minus_at_next = m % (1 << (e + 1)) == inv_minus_next
                if not minus_at_e or minus_at_next:
                    minus_exact_failures.append(
                        (d, m, dp, minus_at_e, minus_at_next)
                    )
                if bare_minus_counterexample is None:
                    for r in range(1, dp):
                        modulus_r = 1 << (r + 1)
                        inv_r = (-pow(three_d, -1, modulus_r)) % modulus_r
                        if m % modulus_r == inv_r:
                            bare_minus_counterexample = {
                                "d": d,
                                "m": m,
                                "claimed_target_depth_r": r,
                                "actual_target_depth": dp,
                            }
                            break

                conductor = three_d
                target_rep = pow(1 << e, -1, conductor)
                # For a positive representative, being below the modulus is
                # not merely sufficient but equivalent to being the least
                # positive representative.
                floor_left = mp < conductor
                floor_right = mp == target_rep
                if floor_left != floor_right:
                    target_floor_failures.append(
                        (d, m, dp, mp, target_rep, floor_left, floor_right)
                    )

                source_rep = R2(d, 1, dp)
                source_floor_left = m < modulus
                source_floor_right = m == source_rep
                if source_floor_left != source_floor_right:
                    source_floor_failures.append(
                        (d, m, dp, source_rep, source_floor_left, source_floor_right)
                    )

                if d >= 2 and e % 3 == 1:
                    k = (e - 1) // 3
                    period = 2 * pow(3, d - 2)
                    if (
                        k < period
                        and m < modulus
                        and mp < conductor
                        and M(d, k) == mp
                        and (
                            (-pow(three_d, -1, modulus)) % modulus
                        )
                        == m
                    ):
                        l561_overlap += 1

    print(
        "LEG_B_DOMAIN",
        f"d=1..{d_max}",
        f"odd_m=1..{m_max}",
        f"hops={hops}",
        f"gap1_hops={gap1_hops}",
        f"d1_gap1_hops={d1_gap1}",
        f"canonical_L561_overlaps={l561_overlap}",
    )
    print(
        "LEG_B_CORRECTED_EXACTNESS",
        f"identity_failures={len(identity_failures)}",
        f"plus_exact_failures={len(plus_exact_failures)}",
        f"minus_exact_failures={len(minus_exact_failures)}",
        f"target_floor_iff_failures={len(target_floor_failures)}",
        f"source_floor_iff_failures={len(source_floor_failures)}",
    )
    print("LEG_B_BARE_PLUS_COUNTEREXAMPLE", bare_plus_counterexample)
    print("LEG_B_BARE_MINUS_COUNTEREXAMPLE", bare_minus_counterexample)
    print(
        "LEG_B_FAILURE_INPUT",
        "a printed (d,m) for a corrected identity/floor failure; for the "
        "frozen bare-exact reading, either printed counterexample itself",
    )
    corrected_ok = (
        not identity_failures
        and not plus_exact_failures
        and not minus_exact_failures
        and not target_floor_failures
        and not source_floor_failures
    )
    attack_found = (
        bare_plus_counterexample is not None and bare_minus_counterexample is not None
    )
    print(
        "LEG_B_RESULT",
        "PASS" if corrected_ok and attack_found else "FAIL",
        "corrected_formulas_hold_and_bare_exactness_counterexamples_found",
    )
    ok = ok and corrected_ok and attack_found

    # Leg C: enumerate L561's canonical domain in the other direction.  This
    # checks the slot equation and quantifies the domain mismatch protected by
    # the frozen no-converse fence.
    canonical = 0
    identities = 0
    actual_hop_overlaps = 0
    k0_boundary = 0
    even_M_nonoverlaps = 0
    canonical_failures = []
    for n in range(2, 9):
        period = 2 * pow(3, n - 2)
        for k in range(period):
            canonical += 1
            e = 3 * k + 1
            modulus = 1 << e
            mnk = M(n, k)
            t = (-pow(pow(3, n), -1, modulus)) % modulus
            if t == 0 or (mnk << e) != 1 + pow(3, n) * t:
                canonical_failures.append((n, k, e, mnk, t))
                continue
            identities += 1
            if k == 0:
                k0_boundary += 1  # e=1 would mean target depth zero.
            elif mnk % 2 == 0:
                even_M_nonoverlaps += 1
            else:
                got = hop(n, t)
                if got == (1, e - 1, mnk):
                    actual_hop_overlaps += 1
                else:
                    canonical_failures.append((n, k, e, mnk, t, got))
    print(
        "LEG_C_DOMAIN",
        "n=2..8 full_canonical_periods",
        f"instances={canonical}",
        f"identities={identities}",
        f"actual_gap1_hop_overlaps={actual_hop_overlaps}",
        f"k0_target_depth_zero={k0_boundary}",
        f"even_M_nonoverlaps={even_M_nonoverlaps}",
    )
    print(
        "LEG_C_FAILURE_INPUT",
        "a canonical (n,k) violating L561(e)'s integer identity, or an "
        "odd-M k>=1 instance that does not realize the renamed gap-1 hop",
    )
    print(
        "LEG_C_RESULT",
        "PASS" if not canonical_failures else "FAIL",
        f"failures={len(canonical_failures)}",
    )
    ok = ok and not canonical_failures

    print("LOT3_ATTACK_RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
