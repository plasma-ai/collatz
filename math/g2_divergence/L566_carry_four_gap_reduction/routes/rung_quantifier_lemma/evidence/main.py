#!/usr/bin/env python3
"""Finite evidence for the L566 rung-quantifier determination.

This driver checks only arithmetic used to *price* Q1/Q2F/Q3U and the two
arithmetic facts L566 (RIDER) and L567 (RIDER) state about L548's conductor
fence.  It does not prove a windowed-minimum bound, an orbit-incidence
statement, a conductor weld, or permission to spend L544's quarantined margin.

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


def main() -> None:
    parser = evidence_parser(
        "Probe the exact arithmetic that prices the L566 rung quantifiers; "
        "no windowed-minimum or orbit theorem is asserted."
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="optional JSON transcript destination; omitted, nothing is written",
    )
    parser.add_argument(
        "--activate-mutant",
        choices=("supply_exponent", "coset_label", "conductor", "odd_exponent"),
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

    # F. Mutations: each false condition is rejected inside the green run -------
    tampered_supply_bound = sum(
        (Fraction(3, 5 * a**2) for a in range(2, 4)),
        Fraction(0),
    ) < Fraction(3, 20)
    tampered_coset_claim = not mutant_two_absent
    tampered_conductor_claim = 5 not in s_unit_values
    tampered_odd_exponent_claim = odd_exponent_witness is None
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
    }

    activated_conditions = {
        "supply_exponent": tampered_supply_bound,
        "coset_label": tampered_coset_claim,
        "conductor": tampered_conductor_claim,
        "odd_exponent": tampered_odd_exponent_claim,
    }
    if arguments.activate_mutant is not None:
        check(
            f"ACTIVATED MUTANT {arguments.activate_mutant} (must fail)",
            activated_conditions[arguments.activate_mutant],
        )

    payload = {
        "scope": (
            "finite exact arithmetic plus all-exponent certificates for the "
            "two RIDER fence facts; no orbit incidence, lower bound, margin, "
            "or conductor weld"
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
