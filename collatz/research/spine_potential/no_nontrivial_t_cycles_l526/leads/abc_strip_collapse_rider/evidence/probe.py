#!/usr/bin/env python3
"""Bounded exact-arithmetic probe for the abc strip-collapse rider.

The script does not assume or test abc.  It verifies the radical identity,
checks the algebraic implication from a normalized abc lower bound to the
claimed T-bound over a declared finite box, checks the 3n-1 cycle fixture, and
computes the floor range only for an explicitly supplied sample constant.
"""

from __future__ import annotations

import argparse
import math


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def radical(n: int) -> int:
    assert n >= 1
    result = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            result *= d
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        result *= n
    return result


def normalized_lower_bound(
    delta: int,
    maximum: int,
    eta_num: int,
    eta_den: int,
    c_num: int,
    c_den: int,
) -> bool:
    # delta >= c * maximum^(1-eta), compared after eta_den-th powers.
    return (delta * c_den) ** eta_den >= (
        c_num**eta_den * maximum ** (eta_den - eta_num)
    )


def strip_upper_bound(
    delta: int,
    k: int,
    eta_num: int,
    eta_den: int,
    c_num: int,
    c_den: int,
) -> bool:
    # 3^k/delta <= c^(-1) 3^(eta*k), after eta_den-th powers.
    return (c_num * 3**k) ** eta_den <= (
        (c_den * delta) ** eta_den * 3 ** (eta_num * k)
    )


def finite_box(
    max_a: int,
    max_k: int,
    eta_num: int,
    eta_den: int,
    c_num: int,
    c_den: int,
) -> dict[str, int]:
    counts = {
        "plus_triples": 0,
        "minus_triples": 0,
        "radical_identities": 0,
        "normalized_plus_instances": 0,
        "normalized_minus_instances": 0,
    }
    for a in range(1, max_a + 1):
        pow2 = 1 << a
        for k in range(1, max_k + 1):
            pow3 = 3**k
            if pow2 > pow3:
                delta = pow2 - pow3
                counts["plus_triples"] += 1
                assert math.gcd(delta, 6) == 1
                assert radical(pow2 * pow3 * delta) == 6 * radical(delta)
                counts["radical_identities"] += 1
                if normalized_lower_bound(
                    delta,
                    pow2,
                    eta_num,
                    eta_den,
                    c_num,
                    c_den,
                ):
                    counts["normalized_plus_instances"] += 1
                    assert strip_upper_bound(
                        delta,
                        k,
                        eta_num,
                        eta_den,
                        c_num,
                        c_den,
                    )
            elif pow3 > pow2:
                delta = pow3 - pow2
                counts["minus_triples"] += 1
                assert math.gcd(delta, 6) == 1
                assert radical(pow2 * pow3 * delta) == 6 * radical(delta)
                counts["radical_identities"] += 1
                if normalized_lower_bound(
                    delta,
                    pow3,
                    eta_num,
                    eta_den,
                    c_num,
                    c_den,
                ):
                    counts["normalized_minus_instances"] += 1
                    assert strip_upper_bound(
                        delta,
                        k,
                        eta_num,
                        eta_den,
                        c_num,
                        c_den,
                    )
    return counts


def largest_k_killed(
    search_cap: int,
    floor_exp: int,
    eta_num: int,
    eta_den: int,
    c_num: int,
    c_den: int,
) -> int | None:
    # c^(-1) 3^(eta*K) <= 2^floor_exp, exact after eta_den-th powers.
    floor = 1 << floor_exp
    killed = []
    for k in range(search_cap + 1):
        if c_den**eta_den * 3 ** (eta_num * k) <= (
            c_num**eta_den * floor**eta_den
        ):
            killed.append(k)
    if not killed:
        return None
    assert killed == list(range(killed[-1] + 1))
    return killed[-1]


def twin_fixture(
    eta_num: int, eta_den: int, c_num: int, c_den: int
) -> dict[str, object]:
    def t_minus(x: int) -> int:
        return x // 2 if x % 2 == 0 else (3 * x - 1) // 2

    shortcut_cycle = [5, 7, 10]
    assert [t_minus(x) for x in shortcut_cycle] == [7, 10, 5]
    odd = [5, 7]
    exponents = []
    images = []
    for x in odd:
        raw = 3 * x - 1
        e = v2(raw)
        exponents.append(e)
        images.append(raw >> e)
    assert exponents == [1, 2] and images == [7, 5]
    k = len(odd)
    a = sum(exponents)
    delta = 3**k - 2**a
    threshold = 3**k // delta
    assert (k, a, delta, threshold) == (2, 3, 1, 9)
    premise = normalized_lower_bound(
        delta, 3**k, eta_num, eta_den, c_num, c_den
    )
    conclusion = strip_upper_bound(
        delta, k, eta_num, eta_den, c_num, c_den
    )
    assert premise and conclusion and min(shortcut_cycle) <= threshold
    return {
        "shortcut_cycle": shortcut_cycle,
        "K": k,
        "A": a,
        "Delta_minus": delta,
        "T_minus": threshold,
        "minimum": min(shortcut_cycle),
        "normalized_premise": premise,
        "strip_conclusion": conclusion,
    }


def l328_comparison(search_cap: int) -> dict[str, int | bool | None]:
    # For the run's eta=1/10 and c=1/100, compare the abc bound
    # 100*3^(K/10) to the valid coarse consequence of L328
    # 540*K^(133/10), using ln 2 > 2/3.  Tenth powers make it exact.
    first = None
    for k in range(1, search_cap + 1):
        if 540**10 * k**133 < 100**10 * 3**k:
            first = k
            break
    monotone = (
        first is not None and 3 * first**133 > (first + 1) ** 133
    )
    return {
        "first_K_where_L328_coarse_bound_is_smaller": first,
        "ratio_monotone_from_that_K": monotone,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-a", type=int, required=True)
    parser.add_argument("--max-k", type=int, required=True)
    parser.add_argument("--eta-num", type=int, required=True)
    parser.add_argument("--eta-den", type=int, required=True)
    parser.add_argument("--c-num", type=int, required=True)
    parser.add_argument("--c-den", type=int, required=True)
    parser.add_argument("--floor-exp", type=int, required=True)
    parser.add_argument("--kill-search-cap", type=int, required=True)
    parser.add_argument("--dominance-search-cap", type=int, required=True)
    args = parser.parse_args()
    assert 0 < args.eta_num < args.eta_den
    assert args.c_num > 0 and args.c_den > 0
    assert (args.eta_num, args.eta_den, args.c_num, args.c_den) == (
        1,
        10,
        1,
        100,
    ), "the L328 and twin fixtures are pinned to eta=1/10,c=1/100"

    counts = finite_box(
        args.max_a,
        args.max_k,
        args.eta_num,
        args.eta_den,
        args.c_num,
        args.c_den,
    )
    twin = twin_fixture(
        args.eta_num, args.eta_den, args.c_num, args.c_den
    )
    sample_kill = largest_k_killed(
        args.kill_search_cap,
        args.floor_exp,
        args.eta_num,
        args.eta_den,
        args.c_num,
        args.c_den,
    )
    tiny_constant_kill = largest_k_killed(
        args.kill_search_cap,
        args.floor_exp,
        args.eta_num,
        args.eta_den,
        1,
        10**100,
    )
    dominance = l328_comparison(args.dominance_search_cap)

    print("BOUNDS")
    print(f"max_a={args.max_a}")
    print(f"max_k={args.max_k}")
    print(f"eta={args.eta_num}/{args.eta_den}")
    print(f"sample_c={args.c_num}/{args.c_den}")
    print(f"floor=2^{args.floor_exp}")
    print(f"kill_search_cap={args.kill_search_cap}")
    print(f"dominance_search_cap={args.dominance_search_cap}")
    print()
    print("RADICAL_AND_STRIP_ALGEBRA")
    for key, value in counts.items():
        print(f"{key}={value}")
    print("every_normalized_instance_implies_strip_bound=PASS")
    print()
    print(f"TWIN_FIXTURE={twin}")
    print("twin_conclusion_is_inhabited_not_violated=PASS")
    print()
    print("FLOOR_COMPOSITION")
    print(f"sample_c_largest_K_killed={sample_kill}")
    print(f"c_equals_10^-100_largest_K_killed={tiny_constant_kill}")
    print(
        "ordinary_abc_numeric_range=UNAVAILABLE_WITHOUT_AN_EXPLICIT_CONSTANT"
    )
    print()
    print("HELD_L328_COMPARISON")
    for key, value in dominance.items():
        print(f"{key}={value}")
    print(
        "verdict=conditional strip lemma survives exactly; its floor range "
        "is symbolic/ineffective under ordinary abc, its twin-safe price is "
        "shrinkage-only, and for fixed eta its exponential bound is "
        "asymptotically dominated by held L328."
    )


if __name__ == "__main__":
    main()
