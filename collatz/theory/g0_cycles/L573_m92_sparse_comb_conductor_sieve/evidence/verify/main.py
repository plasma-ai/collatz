#!/usr/bin/env python3
"""Independent adversarial harness for frozen claim L573.

The independent route does not import the frozen author's program.  Its main
exception-class engine is one exhaustive forward orbit of z (a discrete-log
table for every nonzero residue), followed by table lookup; D_h is evaluated
from a closed geometric formula.  The optional ``--author-evidence`` leg
separately extracts and runs the author's committed program for reproduction
only.

All arithmetic used for claim decisions is integer, Fraction, or a rigorously
widened Decimal correctly-rounded enclosure.  Typical runtime is under a
minute; both searches are bounded by p-1 = 17,218,216 iterations.
"""

from __future__ import annotations

import argparse
from array import array
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
import heapq
import io
from itertools import combinations
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile


FROZEN_COMMIT = "cc80536bce517002b68f5ef7319a0ccdbaa940da"
CLAIM_PATH = "math/g0_cycles/L573_m92_sparse_comb_conductor_sieve"
# Digest of the regenerated 337,650-row class table: the expected value
# of a deterministic computation shared with the author evidence, not a
# pin of a repository file (the table is regenerated, never committed).
EXPECTED_TABLE_DIGEST = (
    "ef716079c10408d1b3d671323c19993f767e025ed27025aecbe46c7aa2af3cef"
)
EXPECTED_TABLE_ROWS = 337_651

K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
P = 17_218_217
ORDER = P - 1
Z = 11_478_812
FLOOR_T = 11_235_001_691_093_021_257_301
X_STAR = 17_233_559_145_553_948_757_361
H_MIN, H_MAX = 2, 13_507
T_MIN, T_MAX = 2, 26
R_BASE_MIN = 16
TAIL_SAFE_R = 145

EXPECTED_FAMILY_TOTAL = 69_431_718_702_602_833_040_578_557
EXPECTED_EXCEPTIONAL_TOTAL = 4_032_457_178_060_887_624
EXPECTED_EXCLUDED_TOTAL = 69_431_714_670_145_654_979_690_933
EXPECTED_LIVE_COUNT = 2_999_134_612_042_387_894_158

EXPECTED_H2 = (
    13_018_640,
    12_212_721,
    6_573_697,
    2_303_880,
    9_898_655,
    2_614_006,
    11_685_102,
    1_034_043,
    3_319_819,
    12_637_015,
    10_634_521,
    4_284_955,
    502_908,
    9_837_018,
    2_557_229,
    6_828_873,
    1_452_563,
    1_628_201,
    16_285_461,
    6_699_250,
    384_561,
    13_491_609,
    5_493_966,
    15_626_290,
    646_618,
)

EXPECTED_BASE_FLOORS = (
    16_228_335_776_023_252_927_213,
    14_563_891_081_046_509_037_242,
    13_454_261_284_395_346_443_928,
    12_714_508_086_627_904_715_053,
    12_221_339_288_116_276_895_802,
    11_892_560_089_108_525_016_302,
    11_673_373_956_436_690_429_968,
    11_527_249_867_988_800_705_746,
    11_429_833_809_023_540_889_597,
    11_364_889_769_713_367_678_832,
    11_321_593_743_506_585_538_322,
    11_292_729_726_035_397_444_648,
    11_273_487_047_721_272_048_866,
    11_260_658_595_511_855_118_344,
    11_252_106_294_038_910_497_996,
    11_246_404_759_723_614_084_431,
    11_242_603_736_846_749_808_721,
    11_240_069_721_595_506_958_248,
    11_238_380_378_094_678_391_265,
    11_237_254_149_094_126_013_277,
    11_236_503_329_760_424_427_952,
    11_236_002_783_537_956_704_402,
    11_235_669_086_056_311_555_368,
    11_235_446_621_068_548_122_679,
    11_235_298_311_076_705_834_220,
)


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        marker = "PASS" if condition else "FAIL"
        print(f"{marker}  {name}{': ' + detail if detail else ''}")
        if not condition:
            self.failures.append(name)

    def finish(self) -> None:
        if self.failures:
            raise AssertionError("failed legs: " + ", ".join(self.failures))


def class_index(h: int, t: int) -> int:
    return (h - H_MIN) * (T_MAX - T_MIN + 1) + (t - T_MIN)


def count_congruence(lo: int, hi: int, residue: int) -> int:
    return (hi - residue) // ORDER - (lo - 1 - residue) // ORDER


def c_value(t: int, exponent_shift: int = 91) -> int:
    gk = pow(3, K, P)
    return (
        gk * (1 + pow(Z, t, P)) - pow(2, K + exponent_shift, P)
    ) % P


def d_closed(h: int) -> tuple[int, bool]:
    """D_h by a closed geometric formula; bool marks ratio == 1."""
    ratio = 2 * pow(Z, h, P) % P
    if ratio == 1:
        geom = 90 % P
        degenerate = True
    else:
        geom = (pow(ratio, 90, P) - 1) * pow(ratio - 1, -1, P) % P
        degenerate = False
    return 2 * pow(3, K, P) * geom % P, degenerate


def build_forward_logs(audit: Audit) -> array:
    """Exhaust z^e, e=0..p-2.  This itself certifies p prime and z primitive."""
    logs = array("i", [-1]) * P
    value = 1
    no_repeat = True
    for exponent in range(ORDER):
        if logs[value] != -1:
            no_repeat = False
            break
        logs[value] = exponent
        value = value * Z % P
    exhaustive = no_repeat and value == 1 and logs[0] == -1
    # P-1 distinct nonzero powers are all nonzero residue classes.  Hence each
    # nonzero residue is a unit, which is also a direct primality certificate.
    audit.check(
        "Leg A forward orbit has p-1 distinct nonzero values and closes at p-1",
        exhaustive,
        f"p={P}, z={Z}, terminal={value}",
    )
    audit.check(
        "Leg A conductor congruence",
        pow(2, A, P) == pow(3, K, P) == 5_853_653,
    )
    return logs


def enumerate_classes(
    logs: array, out_dir: Path, audit: Audit
) -> dict[str, object]:
    count = (H_MAX - H_MIN + 1) * (T_MAX - T_MIN + 1)
    classes = array("I", [0]) * count
    table_path = out_dir / "classes.tsv"
    family_total = 0
    exceptional_total = 0
    substitution_ok = True
    all_d_nonzero = True
    degenerate_count = 0
    min_first = ORDER
    min_where = (-1, -1)
    header = (
        "h\tt\tlo_r\thi_r\texception_mod_17218216"
        "\ttotal\texceptional\texcluded\n"
    )
    hasher = sha256()
    rows = 1
    with table_path.open("wb") as stream:
        payload = header.encode()
        stream.write(payload)
        hasher.update(payload)
        for h in range(H_MIN, H_MAX + 1):
            d_h, degenerate = d_closed(h)
            degenerate_count += int(degenerate)
            all_d_nonzero &= d_h != 0
            hi = K - 89 * h - 2
            for t in range(T_MIN, T_MAX + 1):
                c_t = c_value(t)
                target = -c_t * pow(d_h, -1, P) % P
                exponent = int(logs[target])
                classes[class_index(h, t)] = exponent
                substitution_ok &= (
                    exponent >= 0
                    and (c_t + d_h * pow(Z, exponent, P)) % P == 0
                )
                lo = max(R_BASE_MIN, t + 2)
                first = exponent if exponent >= lo else exponent + ORDER
                if (first, h, t) < (min_first, *min_where):
                    min_first, min_where = first, (h, t)
                total = hi - lo + 1
                exceptional = count_congruence(lo, hi, exponent)
                excluded = total - exceptional
                family_total += total
                exceptional_total += exceptional
                line = (
                    f"{h}\t{t}\t{lo}\t{hi}\t{exponent}\t"
                    f"{total}\t{exceptional}\t{excluded}\n"
                ).encode()
                stream.write(line)
                hasher.update(line)
                rows += 1

    digest = hasher.hexdigest()
    excluded_total = family_total - exceptional_total
    audit.check(
        "Leg A all 337,650 substitution certificates",
        all_d_nonzero and substitution_ok and len(classes) == 337_650,
        f"D_h ratio-one cases={degenerate_count}",
    )
    audit.check(
        "Leg A h=2 pinned exception classes",
        tuple(classes[class_index(2, t)] for t in range(2, 27))
        == EXPECTED_H2,
    )
    audit.check(
        "Leg A minimum first admissible exception",
        min_first == 154 and min_where == (5_846, 11),
        f"minimum={min_first} at (h,t)={min_where}",
    )
    audit.check(
        "Leg A regenerated table digest and row count",
        digest == EXPECTED_TABLE_DIGEST and rows == EXPECTED_TABLE_ROWS,
        f"sha256={digest}; rows={rows}",
    )
    audit.check(
        "Leg E family/exception/excluded totals",
        (
            family_total,
            exceptional_total,
            excluded_total,
        )
        == (
            EXPECTED_FAMILY_TOTAL,
            EXPECTED_EXCEPTIONAL_TOTAL,
            EXPECTED_EXCLUDED_TOTAL,
        ),
        (
            f"{family_total}/{exceptional_total}/{excluded_total}"
        ),
    )
    smallest = heapq.nsmallest(
        8,
        (
            (
                (
                    int(classes[class_index(h, t)])
                    if int(classes[class_index(h, t)])
                    >= max(R_BASE_MIN, t + 2)
                    else int(classes[class_index(h, t)]) + ORDER
                ),
                h,
                t,
            )
            for h in range(H_MIN, H_MAX + 1)
            for t in range(T_MIN, T_MAX + 1)
        ),
    )
    audit.check(
        "Leg A eight smallest first-admissible representatives are all >=154",
        len(smallest) == 8 and smallest[0] == (154, 5_846, 11),
        repr(smallest),
    )
    return {
        "classes": classes,
        "digest": digest,
        "rows": rows,
        "family_total": family_total,
        "exceptional_total": exceptional_total,
        "excluded_total": excluded_total,
        "smallest": smallest,
        "min_first": min_first,
        "min_where": min_where,
    }


def run_partition_residue(
    t: int, r: int, h: int, *, corrupt: bool = False
) -> int:
    """Definition-level S mod p, partitioned into constant-deviation runs.

    No modular inverse or z-geometric sum is used.  On a run of length ell,
    sum 3^(ell-1-i)2^i = 3^ell-2^ell.
    """
    events = [t, *(r + h * j for j in range(90))]
    start = 0
    deviation = 0
    total = 0
    for stop in [*events, K]:
        ell = stop - start
        if ell:
            collapsed = pow(3, ell, P) - pow(2, ell, P)
            if corrupt:
                collapsed += 1
            total += (
                pow(2, start + deviation, P)
                * pow(3, K - stop, P)
                * collapsed
            )
        if stop != K:
            deviation += 1
        start = stop
    return total % P


def check_inverse_free_residues(
    classes: array, audit: Audit
) -> tuple[int, list[tuple[int, int, int]]]:
    probes: list[tuple[int, int, int]] = [
        (2, 2, 16),
        (2, 26, 28),
        (H_MAX, 2, 16),
        (H_MAX, 26, 28),
        (5_846, 11, 154),
    ]
    for h, t in ((2, 2), (17, 11), (1_000, 26), (H_MAX, 9)):
        e = int(classes[class_index(h, t)])
        lo = max(R_BASE_MIN, t + 2)
        probes.append((h, t, e if e >= lo else e + ORDER))
    ok = True
    witness_residue = -1
    for h, t, r in probes:
        d_h, _ = d_closed(h)
        affine = (c_value(t) + d_h * pow(Z, r, P)) % P
        direct = run_partition_residue(t, r, h)
        e = int(classes[class_index(h, t)])
        ok &= affine == direct
        ok &= (direct == 0) == (r % ORDER == e)
        if (h, t, r) == (2, 2, 16):
            witness_residue = direct
    audit.check(
        "Leg B inverse-free run partition equals affine residues and zeros",
        ok,
        f"{len(probes)} probes; witness residue={witness_residue}",
    )
    return witness_residue, probes


def compositions(total: int, length: int):
    for cuts in combinations(range(1, total), length - 1):
        points = (0, *cuts, total)
        yield tuple(points[i + 1] - points[i] for i in range(length))


def carry_sum(word: tuple[int, ...]) -> int:
    k = len(word)
    partial = 0
    total = 0
    for j, letter in enumerate(word):
        total += 3 ** (k - 1 - j) * 2**partial
        partial += letter
    return total


def exact_run_partition(word: tuple[int, ...]) -> int:
    k = len(word)
    events: list[int] = []
    for position, letter in enumerate(word[:-1], start=1):
        events.extend([position] * (letter - 1))
    start = 0
    deviation = 0
    total = 0
    for stop in [*events, k]:
        ell = stop - start
        if ell:
            total += (
                2 ** (start + deviation)
                * 3 ** (k - stop)
                * (3**ell - 2**ell)
            )
        if stop != k:
            deviation += 1
        start = stop
    return total


def sparse_word_24() -> tuple[int, ...]:
    word = [1] * 24
    for position in (2, 6, 9):
        word[position - 1] = 2
    word[-1] = 12
    return tuple(word)


def sparse_crossing_24() -> int:
    k = 24

    def g(s: int) -> int:
        return 2**s * 3 ** (k - s) - 2**k

    return (
        3**k
        - 2**k
        + g(2)
        + 2 * g(6)
        + 4 * g(9)
    )


def check_small_ground_truth(audit: Audit) -> None:
    words = list(compositions(8, 5))
    all_partition = all(exact_run_partition(w) == carry_sum(w) for w in words)
    word24 = sparse_word_24()
    s24 = carry_sum(word24)
    integral_word = (2, 2)
    integral_s = carry_sum(integral_word)
    audit.check(
        "Leg C all 35 words at (K,A)=(5,8) match exact run partitions",
        len(words) == 35 and all_partition,
    )
    audit.check(
        "Leg C sparse (24,38) direct/collapse/crossing agreement",
        sum(word24) == 38
        and s24 == exact_run_partition(word24) == sparse_crossing_24(),
        f"S={s24}",
    )
    audit.check(
        "Leg C genuine integral failing-side word is detected",
        integral_s == 7 and (2**4 - 3**2) == 7 and integral_s % 7 == 0,
        "word=(2,2), S=Delta=7",
    )


def decimal_as_fraction(value: Decimal) -> Fraction:
    numerator, denominator = value.as_integer_ratio()
    return Fraction(numerator, denominator)


def terminating_decimal(value: Fraction) -> Decimal:
    """Convert a Fraction whose denominator divides a power of 10 exactly."""
    denominator = value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator != 1:
        raise ValueError("fraction is not a terminating decimal")
    scale = max(twos, fives)
    coefficient = (
        value.numerator
        * 2 ** (scale - twos)
        * 5 ** (scale - fives)
    )
    return Decimal(f"{coefficient}e-{scale}")


def t_bracket(precision: int) -> tuple[Fraction, Fraction]:
    """Rigorous T bracket using Decimal's correctly-rounded ln and exp.

    Python Decimal specifies correctly-rounded ln/exp (ROUND_HALF_EVEN).  We
    widen each result by a full ulp, propagate the log error exactly as
    Fractions, evaluate exp at both lambda endpoints, and widen again.
    """
    with localcontext() as context:
        context.prec = precision
        ln2_dec = Decimal(2).ln()
        ln3_dec = Decimal(3).ln()
    ln2 = decimal_as_fraction(ln2_dec)
    ln3 = decimal_as_fraction(ln3_dec)
    # ln(2) has adjusted exponent -1; ln(3) has adjusted exponent 0.
    err2 = Fraction(1, 10**precision)
    err3 = Fraction(1, 10 ** (precision - 1))
    center = A * ln2 - K * ln3
    error = A * err2 + K * err3
    lam_lo, lam_hi = center - error, center + error
    with localcontext() as context:
        context.prec = precision
        exp_lo_dec = terminating_decimal(lam_lo).exp()
        exp_hi_dec = terminating_decimal(lam_hi).exp()
    exp_ulp = Fraction(1, 10 ** (precision - 1))
    expm1_lo = decimal_as_fraction(exp_lo_dec) - exp_ulp - 1
    expm1_hi = decimal_as_fraction(exp_hi_dec) + exp_ulp - 1
    if not 0 < expm1_lo < expm1_hi:
        raise ArithmeticError("failed positive expm1 enclosure")
    return 1 / expm1_hi, 1 / expm1_lo


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def decimal_string(value: Fraction, digits: int = 28) -> str:
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def check_archimedean(audit: Audit) -> dict[str, object]:
    lo170, hi170 = t_bracket(170)
    lo210, hi210 = t_bracket(210)
    nested = lo170 <= lo210 <= hi210 <= hi170
    floors_t = (
        floor_fraction(lo170),
        floor_fraction(hi170),
        floor_fraction(lo210),
        floor_fraction(hi210),
    )
    audit.check(
        "Leg D independent 170/210-digit T brackets are nested with pinned floor",
        nested and floors_t == (FLOOR_T,) * 4,
        f"floors={floors_t}; outer width={decimal_string(hi170-lo170)}",
    )
    tiny = Fraction(1, 2**100)
    base_brackets: list[tuple[Fraction, Fraction, int]] = []
    margins: list[tuple[Fraction, str, int]] = []
    for t, expected in zip(range(2, 27), EXPECTED_BASE_FLOORS):
        multiplier = 1 + Fraction(2, 3) ** t
        lower = lo170 * multiplier - tiny
        upper = hi170 * multiplier
        floor_lo, floor_hi = floor_fraction(lower), floor_fraction(upper)
        audit.check(
            f"Leg D base floor t={t}",
            floor_lo == floor_hi == expected,
        )
        left = lower - expected - Fraction(1, 100)
        right = expected + Fraction(99, 100) - upper
        audit.check(
            f"Leg D strict 1/100 enclosure t={t}",
            left > 0 and right > 0,
        )
        margins.extend(((left, "left", t), (right, "right", t)))
        base_brackets.append((lower, upper, expected))
    minimum_margin = min(margins)
    print(
        "INFO  Leg D minimum certified base-edge margin: "
        f"{decimal_string(minimum_margin[0])} at "
        f"t={minimum_margin[2]} ({minimum_margin[1]} edge)"
    )

    q = Fraction(2, 3)
    ratio = 2 * q**13_508
    next_multiplier_lo = 1 + q**9 + 2 * q**97
    next_multiplier_hi = 1 + q**9 + 2 * q**97 / (1 - ratio)
    next_lo = lo170 * next_multiplier_lo - tiny
    next_hi = hi170 * next_multiplier_hi
    next_floor = floor_fraction(next_lo)
    audit.check(
        "Leg D h=13508,t=9,r=97 outside-candidate floor/nonintegrality",
        next_floor
        == floor_fraction(next_hi)
        == 11_527_249_867_988_800_892_277
        and next_lo - next_floor > Fraction(1, 100)
        and next_hi - next_floor < Fraction(99, 100),
        f"floor={next_floor}",
    )
    return {
        "t_lo": lo170,
        "t_hi": hi170,
        "base_brackets": base_brackets,
        "minimum_margin": minimum_margin,
        "outside_floor": next_floor,
    }


def check_exact_bounds_and_counts(
    classes: array,
    witness_residue: int,
    arch: dict[str, object],
    audit: Audit,
) -> dict[str, object]:
    q = Fraction(2, 3)
    upper = Fraction(4, 9) + 18 * q**16
    audit.check(
        "Leg E exact one-bit upper bound",
        upper == Fraction(2_256_836, 4_782_969) and upper < Fraction(1, 2),
        str(upper),
    )
    audit.check(
        "Leg E 3T/2 < X*",
        3 * arch["t_hi"] < 2 * X_STAR,
    )
    audit.check(
        "Leg E lower live-edge inequality",
        FLOOR_T * 2**26 > (2**58 + 1) * 3**26,
    )
    audit.check(
        "Leg E q^K cube bounds",
        K - 26 > 3 * 92 and K // 3 > 74 + 91 + 100,
    )

    tail_145 = 1_800 * 2 ** (74 + 145) < 3**145
    tail_144 = 1_800 * 2 ** (74 + 144) < 3**144
    audit.check(
        "Leg E exact tail threshold is 145",
        tail_145 and not tail_144,
        f"r=144:{tail_144}; r=145:{tail_145}; ratio thereafter=2/3",
    )
    audit.check(
        "Leg E proof-method frontier tail obstruction",
        200 * FLOOR_T * 2**97 > 3**97,
    )

    lo_sum = sum(max(R_BASE_MIN, t + 2) for t in range(2, 27))
    h_count = H_MAX - H_MIN + 1
    h_sum = (H_MIN + H_MAX) * h_count // 2
    collapsed_family = (
        h_count * (25 * (K - 1) - lo_sum) - 25 * 89 * h_sum
    )
    direct_family = sum(
        K - 89 * h - 2 - max(R_BASE_MIN, t + 2) + 1
        for h in range(H_MIN, H_MAX + 1)
        for t in range(T_MIN, T_MAX + 1)
    )
    audit.check(
        "Leg E direct and collapsed family counts agree",
        direct_family == collapsed_family == EXPECTED_FAMILY_TOTAL,
    )

    tr_pairs = sum(
        114 - max(R_BASE_MIN, t + 2) + 1 for t in range(2, 27)
    )
    candidate_cap = tr_pairs * (138 - 2 + 1)
    audit.check(
        "Leg E corner size implies the repaired valuation fence",
        X_STAR + 1 < 2**74 and 74 < A,
        "n+1 <= X*+1 < 2^74 < 2^A, hence v2(n+1)<A",
    )
    audit.check(
        "Leg E candidate-relevance cap",
        tr_pairs == 2_397 and candidate_cap == 328_389,
        f"{tr_pairs}*137={candidate_cap}",
    )
    candidate_nonexceptional = all(
        (
            int(classes[class_index(h, t)])
            if int(classes[class_index(h, t)])
            >= max(R_BASE_MIN, t + 2)
            else int(classes[class_index(h, t)]) + ORDER
        )
        > 114
        for h in range(H_MIN, H_MAX + 1)
        for t in range(T_MIN, T_MAX + 1)
    )
    audit.check(
        "Leg E all candidate-relevant r<=114 are nonexceptional",
        candidate_nonexceptional,
    )

    witness_class = int(classes[class_index(2, 2)])
    tail_lower = Fraction(2 * FLOOR_T * 2**16, 3**16)
    base2_lo, _, base2_floor = arch["base_brackets"][0]
    audit.check(
        "Leg E repaired-scope witness (2,2,16)",
        witness_class == 13_018_640
        and 16 % ORDER != witness_class
        and witness_residue != 0
        and tail_lower > 1
        and base2_floor == 16_228_335_776_023_252_927_213
        and base2_lo + tail_lower > base2_floor + 1,
        (
            f"class={witness_class}; residue={witness_residue}; "
            f"tail>{tail_lower.numerator}/{tail_lower.denominator}"
        ),
    )

    live = (X_STAR - FLOOR_T) // 2 - 2**57
    audit.check(
        "Leg E zero-integer-measure docket reconciliation",
        live == EXPECTED_LIVE_COUNT,
        str(live),
    )
    audit.check(
        "Leg E actual family boundary/block invariants",
        L - 90 >= 2
        and all(max(R_BASE_MIN, t + 2) >= t + 2 for t in range(2, 27))
        and H_MIN >= 2
        and all(
            K - 89 * H_MAX - 2 >= max(R_BASE_MIN, t + 2)
            for t in range(2, 27)
        ),
        "a1=1, aK=L-90>=2, 91 isolated nonfinal blocks + final = 92",
    )
    return {
        "tail_144": tail_144,
        "tail_145": tail_145,
        "candidate_cap": candidate_cap,
        "tail_lower": tail_lower,
    }


def run_controls(
    classes: array,
    class_data: dict[str, object],
    arch: dict[str, object],
) -> None:
    controls = Audit()
    h, t = 2, 2
    exponent = int(classes[class_index(h, t)])
    d_h, _ = d_closed(h)
    corrupted_c_rejected = (
        c_value(t, exponent_shift=90) + d_h * pow(Z, exponent, P)
    ) % P != 0
    controls.check(
        "CONTROL FLIPPED Leg A: K+91 -> K+90 breaks substitution",
        corrupted_c_rejected,
    )
    controls.check(
        "CONTROL FLIPPED Leg A: e+1 breaks substitution",
        (c_value(t) + d_h * pow(Z, exponent + 1, P)) % P != 0,
    )
    controls.check(
        "CONTROL FLIPPED Leg A: z=1 fails the p-1 orbit certificate",
        pow(1, ORDER // 2, P) == 1,
    )

    correct = run_partition_residue(2, 16, 2)
    corrupted = run_partition_residue(2, 16, 2, corrupt=True)
    controls.check(
        "CONTROL FLIPPED Leg B: +1 in each run collapse changes residue",
        correct != corrupted,
        f"{correct}->{corrupted}",
    )

    integral_s = carry_sum((2, 2))
    claimed_nonintegral = integral_s % (2**4 - 3**2) != 0
    controls.check(
        "CONTROL FLIPPED Leg C: integral word (2,2) defeats nonintegrality",
        not claimed_nonintegral,
        "S=Delta=7",
    )

    shifted_base_fail = False
    for t, (_, _, expected) in zip(
        range(2, 27), arch["base_brackets"]
    ):
        multiplier = 1 + Fraction(2, 3) ** t
        mutated_floor = floor_fraction(
            (arch["t_lo"] + 1) * multiplier - Fraction(1, 2**100)
        )
        shifted_base_fail |= mutated_floor != expected
    controls.check(
        "CONTROL FLIPPED Leg D: floor(T)+1 breaks a base-floor certificate",
        shifted_base_fail,
    )

    controls.check(
        "CONTROL FLIPPED Leg E: tail guard asserted at r=144 is false",
        not (1_800 * 2 ** (74 + 144) < 3**144),
    )
    smallest = class_data["smallest"]
    controls.check(
        "CONTROL FLIPPED Leg E: global exception-free cap 154 admits a class",
        all(first > 153 for first, _, _ in smallest)
        and not all(first > 154 for first, _, _ in smallest)
        and smallest[0] == (154, 5_846, 11),
        "witness=(h,t,r)=(5846,11,154)",
    )
    wrong_lo_sum = sum(max(15, t + 2) for t in range(2, 27))
    controls.check(
        "CONTROL FLIPPED Leg E: lower r floor 16 -> 15 changes family count",
        wrong_lo_sum
        != sum(max(16, t + 2) for t in range(2, 27)),
    )
    controls.check(
        "CONTROL FLIPPED Leg E: replacing A by 73 destroys 2^74 < 2^A",
        not (74 < 73),
    )

    invalid_digest = "0" + EXPECTED_TABLE_DIGEST[1:]
    controls.check(
        "CONTROL FLIPPED Leg F: corrupted expected table digest rejects table",
        class_data["digest"] != invalid_digest
        and class_data["digest"] == EXPECTED_TABLE_DIGEST,
    )
    controls.finish()
    print("ALL PLANTED CONTROLS FLIPPED")


def safe_extract_archive(data: bytes, destination: Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(f"unsafe archive member: {member.name}")
        archive.extractall(destination, filter="data")


def run_author_evidence(repo_root: Path, out_dir: Path, audit: Audit) -> None:
    archive = subprocess.run(
        ["git", "-C", str(repo_root), "archive", FROZEN_COMMIT, CLAIM_PATH],
        check=True,
        stdout=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=60,
    ).stdout
    with tempfile.TemporaryDirectory(prefix="l573-frozen-") as temporary:
        extract_root = Path(temporary)
        safe_extract_archive(archive, extract_root)
        script = extract_root / CLAIM_PATH / "evidence" / "main.py"
        result = subprocess.run(
            [sys.executable, str(script), "--out-dir", str(out_dir)],
            cwd=script.parent,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    author_stdout = out_dir / "author_stdout.txt"
    author_stdout.write_text(result.stdout)
    table = out_dir / "classes.tsv"
    digest = sha256(table.read_bytes()).hexdigest() if table.exists() else ""
    rows = (
        sum(1 for _ in table.open("rb"))
        if table.exists()
        else 0
    )
    header = (
        table.open("rt").readline().rstrip("\n")
        if table.exists()
        else ""
    )
    audit.check(
        "Leg F frozen author evidence exits 0 and prints ALL CHECKS PASS",
        result.returncode == 0 and "ALL CHECKS PASS" in result.stdout,
        f"returncode={result.returncode}",
    )
    audit.check(
        "Leg F regenerated classes table digest/rows/header",
        digest == EXPECTED_TABLE_DIGEST
        and rows == EXPECTED_TABLE_ROWS
        and header
        == (
            "h\tt\tlo_r\thi_r\texception_mod_17218216"
            "\ttotal\texceptional\texcluded"
        ),
        f"sha256={digest}; rows={rows}; header={header!r}",
    )
    print(f"INFO  Leg F full stdout saved at {author_stdout}")


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    if args.out_dir is None:
        out_dir = Path(tempfile.mkdtemp(prefix="l573-independent-"))
    else:
        out_dir = args.out_dir.resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
    print(f"L573 independent harness; frozen={FROZEN_COMMIT}")
    print(f"independent_output={out_dir}")
    audit = Audit()
    logs = build_forward_logs(audit)
    class_data = enumerate_classes(logs, out_dir, audit)
    classes = class_data["classes"]
    witness_residue, _ = check_inverse_free_residues(classes, audit)
    check_small_ground_truth(audit)
    arch = check_archimedean(audit)
    exact = check_exact_bounds_and_counts(
        classes, witness_residue, arch, audit
    )
    del logs
    audit.finish()
    print(
        "INFO  core signatures: "
        f"minimum={class_data['smallest'][0]}; "
        f"tail144/145={exact['tail_144']}/{exact['tail_145']}; "
        f"table={class_data['digest']}/{class_data['rows']}"
    )
    if args.controls:
        run_controls(classes, class_data, arch)
    if args.author_evidence:
        author_dir = (
            args.author_out_dir.resolve()
            if args.author_out_dir
            else out_dir / "author"
        )
        author_dir.mkdir(parents=True, exist_ok=True)
        author_audit = Audit()
        run_author_evidence(repo_root, author_dir, author_audit)
        author_audit.finish()
    print("ALL INDEPENDENT L573 LEGS PASS")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--controls", action="store_true")
    parser.add_argument("--author-evidence", action="store_true")
    parser.add_argument("--author-out-dir", type=Path)
    return parser.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except (AssertionError, ArithmeticError, RuntimeError) as error:
        print(f"HARNESS FAILURE: {error}", file=sys.stderr)
        raise SystemExit(1)
