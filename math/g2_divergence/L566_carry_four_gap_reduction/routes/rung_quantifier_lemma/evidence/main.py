#!/usr/bin/env python3
"""Finite evidence for the L566 rung-quantifier determination and weld schema.

This driver checks only arithmetic used to *price* Q1/Q2F/Q3U and the two
arithmetic facts L566 (RIDER) and L567 (RIDER) state about L548's conductor
fence.  It also computes finite typed specimens of the depth-to-rung interface:
S-unit conductors and their single signed transported classes, exact
d(x)=v_2(x+1) events on sample T-orbits, and L543(e)'s per-demand realizer
ceiling.  These specimens do not verify L568's ladder-generation law, prove a
windowed-minimum bound, construct an orbit-to-rung relation, prove an incidence
statement, supply a conductor weld, or permit spending L544's margin.

The fence facts are certified for ALL exponents, not scanned: 3^{2k_1} is never
|2^A - 3^K| by a two-case residue argument, and [<2>:<8>] = 3 modulo every
3^n (n >= 2) by the primitive-root lifting criterion at the base.  The bounded
grids are retained beside the certificates as cross-checks, and the even
exponent is exhibited as sharp -- 3 = |2^2 - 3^0| is an S-unit conductor, so
the hypothesis k_1 >= 1 in those RIDERs is load-bearing, not decorative.

All mathematical verdicts use integers, sets of integers, or ``Fraction``.
The JSON transcript renders every rational as ``numerator/denominator``.
Exit 0 means every positive check passed and every built-in mutation was
rejected.  ``--activate-mutant NAME`` deliberately turns one rejected mutant
into an asserted check; each such run must exit nonzero.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser


def fraction_text(value: Fraction) -> str:
    """Render an exact rational without a float conversion."""
    return f"{value.numerator}/{value.denominator}"


def multiplicative_order(base: int, modulus: int, cap: int) -> int:
    """Return the order by an exhaustive exact walk, bounded by ``cap``."""
    value = 1
    for order in range(1, cap + 1):
        value = value * base % modulus
        if value == 1:
            return order
    raise AssertionError(f"order of {base} mod {modulus} exceeds {cap}")


def smallest_ratio_witness(constant: int) -> int:
    """Least a>=2 with 5a^3/(3(a+1)) > constant."""
    a = 2
    while 5 * a**3 <= 3 * constant * (a + 1):
        a += 1
    return a


def demand_block(k: int) -> Fraction:
    """Exact demand mass of the dyadic block a in [2^k, 2^{k+1})."""
    return sum(
        (Fraction(1, a + 1) for a in range(2**k, 2 ** (k + 1))),
        Fraction(0),
    )


def is_s_unit_value(value: int, a_cap: int, k_cap: int) -> tuple[int, int] | None:
    """Return an (A, K) with |2^A - 3^K| = value on the bounded grid, or None."""
    for a_exp in range(0, a_cap + 1):
        power_two = 2**a_exp
        for k_exp in range(0, k_cap + 1):
            if abs(power_two - 3**k_exp) == value:
                return (a_exp, k_exp)
    return None


def v2_positive(value: int) -> int:
    """Return v_2(value) for a positive integer."""
    if value <= 0:
        raise ValueError("v2_positive requires a positive integer")
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def power_two_coset(seed: int, modulus: int) -> frozenset[int]:
    """Return the exact coset seed*<2> in (Z/modulus Z)^*."""
    if modulus < 3 or modulus % 2 == 0 or gcd(seed, modulus) != 1:
        raise ValueError("coset requires an odd modulus and a unit seed")
    start = seed % modulus
    value = start
    seen: set[int] = set()
    while value not in seen:
        seen.add(value)
        value = 2 * value % modulus
    if value != start:
        raise AssertionError("unit orbit did not close at its starting point")
    return frozenset(seen)


def syracuse_arrival(start: int, word: tuple[int, ...]) -> int | None:
    """Return the odd arrival when ``start`` follows ``word``, else None."""
    if start <= 0 or start % 2 == 0:
        return None
    value = start
    for expected in word:
        numerator = 3 * value + 1
        actual = v2_positive(numerator)
        if actual != expected:
            return None
        value = numerator // (2**actual)
        if value % 2 == 0:
            raise AssertionError("Syracuse arrival must be odd")
    return value


def main() -> None:
    parser = evidence_parser(
        "Probe exact arithmetic pricing the L566 rung quantifiers and finite "
        "depth-to-rung interface specimens; no windowed-minimum or orbit "
        "theorem is asserted."
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="optional JSON transcript destination; omitted, nothing is written",
    )
    parser.add_argument(
        "--activate-mutant",
        choices=(
            "supply_exponent",
            "coset_label",
            "conductor",
            "odd_exponent",
            "transport_inverse",
            "pooled_signs",
            "ceiling_floor",
            "signs_always_split",
            "reduced_is_s_unit",
        ),
        help="deliberately assert one known-false mutant; the run must fail",
    )
    arguments = parser.parse_args()

    checker = Checker()
    checks: dict[str, bool] = {}
    witnesses: dict[str, Any] = {}

    def check(name: str, condition: bool, detail: str = "") -> bool:
        exact_condition = bool(condition)
        checks[name] = exact_condition
        return checker.check(name, exact_condition, detail)

    # A. Pointwise deficit floor -------------------------------------------------
    depth_cap = 10_000 if arguments.quick else 100_000
    pointwise_floor = all(
        3 * (a + 1) < 5 * a**3 for a in range(2, depth_cap + 1)
    )
    all_a_domination_shadow = all(
        5 * a**3 >= 20 * a > 3 * a + 3
        for a in range(2, depth_cap + 1)
    )
    check(
        f"A: 3/(5a^3) < 1/(a+1), 2<=a<={depth_cap}",
        pointwise_floor and all_a_domination_shadow,
    )
    check(
        "A boundary: comparison reverses at a=1",
        Fraction(3, 5) > Fraction(1, 2),
    )

    # B. Aggregate contrast -----------------------------------------------------
    telescope_cap = 300 if arguments.quick else 1_000
    majorant_termwise = all(
        (a - 1) * a * (a + 1) < a**3
        for a in range(2, depth_cap + 1)
    )
    telescoped = sum(
        (Fraction(1, (a - 1) * a * (a + 1))
         for a in range(2, telescope_cap + 1)),
        Fraction(0),
    )
    telescoped_formula = (
        Fraction(1, 4)
        - Fraction(1, 2 * telescope_cap * (telescope_cap + 1))
    )
    actual_supply_partial = sum(
        (Fraction(3, 5 * a**3) for a in range(2, telescope_cap + 1)),
        Fraction(0),
    )
    check(
        "B supply: cubic terms lie below the telescoping majorant",
        majorant_termwise,
    )
    check(
        "B supply: finite telescoping identity is exact",
        telescoped == telescoped_formula,
    )
    check(
        "B supply: partial sum is below 3/20",
        actual_supply_partial
        < Fraction(3, 5) * telescoped
        < Fraction(3, 20),
    )
    witnesses["supply_partial"] = {
        "cap": telescope_cap,
        "actual": fraction_text(actual_supply_partial),
        "majorant": fraction_text(Fraction(3, 5) * telescoped),
        "infinite_majorant": "3/20",
    }

    block_cap = 8 if arguments.quick else 12
    blocks = {k: demand_block(k) for k in range(1, block_cap + 1)}
    # There are 2^k terms in block k, each >= 1/2^(k+1); hence each block >= 1/2.
    check(
        f"B demand: dyadic blocks k=1..{block_cap} each sum to at least 1/2",
        all(block >= Fraction(1, 2) for block in blocks.values()),
    )
    # The benchmark legs accumulate the SCANNED blocks; no block count is
    # assumed and no closed form substitutes for the summation.
    benchmark_witnesses: dict[str, Any] = {}
    for benchmark in (1, 3, 5):
        accumulated = Fraction(0)
        blocks_used = 0
        for k in range(1, block_cap + 1):
            accumulated += blocks[k]
            blocks_used = k
            if accumulated > benchmark:
                break
        benchmark_witnesses[str(benchmark)] = {
            "blocks_used": blocks_used,
            "last_depth": 2 ** (blocks_used + 1) - 1,
            "accumulated_demand": fraction_text(accumulated),
        }
        check(
            f"B demand: scanned blocks k=1..{blocks_used} exceed benchmark "
            f"{benchmark} while supply stays below 3/20",
            accumulated > benchmark
            and actual_supply_partial < Fraction(3, 20),
        )
    witnesses["demand_blocks"] = {
        str(k): fraction_text(block) for k, block in blocks.items()
    }
    witnesses["demand_benchmarks"] = benchmark_witnesses

    # C. Q3 ratio and orbit-uniform constant arithmetic -------------------------
    ratio_monotone = all(
        (a + 1) ** 4 > a**3 * (a + 2)
        for a in range(2, depth_cap)
    )
    # The cross-product difference is 2a^3+6a^2+4a+1 > 0.
    monotone_symbolic_shadow = all(
        2 * a**3 + 6 * a**2 + 4 * a + 1 > 0
        for a in range(2, depth_cap)
    )
    check(
        f"C: r(a)=5a^3/(3(a+1)) is strictly increasing through {depth_cap}",
        ratio_monotone and monotone_symbolic_shadow,
    )
    check(
        "C: r(3)>10 exactly",
        Fraction(5 * 3**3, 3 * (3 + 1)) > 10,
    )
    ratio_witnesses: dict[str, int] = {}
    for constant in (10**2, 10**4, 10**8):
        witness = smallest_ratio_witness(constant)
        ratio_witnesses[str(constant)] = witness
        check(
            f"C: least witness a for r(a)>{constant} is exact",
            5 * witness**3 > 3 * constant * (witness + 1)
            and (
                witness == 2
                or 5 * (witness - 1) ** 3
                <= 3 * constant * witness
            ),
        )
    witnesses["ratio_witnesses"] = ratio_witnesses

    # D. Q2 finite-exception accounting and quantifier-order calibration --------
    exception_universe = list(range(2, 10 if arguments.quick else 13))
    exception_accounting = True
    for mask in range(1 << len(exception_universe)):
        subset = [
            a for bit, a in enumerate(exception_universe)
            if mask & (1 << bit)
        ]
        removed_demand = sum(
            (Fraction(1, a + 1) for a in subset),
            Fraction(0),
        )
        removed_supply = sum(
            (Fraction(3, 5 * a**3) for a in subset),
            Fraction(0),
        )
        exception_accounting = (
            exception_accounting
            and removed_demand <= Fraction(len(subset), 3)
            and removed_supply < Fraction(3, 20)
        )
    check(
        "D: every scanned exceptional subset obeys demand<=|E|/3 "
        "and supply slack<3/20",
        exception_accounting,
    )

    # This is a logical finite model, explicitly not an orbit or coset feed.
    # Two cofinal-support proxies need not share any rung, while the complement
    # of a fixed finite exceptional set meets both far out.
    horizon = 64 if arguments.quick else 256
    start = 16
    even_support = {a for a in range(start, horizon) if a % 2 == 0}
    odd_support = {a for a in range(start, horizon) if a % 2 == 1}
    finite_exceptions = {2, 3, 5, 8, 13, 21}
    no_common_rung = not (even_support & odd_support)
    cofinite_hits_both = bool(
        (even_support - finite_exceptions)
        and (odd_support - finite_exceptions)
    )
    check(
        "D calibration: unboundedness proxies have no common fixed rung",
        no_common_rung,
    )
    check(
        "D calibration: a fixed finite exceptional set cannot cover either tail",
        cofinite_hits_both,
    )
    witnesses["quantifier_calibration"] = {
        "horizon": horizon,
        "even_support_size": len(even_support),
        "odd_support_size": len(odd_support),
        "common_size": len(even_support & odd_support),
        "finite_exception_max": max(finite_exceptions),
    }

    # E. RIDER-fence arithmetic, certified for all exponents --------------------
    # E1.  3^{2k_1} is never |2^A - 3^K|, for every A,K>=0 and every k_1>=1.
    #      K>=1: 3 divides 3^K and 3^{2k_1}, so 3 would divide 2^A.
    #      K=0 : |2^A - 1| = 9^{k_1}.  A<=2 gives 0,1,3, none a power of 9;
    #            A>=3 gives 7 mod 8 while every 9^{k_1} is 1 mod 8.
    residue_cap = 200 if arguments.quick else 600
    branch_k_positive = all(
        pow(2, a_exp, 3) != 0 for a_exp in range(0, residue_cap + 1)
    )
    branch_small_a = all(
        abs(2**a_exp - 1) not in {9**k1 for k1 in range(1, 20)}
        for a_exp in range(0, 3)
    )
    branch_large_a = all(
        (2**a_exp - 1) % 8 == 7 for a_exp in range(3, residue_cap + 1)
    ) and all(pow(9, k1, 8) == 1 for k1 in range(1, residue_cap + 1))
    check(
        "E1 certificate: K>=1 branch -- 3 never divides a power of 2",
        branch_k_positive,
    )
    check(
        "E1 certificate: K=0, A<=2 branch -- 0,1,3 are not powers of 9",
        branch_small_a,
    )
    check(
        "E1 certificate: K=0, A>=3 branch -- 7 mod 8 against 1 mod 8",
        branch_large_a,
    )

    k1_cap = 4 if arguments.quick else 6
    a_cap = 36 if arguments.quick else 80
    k_cap = 24 if arguments.quick else 50
    s_unit_values: dict[int, tuple[int, int]] = {}
    for a_exp in range(0, a_cap + 1):
        power_two = 2**a_exp
        for k_exp in range(0, k_cap + 1):
            value = abs(power_two - 3**k_exp)
            if value >= 3 and value % 2 == 1:
                s_unit_values.setdefault(value, (a_exp, k_exp))
    conductor_nonintersection = all(
        3 ** (2 * k1) not in s_unit_values
        for k1 in range(1, k1_cap + 1)
    )
    check(
        "E1 cross-check: the bounded S-unit grid agrees with the certificate",
        conductor_nonintersection,
    )

    # E1 sharpness: the even exponent is load-bearing.  3 = |2^2 - 3^0| IS an
    # S-unit conductor, so the same statement at odd exponent 1 is false.
    odd_exponent_witness = is_s_unit_value(3, a_cap, k_cap)
    check(
        "E1 sharpness: 3^1 IS an S-unit conductor, so k_1>=1 cannot be dropped",
        odd_exponent_witness is not None,
    )
    witnesses["e1_sharpness"] = {
        "value": 3,
        "witness": odd_exponent_witness,
        "identity": "3=|2^2-3^0|",
    }

    # E2.  [<2>:<8>] = 3 modulo every 3^n with n>=2.  2 is a primitive root mod
    #      3^n by the lifting criterion (ord(2) mod 9 = 6 = phi(9) and
    #      2^{3-1} = 4 is not 1 mod 9), so |<2>| = 2*3^{n-1} and
    #      |<8>| = |<2^3>| = 2*3^{n-1}/gcd(3, 2*3^{n-1}) = 2*3^{n-2}.
    lift_criterion = (
        multiplicative_order(2, 3, 2) == 2
        and multiplicative_order(2, 9, 6) == 6
        and pow(2, 2, 9) != 1
    )
    check(
        "E2 certificate: 2 is a primitive root mod 3^n (lifting criterion)",
        lift_criterion,
    )

    order_checks = True
    preimage_checks = True
    f1_membership = True
    alias_five = True
    mutant_two_absent = True
    mutant_two_witness: dict[str, int] | None = None
    order_rows: list[dict[str, int]] = []
    for k1 in range(1, k1_cap + 1):
        modulus = 3 ** (2 * k1)
        phi = 2 * 3 ** (2 * k1 - 1)
        order_two = multiplicative_order(2, modulus, phi)
        order_eight = multiplicative_order(8, modulus, phi)
        order_checks = (
            order_checks
            and order_two == phi
            and order_eight == phi // 3
            and order_two == 3 * order_eight
        )
        order_rows.append(
            {
                "k1": k1,
                "modulus": modulus,
                "ord2": order_two,
                "ord8": order_eight,
            }
        )
        subgroup_eight: set[int] = set()
        value = 1
        for _ in range(order_eight):
            subgroup_eight.add(value)
            value = value * 8 % modulus
        order_checks = (
            order_checks
            and value == 1
            and len(subgroup_eight) == order_eight
        )
        # <8> is exactly the preimage of {+-1} mod 9: both have order
        # 2*3^{n-2} and 8 reduces to -1.  This is what makes the coset tests
        # below decidable at the single modulus 9, for every k_1 at once.
        preimage_eight = {
            unit for unit in range(1, modulus)
            if unit % 3 and unit % 9 in (1, 8)
        }
        preimage_checks = preimage_checks and preimage_eight == subgroup_eight
        for k2 in range(0, 16 if arguments.quick else 40):
            target = (
                pow(2, -1, modulus)
                * pow(8, -k2, modulus)
            ) % modulus
            # 2^-1 * 8^-k2 * 4^-1 = 8^-(k2+1), an identity, so the F1 target
            # lies in 4<8> at every (k_1, k_2) -- not a sampled coincidence.
            in_four = (
                target * pow(4, -1, modulus)
            ) % modulus == pow(8, -(k2 + 1), modulus)
            in_five = (
                target * pow(5, -1, modulus)
            ) % modulus in subgroup_eight
            in_two = (
                target * pow(2, -1, modulus)
            ) % modulus in subgroup_eight
            f1_membership = f1_membership and in_four
            alias_five = alias_five and in_five
            if in_two:
                mutant_two_absent = False
            elif mutant_two_witness is None:
                mutant_two_witness = {
                    "k1": k1,
                    "k2": k2,
                    "modulus": modulus,
                    "target": target,
                }

    check(
        "E2 cross-check: <8> has exact index 3 in <2> on the grid",
        order_checks,
    )
    check(
        "E2 certificate: <8> is exactly the preimage of {+-1} mod 9",
        preimage_checks,
    )
    check(
        "E F1 grid: rep(2^-1*8^-k2)/4 equals 8^-(k2+1), so the target is in 4<8>",
        f1_membership,
    )
    # 5/4 = 5*7 = 35 = -1 mod 9 lands in the preimage, so 5<8> = 4<8> at EVERY
    # modulus 3^n, n>=2; 2/4 = 14 = 5 mod 9 does not, so 2<8> is distinct.
    coset_decider = (
        5 * pow(4, -1, 9) % 9 in (1, 8)
        and 2 * pow(4, -1, 9) % 9 not in (1, 8)
    )
    check(
        "E control audit: 5<8> aliases 4<8> at every 3^n (5/4 = -1 mod 9)",
        alias_five and coset_decider,
    )
    check(
        "E corrected coset mutant: target never lies in 2<8> (2/4 = 5 mod 9)",
        mutant_two_absent and mutant_two_witness is not None,
    )
    witnesses["orders"] = order_rows
    witnesses["corrected_coset_mutant"] = mutant_two_witness
    witnesses["coset_decider_mod_9"] = {
        "5/4": 5 * pow(4, -1, 9) % 9,
        "2/4": 2 * pow(4, -1, 9) % 9,
        "preimage": [1, 8],
    }

    # F. Finite typed ladder-side specimens for the weld interface --------------
    # The exponent pairs below are independently evaluated from D=|2^A-3^K|.
    # They are finite specimens in L568's stated TYPE, not a verification of its
    # author-recorded rung table or generation/transport theorem.  In particular,
    # b_specimen is an explicit input to the displayed class formula and is not
    # asserted to equal an unfiled ladder label b_k.
    rung_specs = (
        (5, 3, 1, 0),
        (8, 5, 5, 1),
        (19, 12, 13, 2),
        (27, 17, 7153, 3),
    )  # (A, K, D_previous, b_specimen)
    bounded_s_unit_pairs: set[tuple[int, int, int]] = set()
    bounded_s_unit_values: set[int] = set()
    for a_exp in range(0, 28):
        for k_exp in range(0, 18):
            conductor = abs(2**a_exp - 3**k_exp)
            if conductor >= 3 and conductor % 2 == 1:
                bounded_s_unit_pairs.add((a_exp, k_exp, conductor))
                bounded_s_unit_values.add(conductor)

    typed_domain_ok = True
    rung_records: list[dict[str, Any]] = []
    sign_split_plus: frozenset[int] | None = None
    sign_split_minus: frozenset[int] | None = None
    transport_correct: frozenset[int] | None = None
    transport_without_inverse: frozenset[int] | None = None
    for rung_index, (a_exp, k_exp, previous, b_specimen) in enumerate(rung_specs):
        conductor = abs(2**a_exp - 3**k_exp)
        typed_domain_ok = (
            typed_domain_ok
            and (a_exp, k_exp, conductor) in bounded_s_unit_pairs
            and conductor >= 3
            and conductor % 2 == 1
            and gcd(previous, conductor) == 1
        )
        inverse_previous = pow(previous, -1, conductor)
        unsigned_seed = (
            pow(3, b_specimen, conductor) * inverse_previous
        ) % conductor
        plus_class = power_two_coset(unsigned_seed, conductor)
        minus_class = frozenset((-value) % conductor for value in plus_class)
        typed_domain_ok = typed_domain_ok and all(
            gcd(value, conductor) == 1
            and (2 * value) % conductor in signed_class
            for signed_class in (plus_class, minus_class)
            for value in signed_class
        )
        rung_records.append(
            {
                "index": rung_index,
                "A": a_exp,
                "K": k_exp,
                "D": conductor,
                "D_previous": previous,
                "b_specimen": b_specimen,
                "plus_seed": unsigned_seed,
                "plus_size": len(plus_class),
                "plus_min_calibration": min(plus_class),
                "minus_size": len(minus_class),
                "minus_min_calibration": min(minus_class),
                "signs_distinct": plus_class != minus_class,
            }
        )
        if conductor == 7153:
            sign_split_plus, sign_split_minus = plus_class, minus_class
        if conductor == 5_077_565:
            transport_correct = plus_class
            # Mutation: delete the load-bearing (D_previous)^(-1) factor.
            transport_without_inverse = power_two_coset(
                pow(3, b_specimen, conductor),
                conductor,
            )

    check(
        "F: bounded S-unit specimens and signed transported classes are exact",
        typed_domain_ok
        and len(rung_records) == len(rung_specs)
        and all(row["plus_size"] == row["minus_size"] for row in rung_records),
    )
    witnesses["weld_ladder_specimens"] = {
        "scope": (
            "typed finite specimens only; minima are calibration and b_specimen "
            "is not asserted to be L568's unfiled b_k"
        ),
        "bounded_s_unit_pair_count": len(bounded_s_unit_pairs),
        "bounded_s_unit_value_count": len(bounded_s_unit_values),
        "rows": rung_records,
    }

    # G. Orbit-side depth events: exact sample tallies only.  None of these
    # finite orbits is asserted to be DEEP.
    orbit_steps = 256 if arguments.quick else 1_024
    orbit_depth_rows: list[dict[str, Any]] = []
    orbit_depth_exact = True
    for seed in (3, 7, 27, 31, 63, 127):
        value = seed
        depths: dict[int, int] = {}
        odd_events = 0
        for _ in range(orbit_steps):
            if value % 2:
                depth = v2_positive(value + 1)
                mantissa = (value + 1) // (2**depth)
                orbit_depth_exact = (
                    orbit_depth_exact
                    and mantissa % 2 == 1
                    and value + 1 == 2**depth * mantissa
                )
                depths[depth] = depths.get(depth, 0) + 1
                odd_events += 1
                value = (3 * value + 1) // 2
            else:
                value //= 2
        orbit_depth_rows.append(
            {
                "seed": seed,
                "steps": orbit_steps,
                "odd_events": odd_events,
                "max_depth": max(depths, default=0),
                "depth_tally": {str(key): depths[key] for key in sorted(depths)},
            }
        )
    check(
        "G orbit side: every sampled d(x)=v2(x+1) event reconstructs x+1",
        orbit_depth_exact and all(row["odd_events"] > 0 for row in orbit_depth_rows),
    )
    witnesses["orbit_depth_events"] = {
        "scope": "finite sample T-orbits; no sampled orbit is asserted DEEP",
        "rows": orbit_depth_rows,
    }

    # H. L543(e)'s exact per-demand ceiling.  This is not inferred from the
    # orbit samples: enumerate starts in each dyadic block directly.
    supply_words = (
        (1,),
        (2,),
        (3,),
        (1, 1),
        (1, 2),
        (2, 1),
        (2, 2),
        (1, 1, 1),
    )
    block_last = 8 if arguments.quick else 10
    supply_rows: list[dict[str, Any]] = []
    supply_ceiling_ok = True
    for word in supply_words:
        budget = sum(word)
        for scale in range(1, 4):
            for arrival_residue in range(1, 2**scale, 2):
                for block in range(3, block_last + 1):
                    count = 0
                    for start_value in range(2**block + 1, 2 ** (block + 1), 2):
                        arrival = syracuse_arrival(start_value, word)
                        if (
                            arrival is not None
                            and arrival % (2**scale) == arrival_residue
                        ):
                            count += 1
                    ceiling = (
                        2 ** (block - budget - scale)
                        if budget + scale <= block
                        else 1
                    )
                    supply_ceiling_ok = supply_ceiling_ok and count <= ceiling
                    supply_rows.append(
                        {
                            "word": list(word),
                            "E": budget,
                            "l": scale,
                            "c": arrival_residue,
                            "j": block,
                            "count": count,
                            "ceiling": ceiling,
                        }
                    )
    strict_ceiling_witness = next(
        (row for row in supply_rows if row["count"] < row["ceiling"]),
        None,
    )
    check(
        "H supply: every enumerated fixed word/arrival fiber obeys L543(e)'s ceiling",
        supply_ceiling_ok and strict_ceiling_witness is not None,
    )
    witnesses["realizer_supply_ceiling"] = {
        "rows_checked": len(supply_rows),
        "block_last": block_last,
        "strict_witness": strict_ceiling_witness,
        "scope": "ceiling only; a strict/empty fiber supplies no floor",
    }

    # I. Rung and sign dependence of the bound predicate over the computed
    # domain.  This asserts VARIATION, never a bound: the minima below are
    # calibration instruments, exactly as the route card fences them.
    plus_minima = [row["plus_min_calibration"] for row in rung_records]
    signed_disagreements = [
        (row["D"], row["plus_min_calibration"], row["minus_min_calibration"])
        for row in rung_records
        if row["plus_min_calibration"] != row["minus_min_calibration"]
    ]
    rung_dependence = len(set(plus_minima)) > 1
    sign_dependence = bool(signed_disagreements)
    check(
        "I: the plus-side calibration minima vary across the computed rungs",
        rung_dependence,
    )
    check(
        "I: the two signs' calibration minima differ at some computed rung",
        sign_dependence,
    )
    witnesses["rung_and_sign_dependence"] = {
        "scope": (
            "variation only; no minimum is bounded and no reading is asserted "
            "sufficient"
        ),
        "plus_minima": plus_minima,
        "signed_disagreements": signed_disagreements,
    }

    # I2. L568 (BOTH SIGNS) splits twin from plus data exactly when -1 is not in
    # <2> mod D.  Both cases occur among the specimens, so the clause may not be
    # read as unconditional sign separation.
    both_signs_condition_rows = []
    both_signs_condition_ok = True
    for row in rung_records:
        conductor = row["D"]
        minus_one_present = (conductor - 1) in power_two_coset(1, conductor)
        both_signs_condition_ok = both_signs_condition_ok and (
            row["signs_distinct"] != minus_one_present
        )
        both_signs_condition_rows.append(
            {
                "D": conductor,
                "minus_one_in_two_group": minus_one_present,
                "signs_distinct": row["signs_distinct"],
            }
        )
    both_cases_occur = (
        any(row["signs_distinct"] for row in rung_records)
        and any(not row["signs_distinct"] for row in rung_records)
    )
    check(
        "I2: signs split exactly when -1 is outside <2>, and both cases occur",
        both_signs_condition_ok and both_cases_occur,
    )
    witnesses["both_signs_condition"] = {
        "scope": "the clause's own iff-condition, checked at the specimens",
        "rows": both_signs_condition_rows,
    }

    # I3. (W-DOM)'s conductor type against the reduced S-unit family the one
    # carried route lands in.  The pivot word and d_P are CITED from
    # L567/routes/exchange_weld; only their relation to |2^A - 3^K| is derived,
    # on the card's declared grid A <= 200, K <= 130 -- a bounded-grid
    # specimen; no all-exponent claim is made (Baker/EIM fenced per L544(d)).
    wide_s_unit_values: set[int] = set()
    for a_exp in range(0, 201):
        power_two = 2**a_exp
        for k_exp in range(0, 131):
            wide_s_unit_values.add(abs(power_two - 3**k_exp))
    exchange_pivot = (2, 2, 1, 2, 1, 2, 2, 1, 2)
    exchange_reduced_conductor = 2617
    pivot_raw = abs(2 ** sum(exchange_pivot) - 3 ** len(exchange_pivot))
    pivot_reduction = (
        pivot_raw // exchange_reduced_conductor
        if pivot_raw % exchange_reduced_conductor == 0
        else None
    )
    ladder_19_12 = abs(2**19 - 3**12)
    reduced_family_distinct = (
        pivot_reduction is not None
        and pivot_reduction != 1
        and pivot_raw in wide_s_unit_values
        and exchange_reduced_conductor not in wide_s_unit_values
        and gcd(exchange_reduced_conductor, ladder_19_12) == 1
    )
    check(
        "I3: the route's reduced conductor is outside (W-DOM)'s unreduced "
        "S-unit type on the declared grid",
        reduced_family_distinct,
    )
    witnesses["reduced_conductor_family"] = {
        "scope": (
            "bounded-grid specimen only (A <= 200, K <= 130); no all-exponent "
            "claim is made, since one would ride the Baker/EIM fence of "
            "L544(d)"
        ),
        "pivot": list(exchange_pivot),
        "pivot_raw_s_unit": pivot_raw,
        "reduced_conductor": exchange_reduced_conductor,
        "reduction_factor": pivot_reduction,
        "ladder_19_12_conductor": ladder_19_12,
        "gcd_with_ladder_rung": gcd(exchange_reduced_conductor, ladder_19_12),
    }

    # J. Mutations: each false condition is rejected inside the green run -------
    tampered_supply_bound = sum(
        (Fraction(3, 5 * a**2) for a in range(2, 4)),
        Fraction(0),
    ) < Fraction(3, 20)
    tampered_coset_claim = not mutant_two_absent
    tampered_conductor_claim = 5 not in s_unit_values
    tampered_odd_exponent_claim = odd_exponent_witness is None
    tampered_transport_claim = (
        transport_correct is not None
        and transport_correct == transport_without_inverse
    )
    tampered_pooled_signs_claim = (
        sign_split_plus is not None
        and sign_split_plus == sign_split_minus
    )
    tampered_ceiling_floor_claim = all(
        row["count"] >= row["ceiling"] for row in supply_rows
    )
    tampered_signs_always_split = all(
        row["signs_distinct"] for row in rung_records
    )
    tampered_reduced_is_s_unit = (
        exchange_reduced_conductor in wide_s_unit_values
    )
    check(
        "mutation control: exponent-two supply does not satisfy the 3/20 bound",
        pointwise_floor and not tampered_supply_bound,
    )
    check(
        "mutation control: replacing 4<8> by 2<8> is rejected",
        f1_membership and not tampered_coset_claim,
    )
    check(
        "mutation control: '5 is never an S-unit conductor' is rejected",
        conductor_nonintersection and not tampered_conductor_claim,
    )
    check(
        "mutation control: dropping the even exponent to '3^n is never an "
        "S-unit conductor' is rejected",
        conductor_nonintersection and not tampered_odd_exponent_claim,
    )
    check(
        "mutation control: deleting (D_previous)^(-1) changes a transported class",
        typed_domain_ok
        and transport_correct is not None
        and transport_without_inverse is not None
        and not tampered_transport_claim,
    )
    check(
        "mutation control: pooling signs identifies two distinct classes",
        typed_domain_ok
        and sign_split_plus is not None
        and sign_split_minus is not None
        and not tampered_pooled_signs_claim,
    )
    check(
        "mutation control: the L543(e) ceiling cannot be asserted as a floor",
        supply_ceiling_ok
        and strict_ceiling_witness is not None
        and not tampered_ceiling_floor_claim,
    )
    check(
        "mutation control: 'the two signs always split' is rejected",
        both_signs_condition_ok and not tampered_signs_always_split,
    )
    check(
        "mutation control: 'the route's reduced conductor is itself an S-unit "
        "conductor' is rejected",
        reduced_family_distinct and not tampered_reduced_is_s_unit,
    )
    witnesses["mutations"] = {
        "supply_exponent_two_partial_a_2_to_3": fraction_text(
            sum(
                (Fraction(3, 5 * a**2) for a in range(2, 4)),
                Fraction(0),
            )
        ),
        "supply_bound": "3/20",
        "s_unit_5_witness": {
            "A": 3,
            "K": 1,
            "identity": "5=|2^3-3^1|",
        },
        "s_unit_3_witness": {
            "A": 2,
            "K": 0,
            "identity": "3=|2^2-3^0|",
        },
        "transport_inverse_witness": {
            "D": 5_077_565,
            "correct_min_calibration": (
                min(transport_correct) if transport_correct is not None else None
            ),
            "without_inverse_min_calibration": (
                min(transport_without_inverse)
                if transport_without_inverse is not None
                else None
            ),
        },
        "pooled_sign_witness": {
            "D": 7153,
            "plus_min_calibration": (
                min(sign_split_plus) if sign_split_plus is not None else None
            ),
            "minus_min_calibration": (
                min(sign_split_minus) if sign_split_minus is not None else None
            ),
        },
        "ceiling_not_floor_witness": strict_ceiling_witness,
    }

    activated_conditions = {
        "supply_exponent": tampered_supply_bound,
        "coset_label": tampered_coset_claim,
        "conductor": tampered_conductor_claim,
        "odd_exponent": tampered_odd_exponent_claim,
        "transport_inverse": tampered_transport_claim,
        "pooled_signs": tampered_pooled_signs_claim,
        "ceiling_floor": tampered_ceiling_floor_claim,
        "signs_always_split": tampered_signs_always_split,
        "reduced_is_s_unit": tampered_reduced_is_s_unit,
    }
    if arguments.activate_mutant is not None:
        check(
            f"ACTIVATED MUTANT {arguments.activate_mutant} (must fail)",
            activated_conditions[arguments.activate_mutant],
        )

    payload = {
        "scope": (
            "finite exact arithmetic, typed weld specimens, and all-exponent "
            "certificates for the two RIDER fence facts; no constructed R, "
            "orbit incidence, lower bound, margin, or conductor weld"
        ),
        "quick": bool(arguments.quick),
        "activated_mutant": arguments.activate_mutant,
        "checks": checks,
        "witnesses": witnesses,
        "verdict": "pass" if checker.passed else "fail",
    }
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        print(f"JSON transcript: {arguments.output}")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
