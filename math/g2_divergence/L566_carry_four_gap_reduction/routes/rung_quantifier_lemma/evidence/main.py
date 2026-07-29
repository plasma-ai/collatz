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

The reduction-stability leg exhausts positive pivot words with length at most
9 and budget at most 24 (at most 7 and 18 under ``--quick``), always evaluating
the recorded (19,12)-pivot word separately.  It computes every reduced
conductor, the full gcd census against four ladder conductors, the sign-split
condition before and after reduction, unit-label lifts, and the recorded Euler
certificate.  This finite leg refutes two proposed calibration assumptions:
reduced labels need not lack unreduced unit avatars, and the two conductor
families are not systematically coprime on the grid.

A repetition-invariance group then proves the carry concatenation law on a
fixed sub-grid and checks that the reduced pair (d_P, c'_P) and the label
orbit are invariants of each grid word's primitive root: c_P and D_P acquire
the same positive geometric multiplier, the ladder-equality stratum is
exhibited as pure repetition orbits, and one named off-grid square realizes
equality at the (19,12) specimen.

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
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb, gcd
from pathlib import Path
from typing import Any, Iterator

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


def positive_compositions(
    total: int,
    length: int,
) -> Iterator[tuple[int, ...]]:
    """Yield every positive composition of ``total`` into ``length`` parts."""
    if length == 1:
        yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in positive_compositions(total - first, length - 1):
            yield (first,) + tail


def exchange_words(
    length_cap: int,
    budget_cap: int,
) -> Iterator[tuple[int, ...]]:
    """Yield the declared exchange-pivot grid deterministically."""
    for length in range(1, length_cap + 1):
        for budget in range(length, budget_cap + 1):
            yield from positive_compositions(budget, length)


def exchange_word_data(
    word: tuple[int, ...],
) -> tuple[int, int, int, int]:
    """Return (p,A,c_P,D_P) in the exchange-weld page's convention."""
    length = len(word)
    budget = 0
    carry = 0
    for index, letter in enumerate(word):
        carry += 3 ** (length - index - 1) * 2**budget
        budget += letter
    return length, budget, carry, 2**budget - 3**length


def factor_integer(value: int) -> dict[int, int]:
    """Factor a positive integer by exact trial division."""
    if value < 1:
        raise ValueError("factor_integer requires a positive integer")
    answer: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            answer[divisor] = answer.get(divisor, 0) + 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        answer[value] = answer.get(value, 0) + 1
    return answer


def euler_phi(value: int) -> int:
    """Euler phi from an exact factorization."""
    answer = value
    for prime in factor_integer(value):
        answer = answer // prime * (prime - 1)
    return answer


@lru_cache(maxsize=None)
def exact_two_order(modulus: int) -> int:
    """Return ord_modulus(2) for an odd modulus >= 3."""
    if modulus < 3 or modulus % 2 == 0:
        raise ValueError("exact_two_order requires an odd modulus >= 3")
    order = euler_phi(modulus)
    for prime in factor_integer(order):
        while order % prime == 0 and pow(2, order // prime, modulus) == 1:
            order //= prime
    if pow(2, order, modulus) != 1:
        raise AssertionError("order reduction failed")
    return order


@lru_cache(maxsize=None)
def minus_one_in_two_group(modulus: int) -> bool | None:
    """Return whether -1 is in <2>; modulus 1 is outside L568 and gives None."""
    if modulus == 1:
        return None
    order = exact_two_order(modulus)
    return order % 2 == 0 and pow(2, order // 2, modulus) == modulus - 1


def unit_lifts(residue: int, reduced: int, raw: int) -> list[int]:
    """List raw-unit representatives over one residue modulo ``reduced``."""
    if raw % reduced:
        raise ValueError("reduced modulus must divide the raw modulus")
    return [
        candidate
        for candidate in range(residue % reduced, raw, reduced)
        if gcd(candidate, raw) == 1
    ]


def word_primitive_root(
    word: tuple[int, ...],
) -> tuple[tuple[int, ...], int]:
    """Return the shortest Q and the r >= 1 with ``word == Q * r``."""
    length = len(word)
    for period in range(1, length):
        if length % period == 0 and word[:period] * (length // period) == word:
            return word[:period], length // period
    return word, 1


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
            "no_unreduced_avatar",
            "conductor_families_coprime",
            "reduction_preserves_split",
            "euler_target_in_family",
            "repetition_changes_reduced_conductor",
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

    # J. Reduction-stability of the exchange-weld conductor --------------------
    # This is a complete finite word grid, not an all-word theorem.  The pivot
    # is evaluated explicitly in both modes but is not double-counted when it
    # already belongs to the default grid.
    exchange_length_cap, exchange_budget_cap = (
        (7, 18) if arguments.quick else (9, 24)
    )
    exchange_word_count_expected = sum(
        comb(budget - 1, length - 1)
        for length in range(1, exchange_length_cap + 1)
        for budget in range(length, exchange_budget_cap + 1)
    )
    ladder_conductors = (5, 13, 7_153, 5_077_565)
    reduced_conductor_frequency: Counter[int] = Counter()
    reduction_factor_frequency: Counter[int] = Counter()
    overlap_histograms = {
        conductor: Counter() for conductor in ladder_conductors
    }
    nondegenerate_overlap_histograms = {
        conductor: Counter() for conductor in ladder_conductors
    }
    overlap_witnesses: dict[int, dict[str, Any]] = {}
    equality_witnesses: dict[int, dict[str, Any]] = {}
    sign_pattern_frequency: Counter[str] = Counter()
    exchange_word_count = 0
    exchange_nondegenerate_count = 0
    genuine_reduction_count = 0
    same_integer_label_lift_count = 0
    least_residue_label_lift_count = 0
    sign_flip_count = 0
    all_reduced_labels_units = True
    projection_direction_ok = True
    same_integer_label_lift_witness: dict[str, Any] | None = None
    same_integer_label_nonunit_witness: dict[str, Any] | None = None
    sign_flip_witness: dict[str, Any] | None = None

    def exchange_record(
        word: tuple[int, ...],
        carry: int,
        raw: int,
        common: int,
        reduced: int,
        normalized_carry: int,
        raw_status: bool | None,
        reduced_status: bool | None,
        cofactor_status: bool | None,
    ) -> dict[str, Any]:
        """Compact exact witness row for the exchange census."""
        return {
            "word": list(word),
            "p": len(word),
            "A": sum(word),
            "c_P": carry,
            "raw_D": raw,
            "gcd": common,
            "d_P": reduced,
            "c_prime": normalized_carry,
            "raw_minus_one_in_two_group": raw_status,
            "reduced_minus_one_in_two_group": reduced_status,
            "cofactor_minus_one_in_two_group": cofactor_status,
        }

    for exchange_word in exchange_words(
        exchange_length_cap,
        exchange_budget_cap,
    ):
        _, exchange_budget, exchange_carry, exchange_signed_raw = (
            exchange_word_data(exchange_word)
        )
        exchange_raw = abs(exchange_signed_raw)
        exchange_common = gcd(exchange_carry, exchange_raw)
        exchange_reduced = exchange_raw // exchange_common
        exchange_c_prime = exchange_carry // exchange_common
        exchange_word_count += 1
        exchange_nondegenerate_count += int(exchange_reduced >= 3)
        reduced_conductor_frequency[exchange_reduced] += 1
        reduction_factor_frequency[exchange_common] += 1
        all_reduced_labels_units = (
            all_reduced_labels_units
            and gcd(exchange_c_prime, exchange_reduced) == 1
        )

        exchange_raw_status = minus_one_in_two_group(exchange_raw)
        exchange_reduced_status = minus_one_in_two_group(exchange_reduced)
        exchange_cofactor_status = minus_one_in_two_group(exchange_common)
        status_key = (
            f"raw:{exchange_raw_status}"
            f"/reduced:{exchange_reduced_status}"
            f"/cofactor:{exchange_cofactor_status}"
        )
        sign_pattern_frequency[status_key] += 1
        # Projection sends 2^e=-1 mod raw_D to the same equality mod d_P.
        if exchange_reduced >= 3:
            projection_direction_ok = projection_direction_ok and not (
                exchange_raw_status is True
                and exchange_reduced_status is not True
            )

        record = exchange_record(
            exchange_word,
            exchange_carry,
            exchange_raw,
            exchange_common,
            exchange_reduced,
            exchange_c_prime,
            exchange_raw_status,
            exchange_reduced_status,
            exchange_cofactor_status,
        )
        for ladder_conductor in ladder_conductors:
            overlap = gcd(exchange_reduced, ladder_conductor)
            overlap_histograms[ladder_conductor][overlap] += 1
            if exchange_reduced >= 3:
                nondegenerate_overlap_histograms[ladder_conductor][
                    overlap
                ] += 1
            if overlap > 1:
                overlap_witnesses.setdefault(ladder_conductor, record)
            if exchange_reduced == ladder_conductor:
                equality_witnesses.setdefault(ladder_conductor, record)

        genuine_reduction = exchange_common > 1 and exchange_reduced >= 3
        if genuine_reduction:
            genuine_reduction_count += 1
            if exchange_raw_status != exchange_reduced_status:
                sign_flip_count += 1
                if sign_flip_witness is None:
                    sign_flip_witness = record

            # The m=1 label is a unit at raw_D whenever c'_P is.  Its
            # reduction is exactly the exchange label at d_P because 2 is a
            # unit at both odd moduli.
            same_integer_lift = gcd(exchange_c_prime, exchange_raw) == 1
            if same_integer_lift:
                same_integer_label_lift_count += 1
                if same_integer_label_lift_witness is None:
                    raw_label = (
                        -exchange_c_prime
                        * pow(2, -exchange_budget, exchange_raw)
                    ) % exchange_raw
                    reduced_label = (
                        -exchange_c_prime
                        * pow(2, -exchange_budget, exchange_reduced)
                    ) % exchange_reduced
                    same_integer_label_lift_witness = {
                        **record,
                        "m": 1,
                        "raw_label": raw_label,
                        "reduced_label": reduced_label,
                        "raw_label_reduces_correctly": (
                            raw_label % exchange_reduced == reduced_label
                        ),
                    }
            elif same_integer_label_nonunit_witness is None:
                same_integer_label_nonunit_witness = record

            least_residue_label = (
                -exchange_c_prime
                * pow(2, -exchange_budget, exchange_reduced)
            ) % exchange_reduced
            if gcd(least_residue_label, exchange_raw) == 1:
                least_residue_label_lift_count += 1

    exchange_grid_complete = (
        exchange_word_count == exchange_word_count_expected
    )
    systematic_coprimality = all(
        all(overlap == 1 for overlap in histogram)
        for histogram in overlap_histograms.values()
    )

    exchange_pivot_word = (2, 2, 1, 2, 1, 2, 2, 1, 2)
    pivot_p, pivot_budget, pivot_carry, pivot_signed_raw = exchange_word_data(
        exchange_pivot_word
    )
    pivot_raw = abs(pivot_signed_raw)
    pivot_common = gcd(pivot_carry, pivot_raw)
    pivot_reduced = pivot_raw // pivot_common
    pivot_c_prime = pivot_carry // pivot_common
    pivot_convention_ok = (
        pivot_p == 9
        and pivot_budget == 15
        and pivot_carry == 81_725
        and pivot_raw == 13_085
        and pivot_common == 5
        and pivot_reduced == 2_617
    )
    pivot_label = (
        -pivot_c_prime * pow(2, -pivot_budget, pivot_reduced)
    ) % pivot_reduced
    pivot_unit_lifts = unit_lifts(pivot_label, pivot_reduced, pivot_raw)
    pivot_raw_cosets = {
        power_two_coset(lift, pivot_raw) for lift in pivot_unit_lifts
    }
    pivot_avatar_ok = (
        pivot_label == 2_016
        and pivot_unit_lifts == [2_016, 4_633, 9_867, 12_484]
        and len(pivot_raw_cosets) == 4
        and sorted(min(members) for members in pivot_raw_cosets)
        == [7, 11, 31, 73]
    )

    check(
        "J grid: every declared exchange word is enumerated and the pivot "
        "carry convention matches c_P=81725",
        exchange_grid_complete and pivot_convention_ok,
    )
    check(
        "J labels: gcd-normalization makes every reduced label a unit",
        all_reduced_labels_units,
    )
    label_no_avatar_refuted = (
        same_integer_label_lift_witness is not None
        and same_integer_label_lift_witness[
            "raw_label_reduces_correctly"
        ]
        and pivot_avatar_ok
    )
    check(
        "J labels: the posed no-unreduced-avatar premise is refuted by exact "
        "unit lifts",
        label_no_avatar_refuted,
    )
    check(
        "J conductors: systematic coprimality with all four ladder "
        "conductors is refuted on the declared grid",
        not systematic_coprimality
        and set(overlap_witnesses) == set(ladder_conductors)
        and 5 in equality_witnesses
        and 13 in equality_witnesses,
    )
    check(
        "J signs: reduction can merge split signs but never creates a split "
        "under projection on the declared grid",
        sign_flip_count > 0
        and sign_flip_witness is not None
        and projection_direction_ok,
    )

    ladder_sign_rows = []
    ladder_sign_expected = {
        5: (4, True),
        13: (12, True),
        7_153: (1_705, False),
        5_077_565: (1_001_140, False),
    }
    ladder_sign_ok = True
    for ladder_conductor in ladder_conductors:
        order = exact_two_order(ladder_conductor)
        inside = minus_one_in_two_group(ladder_conductor)
        ladder_sign_ok = (
            ladder_sign_ok
            and (order, inside) == ladder_sign_expected[ladder_conductor]
        )
        ladder_sign_rows.append(
            {
                "D": ladder_conductor,
                "ord_2": order,
                "minus_one_in_two_group": inside,
                "signs_split": not inside,
            }
        )
    pivot_sign_ok = (
        minus_one_in_two_group(pivot_raw) is True
        and minus_one_in_two_group(pivot_reduced) is True
        and minus_one_in_two_group(pivot_common) is True
    )
    check(
        "J signs: pivot raw/reduced/cofactor and four ladder rows have the "
        "recorded exact split statuses",
        ladder_sign_ok and pivot_sign_ok,
    )

    euler_modulus = 2_617
    euler_exponent = 1_308
    euler_values = {
        base: pow(base % euler_modulus, euler_exponent, euler_modulus)
        for base in (-1, 2, 3, 2_109)
    }
    euler_obstruction_ok = (
        euler_values[-1] == 1
        and euler_values[2] == 1
        and euler_values[3] == 1
        and euler_values[2_109] == euler_modulus - 1
    )
    check(
        "J obstruction: 2109 is outside <-1,2,3> mod 2617 by Euler criterion",
        euler_obstruction_ok,
    )
    witnesses["reduction_stability"] = {
        "scope": (
            f"all positive words p<={exchange_length_cap}, "
            f"A_P<={exchange_budget_cap}; finite only; pivot evaluated "
            "explicitly in both modes"
        ),
        "word_count": exchange_word_count,
        "nondegenerate_count": exchange_nondegenerate_count,
        "genuine_reduction_count": genuine_reduction_count,
        "same_integer_label_lift_count": same_integer_label_lift_count,
        "least_residue_label_lift_count": least_residue_label_lift_count,
        "raw_reduced_sign_flip_count": sign_flip_count,
        "reduced_conductor_frequency": {
            str(value): reduced_conductor_frequency[value]
            for value in sorted(reduced_conductor_frequency)
        },
        "reduction_factor_frequency": {
            str(value): reduction_factor_frequency[value]
            for value in sorted(reduction_factor_frequency)
        },
        "ladder_gcd_histograms": {
            str(conductor): {
                str(overlap): histogram[overlap]
                for overlap in sorted(histogram)
            }
            for conductor, histogram in overlap_histograms.items()
        },
        "nondegenerate_ladder_gcd_histograms": {
            str(conductor): {
                str(overlap): histogram[overlap]
                for overlap in sorted(histogram)
            }
            for conductor, histogram in nondegenerate_overlap_histograms.items()
        },
        "overlap_witnesses": {
            str(conductor): row
            for conductor, row in overlap_witnesses.items()
        },
        "equality_witnesses": {
            str(conductor): row
            for conductor, row in equality_witnesses.items()
        },
        "same_integer_label_lift_witness": same_integer_label_lift_witness,
        "same_integer_label_nonunit_witness": (
            same_integer_label_nonunit_witness
        ),
        "pivot": {
            "word": list(exchange_pivot_word),
            "c_P": pivot_carry,
            "raw_D": pivot_raw,
            "gcd": pivot_common,
            "d_P": pivot_reduced,
            "c_prime": pivot_c_prime,
            "m1_reduced_label": pivot_label,
            "unit_lifts_mod_raw": pivot_unit_lifts,
            "raw_coset_count": len(pivot_raw_cosets),
            "raw_coset_minima": sorted(
                min(members) for members in pivot_raw_cosets
            ),
        },
        "sign_pattern_frequency": {
            key: sign_pattern_frequency[key]
            for key in sorted(sign_pattern_frequency)
        },
        "sign_flip_witness": sign_flip_witness,
        "ladder_sign_rows": ladder_sign_rows,
        "euler_obstruction": {
            "modulus": euler_modulus,
            "exponent": euler_exponent,
            "powers": {str(base): value for base, value in euler_values.items()},
        },
    }

    # K. Repetition invariance of the reduced exchange datum --------------------
    # The reduced pair (d_P, c'_P) and the label orbit are invariants of a
    # word's primitive root: c_P and D_P acquire the same positive geometric
    # multiplier, so the gcd scales and the reduced quotients survive.  The
    # grid sweep is a finite shadow of that algebra, not an all-word theorem,
    # and the ladder-equality stratum is exhibited as pure repetition orbits.
    concatenation_words = list(exchange_words(4, 8))
    concatenation_pair_count = 0
    concatenation_ok = True
    for left_word in concatenation_words:
        _, left_budget, left_carry, _ = exchange_word_data(left_word)
        for right_word in concatenation_words:
            right_length, _, right_carry, _ = exchange_word_data(right_word)
            _, _, joined_carry, _ = exchange_word_data(left_word + right_word)
            concatenation_pair_count += 1
            concatenation_ok = concatenation_ok and (
                joined_carry
                == 3**right_length * left_carry + 2**left_budget * right_carry
            )

    repetition_case_count = 0
    repetition_invariant_ok = True
    repetition_multiplier_ok = True
    repetition_label_ok = True
    ladder_equality_rows: list[dict[str, Any]] = []
    ladder_equality_primitive_count = 0
    ladder_equality_merge_count = 0
    reduced_conductors_all: set[int] = set()
    reduced_conductors_primitive: set[int] = set()
    for repetition_word in exchange_words(
        exchange_length_cap,
        exchange_budget_cap,
    ):
        _, word_budget, word_carry, word_signed = exchange_word_data(
            repetition_word
        )
        word_raw = abs(word_signed)
        word_common = gcd(word_carry, word_raw)
        word_reduced = word_raw // word_common
        root_word, root_power = word_primitive_root(repetition_word)
        if word_reduced >= 3:
            reduced_conductors_all.add(word_reduced)
            if root_power == 1:
                reduced_conductors_primitive.add(word_reduced)
        if root_power > 1:
            repetition_case_count += 1
            root_length, root_budget, root_carry, root_signed = (
                exchange_word_data(root_word)
            )
            root_common = gcd(root_carry, abs(root_signed))
            multiplier = word_signed // root_signed
            geometric_multiplier = sum(
                2 ** (term * root_budget)
                * 3 ** (root_length * (root_power - 1 - term))
                for term in range(root_power)
            )
            repetition_multiplier_ok = (
                repetition_multiplier_ok
                and multiplier == geometric_multiplier
                and word_signed == root_signed * multiplier
            )
            repetition_invariant_ok = repetition_invariant_ok and (
                word_reduced == abs(root_signed) // root_common
                and word_carry // word_common == root_carry // root_common
                and word_carry == root_carry * multiplier
                and word_common == root_common * multiplier
            )
            if word_reduced >= 3:
                word_label = (
                    -(word_carry // word_common)
                    * pow(2, -word_budget, word_reduced)
                ) % word_reduced
                root_label = (
                    -(root_carry // root_common)
                    * pow(2, -root_budget * root_power, word_reduced)
                ) % word_reduced
                repetition_label_ok = (
                    repetition_label_ok and word_label == root_label
                )
        if word_common > 1 and word_reduced in ladder_conductors:
            equality_raw_status = minus_one_in_two_group(word_raw)
            equality_reduced_status = minus_one_in_two_group(word_reduced)
            ladder_equality_primitive_count += int(root_power == 1)
            ladder_equality_merge_count += int(
                equality_raw_status is False
                and equality_reduced_status is True
            )
            ladder_equality_rows.append(
                {
                    "word": list(repetition_word),
                    "root": list(root_word),
                    "power": root_power,
                    "h": word_common,
                    "d_P": word_reduced,
                    "raw_minus_one_in_two_group": equality_raw_status,
                    "reduced_minus_one_in_two_group": equality_reduced_status,
                }
            )

    repetition_expected_cases = 152 if arguments.quick else 888
    repetition_expected_equality = (
        {5: 11, 13: 3} if arguments.quick else {5: 19, 13: 5}
    )
    repetition_expected_merges = 12 if arguments.quick else 16
    repetition_expected_conductors = 171 if arguments.quick else 412
    check(
        "K concatenation: c_(wQ) = 3^|Q| c_w + 2^(A_w) c_Q on all 26244 "
        "pairs of the fixed (4,8) sub-grid",
        concatenation_ok and concatenation_pair_count == 26_244,
    )
    check(
        "K repetition: d_P and c'_P equal the primitive root's while c_P, "
        "h_P, D_P scale, on every nonprimitive grid word",
        repetition_invariant_ok
        and repetition_case_count == repetition_expected_cases,
    )
    check(
        "K multiplier: the repetition multiplier is exactly the geometric "
        "sum over 2^(jA_Q) 3^(|Q|(r-1-j))",
        repetition_multiplier_ok,
    )
    check(
        "K labels: l_(Q^r,1) = l_(Q,r) on every nondegenerate nonprimitive "
        "grid word",
        repetition_label_ok,
    )
    equality_by_conductor = Counter(
        row["d_P"] for row in ladder_equality_rows
    )
    check(
        "K strata: every genuinely reduced ladder-equality grid word is a "
        "proper repetition, none primitive, with the recorded sign-merge "
        "count",
        dict(equality_by_conductor) == repetition_expected_equality
        and ladder_equality_primitive_count == 0
        and all(row["power"] >= 2 for row in ladder_equality_rows)
        and ladder_equality_merge_count == repetition_expected_merges,
    )
    off_grid_base = (2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1)
    off_grid_square = off_grid_base * 2
    base_length, base_budget, base_carry, base_signed = exchange_word_data(
        off_grid_base
    )
    _, _, square_carry, square_signed = exchange_word_data(off_grid_square)
    square_common = gcd(square_carry, abs(square_signed))
    check(
        "K off-grid: the (19,12) word 2^7 1^5 has |D|=7153 with h=1 and its "
        "square reduces genuinely to d_P = 7153",
        base_length == 12
        and base_budget == 19
        and abs(base_signed) == 7_153
        and gcd(base_carry, abs(base_signed)) == 1
        and square_common == 2**19 + 3**12
        and abs(square_signed) // square_common == 7_153,
    )
    orbit_raw_conductors = []
    orbit_all_raw_split = True
    orbit_reduced_constant = True
    for orbit_power in range(1, 5):
        _, _, orbit_carry, orbit_signed = exchange_word_data(
            (1, 5) * orbit_power
        )
        orbit_raw = abs(orbit_signed)
        orbit_common = gcd(orbit_carry, orbit_raw)
        orbit_raw_conductors.append(orbit_raw)
        orbit_all_raw_split = (
            orbit_all_raw_split
            and minus_one_in_two_group(orbit_raw) is False
        )
        orbit_reduced_constant = (
            orbit_reduced_constant
            and orbit_raw // orbit_common == 11
            and minus_one_in_two_group(orbit_raw // orbit_common) is True
        )
    check(
        "K sign orbit: along (1,5)^r, r<=4, the raw conductor strictly "
        "increases and every raw level splits while the reduced conductor "
        "stays 11 with -1 in <2>",
        orbit_raw_conductors == [55, 4_015, 261_415, 16_770_655]
        and orbit_all_raw_split
        and orbit_reduced_constant,
    )
    check(
        "K census: every reduced conductor on the grid occurs at a "
        "primitive word",
        reduced_conductors_all == reduced_conductors_primitive
        and len(reduced_conductors_all) == repetition_expected_conductors,
    )
    witnesses["repetition_invariance"] = {
        "scope": (
            f"nonprimitive words on the current grid "
            f"(p<={exchange_length_cap}, A_P<={exchange_budget_cap}), the "
            "fixed (4,8) concatenation sub-grid, the named off-grid (19,12) "
            "witness, and the (1,5)^r orbit, r<=4; finite only"
        ),
        "concatenation_pair_count": concatenation_pair_count,
        "nonprimitive_word_count": repetition_case_count,
        "ladder_equality_rows": ladder_equality_rows,
        "ladder_equality_merge_count": ladder_equality_merge_count,
        "distinct_reduced_conductor_count": len(reduced_conductors_all),
        "off_grid_witness": {
            "base_word": list(off_grid_base),
            "base_raw_D": abs(base_signed),
            "square_h": square_common,
            "square_d_P": abs(square_signed) // square_common,
        },
        "sign_orbit_raw_conductors": orbit_raw_conductors,
    }

    # L. Mutations: each false condition is rejected inside the green run -------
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
    tampered_no_unreduced_avatar = not label_no_avatar_refuted
    tampered_conductor_families_coprime = systematic_coprimality
    tampered_reduction_preserves_split = sign_flip_count == 0
    tampered_euler_target_in_family = euler_values[2_109] == 1
    tampered_repetition_changes_reduced_conductor = (
        not repetition_invariant_ok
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
    check(
        "mutation control: 'a reduced label has no unreduced unit avatar' is "
        "rejected",
        label_no_avatar_refuted and not tampered_no_unreduced_avatar,
    )
    check(
        "mutation control: 'the reduced and ladder conductor families are "
        "coprime on the grid' is rejected",
        not systematic_coprimality
        and not tampered_conductor_families_coprime,
    )
    check(
        "mutation control: 'reduction always preserves the sign split' is "
        "rejected",
        sign_flip_count > 0 and not tampered_reduction_preserves_split,
    )
    check(
        "mutation control: '2109 lies in <-1,2,3> by the Euler character' is "
        "rejected",
        euler_obstruction_ok and not tampered_euler_target_in_family,
    )
    check(
        "mutation control: 'repetition changes the reduced datum' is "
        "rejected",
        repetition_invariant_ok
        and not tampered_repetition_changes_reduced_conductor,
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
        "no_unreduced_avatar": tampered_no_unreduced_avatar,
        "conductor_families_coprime": (
            tampered_conductor_families_coprime
        ),
        "reduction_preserves_split": tampered_reduction_preserves_split,
        "euler_target_in_family": tampered_euler_target_in_family,
        "repetition_changes_reduced_conductor": (
            tampered_repetition_changes_reduced_conductor
        ),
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
