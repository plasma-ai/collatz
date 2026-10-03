#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Independent exact-arithmetic audit battery for frozen claim L573.

The author obtains each exceptional exponent with baby-step/giant-step.
This verifier instead exploits the complete factorization

    p - 1 = 8 * 53 * 40609

and solves discrete logarithms in those three small cyclic quotients, followed
by CRT.  Its Archimedean leg uses rational, directed atanh series with
``log(3) = 2*atanh(1/2)`` and a proved exponential-tail bound.  It imports and
executes no author code.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import heapq
import json
from math import factorial, gcd
from pathlib import Path
from typing import Iterable

from common import PIN, frozen_claim


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
P = 17_218_217
ORDER = P - 1
ORDER_MODULI = (8, 53, 40_609)
ORDER_PRIMES = (2, 53, 40_609)
Z = 2 * pow(3, -1, P) % P
FLOOR_T = 11_235_001_691_093_021_257_301
X_STAR = 17_233_559_145_553_948_757_361
H_MIN, H_MAX = 2, 13_507
T_MIN, T_MAX = 2, 26
R_MIN = 16
EXPECTED_CLASSES = 337_650
EXPECTED_FAMILY = 69_431_718_702_602_833_040_578_557
EXPECTED_EXCEPTIONAL = 4_032_457_178_060_887_624
EXPECTED_EXCLUDED = 69_431_714_670_145_654_979_690_933


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        marker = "PASS" if condition else "FAIL"
        suffix = f": {detail}" if detail else ""
        print(f"{marker}  {name}{suffix}")
        if not condition:
            self.failures.append(name)

    def control(self, name: str, mutation_rejected: bool, detail: str = "") -> None:
        marker = "CONTROL FLIPPED" if mutation_rejected else "CONTROL FAILURE"
        suffix = f": {detail}" if detail else ""
        print(f"{marker}  {name}{suffix}")
        if not mutation_rejected:
            self.failures.append("control: " + name)

    def finish(self) -> None:
        if self.failures:
            raise AssertionError("; ".join(self.failures))


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def pocklington_generator_certificate(base: int) -> bool:
    """Full-factor Pocklington certificate and exact-order certificate."""
    return (
        ORDER == 8 * 53 * 40_609
        and all(is_prime_trial(q) for q in ORDER_PRIMES)
        and ORDER * ORDER > P
        and pow(base, ORDER, P) == 1
        and all(
            gcd(pow(base, ORDER // q, P) - 1, P) == 1
            for q in ORDER_PRIMES
        )
    )


def carry_sum(word: tuple[int, ...]) -> int:
    k = len(word)
    partial = 0
    total = 0
    for j, letter in enumerate(word):
        total += 3 ** (k - 1 - j) * 2**partial
        partial += letter
    return total


def sparse_word(
    k: int,
    a: int,
    blocks: int,
    t: int,
    r: int,
    h: int,
) -> tuple[int, ...]:
    """Small-cell analog of L573's family."""
    rear_count = blocks - 2
    final_letter = a - k - blocks + 2
    if (
        blocks < 3
        or t < 2
        or r < t + 2
        or h < 2
        or r + h * (rear_count - 1) > k - 2
        or final_letter < 2
    ):
        raise ValueError("invalid sparse-word surrogate")
    word = [1] * k
    word[t - 1] = 2
    for j in range(rear_count):
        word[r + h * j - 1] = 2
    word[-1] = final_letter
    return tuple(word)


def crossing_sum(
    k: int,
    t: int,
    r: int,
    h: int,
    blocks: int,
) -> int:
    def g(s: int) -> int:
        return 2**s * 3 ** (k - s) - 2**k

    return (
        3**k
        - 2**k
        + g(t)
        + sum(2 ** (j + 1) * g(r + h * j) for j in range(blocks - 2))
    )


def c_value(t: int) -> int:
    return (
        pow(3, K, P) * (1 + pow(Z, t, P)) - pow(2, K + 91, P)
    ) % P


def d_closed(h: int) -> int:
    """D_h from one geometric quotient, with its ratio-one case explicit."""
    ratio = 2 * pow(Z, h, P) % P
    if ratio == 1:
        geometric = 90
    else:
        geometric = (
            (pow(ratio, 90, P) - 1) * pow(ratio - 1, -1, P)
        ) % P
    return 2 * pow(3, K, P) * geometric % P


def residue_from_crossing(t: int, r: int, h: int) -> int:
    def g(s: int) -> int:
        return (
            pow(2, s, P) * pow(3, K - s, P) - pow(2, K, P)
        ) % P

    residue = (pow(3, K, P) - pow(2, K, P) + g(t)) % P
    for j in range(90):
        residue = (residue + pow(2, j + 1, P) * g(r + h * j)) % P
    return residue


def build_quotient_logs() -> dict[int, dict[int, int]]:
    """Log tables only in orders 8, 53, and 40609, never order p-1."""
    tables: dict[int, dict[int, int]] = {}
    for modulus in ORDER_MODULI:
        base = pow(Z, ORDER // modulus, P)
        value = 1
        table: dict[int, int] = {}
        for exponent in range(modulus):
            if value in table:
                raise ArithmeticError(
                    f"quotient generator repeats early modulo order {modulus}"
                )
            table[value] = exponent
            value = value * base % P
        if value != 1 or len(table) != modulus:
            raise ArithmeticError(f"quotient log table has wrong order {modulus}")
        tables[modulus] = table
    return tables


def crt(residues: Iterable[tuple[int, int]]) -> int:
    pairs = tuple(residues)
    modulus = 1
    for _, m in pairs:
        modulus *= m
    result = 0
    for residue, m in pairs:
        cofactor = modulus // m
        result += residue * cofactor * pow(cofactor, -1, m)
    return result % modulus


def quotient_discrete_log(target: int, tables: dict[int, dict[int, int]]) -> int:
    if target == 0:
        raise ArithmeticError("zero has no logarithm in the unit group")
    residues = []
    for modulus in ORDER_MODULI:
        projected = pow(target, ORDER // modulus, P)
        try:
            residue = tables[modulus][projected]
        except KeyError as error:
            raise ArithmeticError(
                f"target absent from order-{modulus} quotient"
            ) from error
        residues.append((residue, modulus))
    exponent = crt(residues)
    if pow(Z, exponent, P) != target:
        raise ArithmeticError("CRT discrete logarithm fails substitution")
    return exponent


def count_residue(lo: int, hi: int, residue: int) -> int:
    return (hi - residue) // ORDER - (lo - 1 - residue) // ORDER


@dataclass(frozen=True)
class ClassSummary:
    pairs: int
    minimum: tuple[int, int, int]
    smallest: tuple[tuple[int, int, int], ...]
    family_total: int
    exceptional_total: int
    excluded_total: int
    witness_exponent: int
    witness_residue: int


def enumerate_classes() -> ClassSummary:
    tables = build_quotient_logs()
    pair_count = 0
    family_total = 0
    exceptional_total = 0
    smallest_heap: list[tuple[int, int, int]] = []
    minimum = (ORDER, -1, -1)
    witness_exponent = -1
    witness_residue = -1
    for h in range(H_MIN, H_MAX + 1):
        d_h = d_closed(h)
        if d_h == 0:
            raise ArithmeticError(f"D_h vanishes at h={h}")
        d_inverse = pow(d_h, -1, P)
        hi = K - 89 * h - 2
        for t in range(T_MIN, T_MAX + 1):
            c_t = c_value(t)
            if c_t == 0:
                raise ArithmeticError(f"C_t vanishes at t={t}")
            target = -c_t * d_inverse % P
            exponent = quotient_discrete_log(target, tables)
            if (c_t + d_h * pow(Z, exponent, P)) % P:
                raise ArithmeticError(f"substitution fails at h={h}, t={t}")
            lo = max(R_MIN, t + 2)
            first = exponent if exponent >= lo else exponent + ORDER
            triple = (first, h, t)
            if triple < minimum:
                minimum = triple
            if len(smallest_heap) < 8:
                heapq.heappush(smallest_heap, (-first, -h, -t))
            elif triple < tuple(-x for x in smallest_heap[0]):
                heapq.heapreplace(smallest_heap, (-first, -h, -t))
            total = hi - lo + 1
            exceptional = count_residue(lo, hi, exponent)
            family_total += total
            exceptional_total += exceptional
            pair_count += 1
            if (h, t) == (2, 2):
                witness_exponent = exponent
                witness_residue = (
                    c_t + d_h * pow(Z, 16, P)
                ) % P
    smallest = tuple(
        sorted(tuple(-x for x in entry) for entry in smallest_heap)
    )
    return ClassSummary(
        pairs=pair_count,
        minimum=minimum,
        smallest=smallest,
        family_total=family_total,
        exceptional_total=exceptional_total,
        excluded_total=family_total - exceptional_total,
        witness_exponent=witness_exponent,
        witness_residue=witness_residue,
    )


def ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def atanh_fixed_interval(
    inverse_argument: int,
    *,
    bits: int = 800,
    terms: int = 550,
) -> tuple[Fraction, Fraction]:
    """Directed interval for atanh(1/q) from a finite positive series."""
    scale = 1 << bits
    q = inverse_argument
    q_power = q
    lower_scaled = 0
    upper_scaled = 0
    for k in range(terms):
        denominator = (2 * k + 1) * q_power
        lower_scaled += scale // denominator
        upper_scaled += ceil_div(scale, denominator)
        q_power *= q * q
    tail_numerator = scale * q * q
    tail_denominator = (
        (2 * terms + 1) * (q * q - 1) * q ** (2 * terms + 1)
    )
    upper_scaled += ceil_div(tail_numerator, tail_denominator)
    return Fraction(lower_scaled, scale), Fraction(upper_scaled, scale)


def expm1_interval(
    lower_x: Fraction,
    upper_x: Fraction,
    *,
    degree: int = 8,
) -> tuple[Fraction, Fraction]:
    if not 0 < lower_x <= upper_x < 1:
        raise ArithmeticError("expm1 interval requires 0 < x < 1")
    lower = sum(
        lower_x**n / factorial(n) for n in range(1, degree + 1)
    )
    upper_partial = sum(
        upper_x**n / factorial(n) for n in range(1, degree + 1)
    )
    first_omitted = upper_x ** (degree + 1) / factorial(degree + 1)
    ratio_cap = upper_x / (degree + 2)
    upper = upper_partial + first_omitted / (1 - ratio_cap)
    return lower, upper


@dataclass(frozen=True)
class ArchimedeanSummary:
    t_lower: Fraction
    t_upper: Fraction
    base_floors: tuple[int, ...]
    base_intervals: tuple[tuple[Fraction, Fraction], ...]
    minimum_edge_margin: Fraction


def archimedean_bounds() -> ArchimedeanSummary:
    atanh_third = atanh_fixed_interval(3)
    atanh_half = atanh_fixed_interval(2)
    ln2_lo, ln2_hi = 2 * atanh_third[0], 2 * atanh_third[1]
    ln3_lo, ln3_hi = 2 * atanh_half[0], 2 * atanh_half[1]
    lambda_lo = A * ln2_lo - K * ln3_hi
    lambda_hi = A * ln2_hi - K * ln3_lo
    expm1_lo, expm1_hi = expm1_interval(lambda_lo, lambda_hi)
    t_lo, t_hi = 1 / expm1_hi, 1 / expm1_lo
    if not (FLOOR_T < t_lo <= t_hi < FLOOR_T + 1):
        raise ArithmeticError("independent T interval misses the pinned floor")
    epsilon = Fraction(1, 2**100)
    floors: list[int] = []
    intervals: list[tuple[Fraction, Fraction]] = []
    margins: list[Fraction] = []
    for t in range(T_MIN, T_MAX + 1):
        multiplier = 1 + Fraction(2, 3) ** t
        lower = t_lo * (multiplier - epsilon)
        upper = t_hi * multiplier
        floor_lower = lower.numerator // lower.denominator
        floor_upper = upper.numerator // upper.denominator
        if floor_lower != floor_upper:
            raise ArithmeticError(f"base interval crosses an integer at t={t}")
        left_margin = lower - floor_lower - Fraction(1, 100)
        right_margin = floor_lower + Fraction(99, 100) - upper
        if not (left_margin > 0 and right_margin > 0):
            raise ArithmeticError(f"base cent enclosure fails at t={t}")
        floors.append(floor_lower)
        intervals.append((lower, upper))
        margins.extend((left_margin, right_margin))
    return ArchimedeanSummary(
        t_lower=t_lo,
        t_upper=t_hi,
        base_floors=tuple(floors),
        base_intervals=tuple(intervals),
        minimum_edge_margin=min(margins),
    )


def read_committed_base_floors(path: Path) -> tuple[int, ...]:
    rows = path.read_text().splitlines()
    if rows[0] != "t\tbase_floor" or len(rows) != 26:
        raise RuntimeError("unexpected frozen base_floors.tsv shape")
    parsed = []
    for expected_t, row in zip(range(2, 27), rows[1:]):
        t_text, floor_text = row.split("\t")
        if int(t_text) != expected_t:
            raise RuntimeError("frozen base-floor t inventory is not ordered")
        parsed.append(int(floor_text))
    return tuple(parsed)


def family_count(lower_floor: int = 16) -> int:
    return sum(
        K - 89 * h - 2 - max(lower_floor, t + 2) + 1
        for h in range(H_MIN, H_MAX + 1)
        for t in range(T_MIN, T_MAX + 1)
    )


def gap_one(t: int, r: int) -> bool:
    return 2 ** (r + 1) < 3**t * (X_STAR + 2) + 2 ** (t + 1)


def gap_two(r: int, h: int) -> bool:
    return 2 ** (r + h + 2) < 3**r * (X_STAR + 4) + 2 ** (r + 2)


def run_real_legs(
    audit: Audit,
    committed_floors: tuple[int, ...],
) -> tuple[ClassSummary, ArchimedeanSummary]:
    conductor_ok = (
        pocklington_generator_certificate(Z)
        and Z == 11_478_812
        and pow(2, A, P) == pow(3, K, P) == 5_853_653
    )
    audit.check(
        "Leg 1 Pocklington/primitivity/conductor certificate",
        conductor_ok,
        f"p={P}; p-1=8*53*40609; z={Z}",
    )

    surrogate = sparse_word(31, 49, 5, 3, 8, 4)
    direct = carry_sum(surrogate)
    crossed = crossing_sum(31, 3, 8, 4, 5)
    audit.check(
        "Leg 2 direct carry sum equals independently telescoped crossing sum",
        len(surrogate) == 31
        and sum(surrogate) == 49
        and direct == crossed,
        f"surrogate=(K,A,m,t,r,h)=(31,49,5,3,8,4); S={direct}",
    )

    classes = enumerate_classes()
    large_residue_probes = (
        (2, 2, 16),
        (5_846, 11, 154),
        (13_507, 26, 28),
    )
    congruences_match = all(
        residue_from_crossing(t, r, h)
        == (c_value(t) + d_closed(h) * pow(Z, r, P)) % P
        for h, t, r in large_residue_probes
    )
    audit.check(
        "Leg 2 large-cell affine congruence matches direct crossing residues",
        congruences_match,
        f"probes={large_residue_probes}",
    )
    audit.check(
        "Leg 3 all quotient-CRT exception classes and first representatives",
        classes.pairs == EXPECTED_CLASSES
        and classes.minimum == (154, 5_846, 11)
        and classes.smallest[0] == classes.minimum
        and classes.family_total == EXPECTED_FAMILY
        and classes.exceptional_total == EXPECTED_EXCEPTIONAL
        and classes.excluded_total == EXPECTED_EXCLUDED,
        (
            f"pairs={classes.pairs}; minimum={classes.minimum}; "
            f"totals={classes.family_total}/"
            f"{classes.exceptional_total}/{classes.excluded_total}"
        ),
    )

    arch = archimedean_bounds()
    audit.check(
        "Leg 4 rational log/exponential interval reproduces floor(T)",
        FLOOR_T < arch.t_lower <= arch.t_upper < FLOOR_T + 1,
        (
            f"floor={FLOOR_T}; width numerator bits="
            f"{(arch.t_upper - arch.t_lower).numerator.bit_length()}"
        ),
    )
    audit.check(
        "Leg 4 all 25 base floors and strict cent enclosures",
        arch.base_floors == committed_floors
        and arch.minimum_edge_margin > 0,
        (
            f"first/last={arch.base_floors[0]}/"
            f"{arch.base_floors[-1]}"
        ),
    )

    tail_145 = 1_800 * 2 ** (74 + 145) < 3**145
    tail_144 = 1_800 * 2 ** (74 + 144) < 3**144
    direct_family = family_count()
    tr_pairs = sum(
        114 - max(R_MIN, t + 2) + 1 for t in range(T_MIN, T_MAX + 1)
    )
    candidate_cap = tr_pairs * (138 - 2 + 1)
    r_boundary = (
        gap_one(26, 114)
        and all(not gap_one(t, 115) for t in range(T_MIN, T_MAX + 1))
    )
    h_boundary = (
        gap_two(114, 138)
        and all(not gap_two(r, 139) for r in range(R_MIN, 115))
    )
    upper_comb = Fraction(4, 9) + 18 * Fraction(2, 3) ** 16
    live_edge = FLOOR_T * 2**26 > (2**58 + 1) * 3**26
    xstar_edge = 3 * arch.t_upper < 2 * X_STAR
    epsilon_bound = K // 3 > 91 + 100
    audit.check(
        "Leg 5 exact tail threshold, counts, and candidate caps",
        tail_145
        and not tail_144
        and direct_family == EXPECTED_FAMILY
        and tr_pairs == 2_397
        and candidate_cap == 328_389
        and r_boundary
        and h_boundary,
        (
            f"tail144/145={tail_144}/{tail_145}; "
            f"family={direct_family}; cap={tr_pairs}*137={candidate_cap}"
        ),
    )
    audit.check(
        "Leg 5 one-bit location and exceptional interval split",
        upper_comb == Fraction(2_256_836, 4_782_969)
        and upper_comb < Fraction(1, 2)
        and live_edge
        and xstar_edge
        and epsilon_bound
        and classes.minimum[0] >= 145
        and arch.minimum_edge_margin > 0,
        f"upper_comb={upper_comb}; first_exception={classes.minimum[0]}",
    )
    audit.check(
        "Leg 5 predecessor witness stays outside repaired interval scope",
        classes.witness_exponent == 13_018_640
        and classes.witness_residue != 0
        and Fraction(2 * FLOOR_T * 2**16, 3**16) > 1,
        (
            f"e_2,2={classes.witness_exponent}; "
            f"residue@r16={classes.witness_residue}"
        ),
    )
    return classes, arch


def run_controls(
    audit: Audit,
    classes: ClassSummary,
    arch: ArchimedeanSummary,
) -> None:
    audit.control(
        "Leg 1 planted nonprimitive z^2 is rejected",
        not pocklington_generator_certificate(Z * Z % P),
    )

    surrogate = list(sparse_word(31, 49, 5, 3, 8, 4))
    surrogate[11] = 1
    surrogate[12] = 2
    audit.control(
        "Leg 2 moving one planted 2-letter breaks the fixed-coordinate identity",
        carry_sum(tuple(surrogate)) != crossing_sum(31, 3, 8, 4, 5),
    )

    fake_exponent = 100
    fake_substitution = (
        c_value(2) + d_closed(2) * pow(Z, fake_exponent, P)
    ) % P
    audit.control(
        "Leg 3 planted low exception and strengthened >=155 threshold fail",
        fake_substitution != 0 and not (classes.minimum[0] >= 155),
        f"fake residue={fake_substitution}; true minimum={classes.minimum}",
    )

    strict_twentieth = all(
        lower - floor > Fraction(1, 20)
        and upper - floor < Fraction(19, 20)
        for (lower, upper), floor in zip(
            arch.base_intervals, arch.base_floors
        )
    )
    audit.control(
        "Leg 4 wrong floor(T) and shrunk 1/20 base window are rejected",
        (arch.t_lower.numerator // arch.t_lower.denominator != FLOOR_T + 1)
        and not strict_twentieth,
    )

    audit.control(
        "Leg 5 doubled tail majorant and off-by-one family floor are rejected",
        not (1_800 * 2**220 < 3**145)
        and family_count(15) != EXPECTED_FAMILY,
        (
            f"wrong_family={family_count(15)}; "
            f"correct={EXPECTED_FAMILY}"
        ),
    )


def write_summary(
    out_dir: Path,
    classes: ClassSummary,
    arch: ArchimedeanSummary,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "pin": PIN,
        "algorithm": "Pocklington + quotient logs (8,53,40609) + CRT",
        "class_pairs": classes.pairs,
        "minimum_exception": list(classes.minimum),
        "eight_smallest": [list(row) for row in classes.smallest],
        "family_total": classes.family_total,
        "exceptional_total": classes.exceptional_total,
        "excluded_total": classes.excluded_total,
        "floor_T": FLOOR_T,
        "base_floors": list(arch.base_floors),
        "minimum_base_edge_margin": (
            f"{arch.minimum_edge_margin.numerator}/"
            f"{arch.minimum_edge_margin.denominator}"
        ),
    }
    (out_dir / "summary.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    print(f"L573 independent verification battery; frozen pin={PIN}")
    print("bounded inventories: 40670 quotient-log entries; 337650 (h,t) pairs")
    print("disjoint route: quotient discrete logs + CRT; no BSGS/full log orbit")
    audit = Audit()
    with frozen_claim(args.repo_root) as claim:
        committed_floors = read_committed_base_floors(
            claim / "evidence" / "output" / "base_floors.tsv"
        )
    classes, arch = run_real_legs(audit, committed_floors)
    if args.controls:
        run_controls(audit, classes, arch)
    audit.finish()
    write_summary(args.out_dir.resolve(), classes, arch)
    print(f"summary={args.out_dir.resolve() / 'summary.json'}")
    print("ALL REAL L573 LEGS PASS")
    if args.controls:
        print("ALL PLANTED CONTROLS FLIPPED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, ArithmeticError, RuntimeError) as error:
        print(f"HARNESS FAILURE: {error}")
        raise SystemExit(1)
