#!/usr/bin/env python3
"""Independent adversarial harness for frozen claim L574.

The independent numerical route uses Python Decimal's correctly-rounded
transcendentals, widened to exact Fraction intervals.  It does not import or
execute the frozen author's atanh/Taylor code.  The depth-two census is rebuilt
from those intervals and exact rational liveness predicates.  The small-cell
enumeration is recursive rather than itertools.product based.

Typical runtime is under 20 seconds.  Every loop has a literal finite bound.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import subprocess


FROZEN_COMMIT = "cc80536bce517002b68f5ef7319a0ccdbaa940da"
CLAIM_PATH = "math/g0_cycles/L574_corner_unit_interval_certificate"
AUTHOR_TABLE_PATH = f"{CLAIM_PATH}/evidence/output/depth2.tsv"
EXPECTED_AUTHOR_TABLE_SHA256 = (
    "3af2b455f2d112a1eef0ff1f1d508d17d9e03fd7e9d44fec22112a7c9f8efae5"
)

K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
FLOOR_T = 11_235_001_691_093_021_257_301
X_STAR = 17_233_559_145_553_948_757_361
Q = Fraction(2, 3)
LIVE_EDGE = 2**58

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
        ok = bool(condition)
        print(f"{'PASS' if ok else 'FAIL'}  {name}"
              + (f": {detail}" if detail else ""))
        if not ok:
            self.failures.append(name)

    def finish(self) -> None:
        if self.failures:
            raise AssertionError("failed checks: " + ", ".join(self.failures))


def ceildiv(numerator: int, denominator: int) -> int:
    return -((-numerator) // denominator)


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def ceil_fraction(value: Fraction) -> int:
    return ceildiv(value.numerator, value.denominator)


def decimal_as_fraction(value: Decimal) -> Fraction:
    return Fraction(*value.as_integer_ratio())


def terminating_decimal(value: Fraction) -> Decimal:
    """Convert an exact fraction with denominator dividing a power of ten."""
    denominator = value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator != 1:
        raise ValueError("nonterminating decimal input")
    scale = max(twos, fives)
    coefficient = (
        value.numerator
        * 2 ** (scale - twos)
        * 5 ** (scale - fives)
    )
    return Decimal(f"{coefficient}e-{scale}")


def decimal_string(value: Fraction, digits: int = 32) -> str:
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def lambda_bracket(precision: int) -> tuple[Fraction, Fraction]:
    """Exact enclosure of A ln(2)-K ln(3) from widened Decimal results.

    Decimal specifies correctly-rounded ln in ROUND_HALF_EVEN.  A full result
    ulp is used on each side, then propagated with exact rational arithmetic.
    """
    with localcontext() as context:
        context.prec = precision
        ln2_decimal = Decimal(2).ln()
        ln3_decimal = Decimal(3).ln()
    ln2 = decimal_as_fraction(ln2_decimal)
    ln3 = decimal_as_fraction(ln3_decimal)
    # adjusted(ln 2)=-1 and adjusted(ln 3)=0
    error2 = Fraction(1, 10**precision)
    error3 = Fraction(1, 10 ** (precision - 1))
    center = A * ln2 - K * ln3
    error = A * error2 + K * error3
    lower, upper = center - error, center + error
    if not 0 < lower < upper:
        raise ArithmeticError("failed positive lambda bracket")
    return lower, upper


def t_bracket(
    precision: int,
) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Exact enclosure of T=1/expm1(lambda), with its lambda enclosure."""
    lambda_lower, lambda_upper = lambda_bracket(precision)
    with localcontext() as context:
        context.prec = precision
        exp_lower_decimal = terminating_decimal(lambda_lower).exp()
        exp_upper_decimal = terminating_decimal(lambda_upper).exp()
    exp_ulp = Fraction(1, 10 ** (precision - 1))
    expm1_lower = decimal_as_fraction(exp_lower_decimal) - exp_ulp - 1
    expm1_upper = decimal_as_fraction(exp_upper_decimal) + exp_ulp - 1
    if not 0 < expm1_lower < expm1_upper:
        raise ArithmeticError("failed expm1 bracket")
    return (
        1 / expm1_upper,
        1 / expm1_lower,
        lambda_lower,
        lambda_upper,
    )


def git_show(repo_root: Path, path: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "show", f"{FROZEN_COMMIT}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
    )
    return result.stdout


def leg_a_decimal_bracket(audit: Audit) -> dict[str, object]:
    lower170, upper170, _, _ = t_bracket(170)
    lower220, upper220, lambda_lower, lambda_upper = t_bracket(220)
    floors = tuple(
        floor_fraction(value)
        for value in (lower170, upper170, lower220, upper220)
    )
    audit.check(
        "Leg A 170/220-digit T brackets nest and pin floor(T)",
        lower170 <= lower220 <= upper220 <= upper170
        and floors == (FLOOR_T,) * 4,
        f"floors={floors}; outer_width={decimal_string(upper170-lower170)}",
    )

    base_rows: list[tuple[int, Fraction, Fraction, int]] = []
    margins: list[tuple[Fraction, int, str]] = []
    all_base_checks = True
    for t, expected_floor in zip(range(2, 27), EXPECTED_BASE_FLOORS):
        multiplier = 1 + Q**t
        lower = lower170 * multiplier
        upper = upper170 * multiplier
        lower_floor = floor_fraction(lower)
        upper_floor = floor_fraction(upper)
        left_margin = lower - expected_floor - Fraction(1, 100)
        right_margin = expected_floor + Fraction(99, 100) - upper
        all_base_checks &= (
            lower_floor == upper_floor == expected_floor
            and left_margin > 0
            and right_margin > 0
        )
        margins.extend(
            ((left_margin, t, "left"), (right_margin, t, "right"))
        )
        base_rows.append((t, lower, upper, expected_floor))
    tightest = min(margins)
    audit.check(
        "Leg A all 25 base floors and strict cent margins reproduce",
        all_base_checks
        and EXPECTED_BASE_FLOORS[0] == 16_228_335_776_023_252_927_213
        and EXPECTED_BASE_FLOORS[7] == 11_527_249_867_988_800_705_746,
        f"tightest edge margin={decimal_string(tightest[0])} "
        f"at t={tightest[1]} ({tightest[2]})",
    )
    audit.check(
        "Leg A tightest prescribed base edge is the right edge at t=20",
        tightest[1:] == (20, "right"),
        f"certified_margin={decimal_string(tightest[0])}",
    )
    return {
        "t_lower": lower170,
        "t_upper": upper170,
        "lambda_lower": lambda_lower,
        "lambda_upper": lambda_upper,
        "base_rows": base_rows,
        "tightest": tightest,
    }


def parse_author_table(data: bytes) -> dict[tuple[int, int], tuple[int, str, int, int]]:
    lines = data.decode().splitlines()
    expected_header = (
        "t\tt_prime\tbase_floor\tdistance_lower_num\tdistance_lower_den"
        "\tliveness_test\tlower_floor\tupper_floor"
    )
    if not lines or lines[0] != expected_header:
        raise AssertionError("unexpected frozen author table header")
    rows: dict[tuple[int, int], tuple[int, str, int, int]] = {}
    for line in lines[1:]:
        columns = line.split("\t")
        if len(columns) != 8:
            raise AssertionError("malformed frozen author table row")
        t, t_prime = int(columns[0]), int(columns[1])
        rows[t, t_prime] = (
            int(columns[2]),
            columns[5],
            int(columns[6]),
            int(columns[7]),
        )
    return rows


def leg_c_depth_two(
    repo_root: Path,
    out_dir: Path,
    arch: dict[str, object],
    audit: Audit,
) -> dict[str, object]:
    t_lower = arch["t_lower"]
    t_upper = arch["t_upper"]
    if not isinstance(t_lower, Fraction) or not isinstance(t_upper, Fraction):
        raise TypeError("T endpoints must be fractions")

    author_bytes = git_show(repo_root, AUTHOR_TABLE_PATH)
    author_digest = sha256(author_bytes).hexdigest()
    author_rows = parse_author_table(author_bytes)
    q_powers = {exponent: Q**exponent for exponent in range(2, 401)}

    live = nonlive = undecided = straddles = 0
    row_matches = True
    rows: list[tuple[int, int, int, Fraction, str, int, int]] = []
    for t in range(2, 29):
        for t_prime in range(t + 1, 401):
            multiplier = 1 + q_powers[t] + 2 * q_powers[t_prime]
            base_lower = t_lower * multiplier
            base_upper = t_upper * multiplier
            base_floor = floor_fraction(base_lower)
            if floor_fraction(base_upper) != base_floor:
                straddles += 1
            distance = min(
                base_lower - base_floor,
                base_floor + 1 - base_upper,
            )

            shift = q_powers[t] + 2 * q_powers[t_prime]
            lower = FLOOR_T * shift - Fraction(1, 2**15)
            upper = (FLOOR_T + 1) * shift + Fraction(1, 2)
            if lower > LIVE_EDGE:
                label = "LIVE-TESTED"
                live += 1
            elif upper <= LIVE_EDGE:
                label = "NONLIVE-TESTED"
                nonlive += 1
            else:
                label = "UNDECIDED"
                undecided += 1
            lower_floor = floor_fraction(lower)
            upper_floor = floor_fraction(upper)
            row_matches &= author_rows.get((t, t_prime)) == (
                base_floor,
                label,
                lower_floor,
                upper_floor,
            )
            rows.append(
                (
                    t,
                    t_prime,
                    base_floor,
                    distance,
                    label,
                    lower_floor,
                    upper_floor,
                )
            )

    worst = min(rows, key=lambda row: row[3])
    witness = next(row for row in rows if row[:2] == (28, 400))
    box_closed_form = 27 * 400 - sum(range(2, 29))
    audit.check(
        "Leg C independent outer-box enumeration is exhaustive",
        len(rows) == box_closed_form == 10_395 and straddles == 0,
        f"rows={len(rows)}; closed_form={box_closed_form}; straddles={straddles}",
    )
    audit.check(
        "Leg C exact liveness partition is 9654/741/0",
        (live, nonlive, undecided) == (9_654, 741, 0),
        f"actual={live}/{nonlive}/{undecided}",
    )
    audit.check(
        "Leg C least independent base distance is >1e-4 at (5,119)",
        worst[:2] == (5, 119)
        and Fraction(1, 10_000) < worst[3] < Fraction(11, 100_000),
        f"pair={worst[:2]}; lower_distance={decimal_string(worst[3])}",
    )
    audit.check(
        "Leg C every base is farther than 1e-6 from an integer",
        all(row[3] > Fraction(1, 10**6) for row in rows),
    )
    audit.check(
        "Leg C witness (28,400) is NONLIVE-TESTED",
        witness[4] == "NONLIVE-TESTED"
        and witness[6] == 131_831_103_859_811_964,
        f"upper_floor={witness[6]}",
    )
    audit.check(
        "Leg C independent rows match every frozen regenerated author row",
        row_matches
        and len(author_rows) == 10_395
        and author_digest == EXPECTED_AUTHOR_TABLE_SHA256,
        f"author_sha256={author_digest}; compared_rows={len(author_rows)}",
    )

    coarse_q = 2**74 * (Q**28 + 2 * Q**400) + Fraction(1, 2)
    sharp = (FLOOR_T + 1) * (Q**28 + 2 * Q**400) + Fraction(1, 2)
    docket_missing_powers = (
        2**74
        * (Fraction(1, 3**28) + 2 * Fraction(1, 3**400))
        + Fraction(1, 2)
    )
    audit.check(
        "Leg C sharp and coarse q-power witness bounds are below 2^58",
        sharp < LIVE_EDGE and coarse_q < LIVE_EDGE,
        f"floor(sharp)={floor_fraction(sharp)}; "
        f"floor(coarse)={floor_fraction(coarse_q)}",
    )
    audit.check(
        "Leg C the full coarse q-power expression is not below 2^30",
        coarse_q > 2**30 and docket_missing_powers < 2**30,
        f"floor(q-expression)={floor_fraction(coarse_q)}; "
        f"floor(missing-2-powers expression)="
        f"{floor_fraction(docket_missing_powers)}",
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    table_lines = [
        "t\tt_prime\tbase_floor\tindependent_distance_num"
        "\tindependent_distance_den\tliveness_test\tlower_floor\tupper_floor"
    ]
    table_lines.extend(
        f"{t}\t{t_prime}\t{base_floor}\t{distance.numerator}"
        f"\t{distance.denominator}\t{label}\t{lower_floor}\t{upper_floor}"
        for (
            t,
            t_prime,
            base_floor,
            distance,
            label,
            lower_floor,
            upper_floor,
        ) in rows
    )
    (out_dir / "independent_depth2.tsv").write_text(
        "\n".join(table_lines) + "\n"
    )
    return {
        "rows": rows,
        "worst_distance": worst[3],
        "worst_pair": worst[:2],
        "counts": (live, nonlive, undecided),
        "witness": witness,
        "coarse_q": coarse_q,
        "sharp": sharp,
        "docket_missing_powers": docket_missing_powers,
        "author_digest": author_digest,
    }


def bounded_threshold(predicate, maximum: int = 1_000) -> int:
    for value in range(1, maximum + 1):
        if predicate(value):
            return value
    raise ArithmeticError(f"threshold not found by explicit cap {maximum}")


def leg_b_thresholds(
    census: dict[str, object],
    audit: Audit,
) -> dict[str, object]:
    exact = bounded_threshold(
        lambda s: 200 * (FLOOR_T + 1) * 2**s < 3**s,
        maximum=400,
    )
    margin138 = 3**138 - 200 * FLOOR_T * 2**138
    margin139 = 3**139 - 200 * (FLOOR_T + 1) * 2**139
    final_letter = L - 1
    word_weight = K + 2 + (final_letter - 1)
    audit.check(
        "Leg B exact G2 threshold binds at 138/139",
        exact == 139 and margin138 <= 0 < margin139,
        f"least={exact}; margin138={margin138}; margin139={margin139}",
    )
    audit.check(
        "Leg B s1=2,s2=139,J=2 attains the threshold inside Theorem G",
        final_letter >= 91
        and word_weight == A
        and 2 <= L - 90
        and 200 * (FLOOR_T + 1) * 2**139 < 3**139,
        f"a_K={final_letter}; weight={word_weight}",
    )

    p_depth1 = {
        index: bounded_threshold(
            lambda level, index=index: (
                9_000
                * 2 ** (index - 1)
                * 2**level
                * (FLOOR_T + 1)
                < 3**level
            )
        )
        for index in range(2, 92)
    }
    tail1 = sum(
        Fraction(2 ** (index - 1)) * Q ** p_depth1[index]
        for index in p_depth1
    )
    audit.check(
        "Leg B depth-1 staircase has P2=150/P91=302 and closes its sum",
        (p_depth1[2], p_depth1[91]) == (150, 302)
        and all(
            p_depth1[index] <= p_depth1[index + 1]
            for index in range(2, 91)
        )
        and tail1 < Fraction(1, 100 * (FLOOR_T + 1)),
        f"P2={p_depth1[2]}; P91={p_depth1[91]}; "
        f"budget_ratio={decimal_string(tail1*100*(FLOOR_T+1))}",
    )

    worst_distance = census["worst_distance"]
    if not isinstance(worst_distance, Fraction):
        raise TypeError("depth-two distance must be rational")
    p_depth2 = {
        index: bounded_threshold(
            lambda level, index=index: (
                89
                * 2 ** (index - 1)
                * 2**level
                * (FLOOR_T + 1)
                < worst_distance * 3**level
            )
        )
        for index in range(3, 92)
    }
    tail2 = sum(
        Fraction(2 ** (index - 1)) * Q ** p_depth2[index]
        for index in p_depth2
    )
    audit.check(
        "Leg B depth-2 staircase has P3=163/P91=313 and closes its sum",
        (p_depth2[3], p_depth2[91]) == (163, 313)
        and all(
            p_depth2[index] <= p_depth2[index + 1]
            for index in range(3, 91)
        )
        and (FLOOR_T + 1) * tail2 < worst_distance,
        f"P3={p_depth2[3]}; P91={p_depth2[91]}; "
        f"tail/distance="
        f"{decimal_string((FLOOR_T+1)*tail2/worst_distance)}",
    )

    live26 = FLOOR_T * 2**26 > (2**58 + 1) * 3**26
    live27 = FLOOR_T * 2**27 > (2**58 + 1) * 3**27
    envelope28 = (
        (FLOOR_T + 1) * Fraction(7, 3) * Q**28 + Fraction(1, 2)
        > LIVE_EDGE
    )
    envelope29 = (
        (FLOOR_T + 1) * Fraction(7, 3) * Q**29 + Fraction(1, 2)
        > LIVE_EDGE
    )
    audit.check(
        "Leg B depth-1 liveness boundary holds at 26 and fails at 27",
        live26 and not live27,
        f"margin26={FLOOR_T*2**26-(2**58+1)*3**26}; "
        f"margin27={FLOOR_T*2**27-(2**58+1)*3**27}",
    )
    audit.check(
        "Leg B necessary depth-2 envelope binds at 28/29",
        envelope28 and not envelope29,
    )
    audit.check(
        "Leg B G3 gives corr < 2^-15 and the stated upper location",
        X_STAR + 1 < 2**74
        and 3 * (FLOOR_T + 1) < 2 * X_STAR
        and Fraction(1 + 2**74, 2**90) < Fraction(1, 2**15),
    )

    coverage = 25 * comb(K - 489, 90)
    audit.check(
        "Leg B coverage lower bound is 25*C(K-489,90)",
        coverage.bit_length() == 5_619
        and len(str(coverage)) == 1_692
        and coverage > 10**1691,
        f"bits={coverage.bit_length()}; decimal_digits={len(str(coverage))}; "
        f"leading={str(coverage)[:16]}",
    )
    return {
        "exact_threshold": exact,
        "margin138": margin138,
        "margin139": margin139,
        "p_depth1": p_depth1,
        "p_depth2": p_depth2,
        "live26": live26,
        "live27": live27,
        "envelope28": envelope28,
        "envelope29": envelope29,
        "coverage": coverage,
    }


def leg_d_expm1_tail(
    arch: dict[str, object],
    audit: Audit,
) -> dict[str, object]:
    scale = 1 << 1_200
    # This leg needs the lambda uncertainty itself to be much smaller than the
    # degree-nine tail.  A 1000-decimal-digit (~3320-bit) bracket is therefore
    # computed afresh rather than reusing Leg A's floor-oriented 220-digit one.
    lambda_lower, lambda_upper = lambda_bracket(1_000)
    if not isinstance(lambda_lower, Fraction) or not isinstance(
        lambda_upper, Fraction
    ):
        raise TypeError("lambda endpoints must be rational")
    lower_scaled = floor_fraction(lambda_lower * scale)
    upper_scaled = ceil_fraction(lambda_upper * scale)
    if not 0 < lower_scaled <= upper_scaled < scale:
        raise ArithmeticError("scaled lambda is outside (0,1)")

    degree = 8
    truncated_upper = sum(
        ceildiv(
            upper_scaled**power,
            factorial(power) * scale ** (power - 1),
        )
        for power in range(1, degree + 1)
    )
    tail_bound = Fraction(
        upper_scaled ** (degree + 1),
        factorial(degree + 1)
        * scale ** (degree - 1)
        * (scale - upper_scaled),
    )
    repaired_upper = truncated_upper + ceil_fraction(tail_bound)
    # A rigorous lower bound on the true value uses nine positive terms at
    # lower_scaled/scale.
    true_lower = sum(
        Fraction(
            lower_scaled**power,
            factorial(power) * scale ** (power - 1),
        )
        for power in range(1, degree + 2)
    )
    old_upper = truncated_upper + 1
    shortfall_lower = true_lower - old_upper
    shortfall_upper = Fraction(repaired_upper - old_upper)
    shortfall_floor = floor_fraction(shortfall_lower)
    shortfall_ceil = ceil_fraction(shortfall_upper)

    grid_ok = True
    for value in (
        Fraction(1, 1_000),
        Fraction(1, 100),
        Fraction(1, 10),
        Fraction(1, 2),
        Fraction(9, 10),
    ):
        partial_tail = sum(
            value**power / factorial(power)
            for power in range(degree + 1, 81)
        )
        geometric = (
            value ** (degree + 1)
            / factorial(degree + 1)
            / (1 - value)
        )
        grid_ok &= partial_tail < geometric
    audit.check(
        "Leg D first-omitted-term geometric formula bounds the infinite tail",
        grid_ok and repaired_upper >= true_lower,
        "for d>=9, successive-term ratio u/(d+1) <= u < 1",
    )
    audit.check(
        "Leg D pre-repair eight-terms-plus-one-ulp bound is too small",
        old_upper < true_lower
        and 2**522 < shortfall_lower <= shortfall_upper < 2**523,
        f"certified_shortfall_ulps=[{shortfall_floor+1}, {shortfall_ceil}] "
        f"at scale 2^-1200",
    )
    return {
        "old_upper": old_upper,
        "repaired_upper": repaired_upper,
        "shortfall_lower": shortfall_lower,
        "shortfall_upper": shortfall_upper,
        "shortfall_floor": shortfall_floor,
        "shortfall_ceil": shortfall_ceil,
    }


def levels_below_last(word: tuple[int, ...]) -> list[int]:
    levels: list[int] = []
    for position, letter in enumerate(word[:-1], start=1):
        levels.extend([position] * (letter - 1))
    return levels


def certificate_components(
    word: tuple[int, ...],
    delta: int,
) -> tuple[Fraction, Fraction, Fraction] | None:
    if delta <= 0 or word[0] != 1 or word[-1] < 2:
        return None
    levels = levels_below_last(word)
    if not levels or (len(levels) > 1 and levels[0] == levels[1]):
        return None
    k = len(word)
    t_value = Fraction(3**k, delta)
    base = t_value * (1 + Q ** levels[0])
    tail = t_value * sum(
        Fraction(2 ** (index - 1)) * Q**level
        for index, level in enumerate(levels[1:], start=2)
    )
    correction = t_value * 2 ** len(levels) * Q**k
    return base, tail, correction


def interval_fires(
    components: tuple[Fraction, Fraction, Fraction],
    *,
    drop_tail: bool = False,
    drop_correction: bool = False,
) -> bool:
    base, tail, correction = components
    if drop_tail:
        tail = Fraction(0)
    if drop_correction:
        correction = Fraction(0)
    base_floor = floor_fraction(base)
    return base_floor < base - correction and base + tail < base_floor + 1


def leg_e_small_cells(audit: Audit) -> dict[str, object]:
    totals = {
        "all": 0,
        "positive": 0,
        "integral_positive": 0,
        "eligible_integral": 0,
        "fires": 0,
        "false_kills": 0,
        "drop_tail_fires": 0,
        "drop_tail_false": 0,
        "drop_corr_fires": 0,
        "drop_corr_false": 0,
        "identity_failures": 0,
    }
    integral_words: list[tuple[tuple[int, ...], int]] = []

    def process(word: tuple[int, ...], weight: int, carry_sum: int) -> None:
        totals["all"] += 1
        k = len(word)
        delta = 2**weight - 3**k
        if delta <= 0:
            return
        totals["positive"] += 1
        integral = carry_sum % delta == 0
        totals["integral_positive"] += int(integral)
        if integral:
            integral_words.append((word, carry_sum // delta))
        components = certificate_components(word, delta)
        if components is None:
            return
        totals["eligible_integral"] += int(integral)
        base, tail, correction = components
        x_value = Fraction(carry_sum, delta)
        totals["identity_failures"] += int(
            x_value != base + tail - correction
        )
        fires = interval_fires(components)
        drop_tail = interval_fires(components, drop_tail=True)
        drop_corr = interval_fires(components, drop_correction=True)
        totals["fires"] += int(fires)
        totals["false_kills"] += int(fires and integral)
        totals["drop_tail_fires"] += int(drop_tail)
        totals["drop_tail_false"] += int(drop_tail and integral)
        totals["drop_corr_fires"] += int(drop_corr)
        totals["drop_corr_false"] += int(drop_corr and integral)

    # Methodologically distinct from the author's product(): recursively carry
    # both the prefix exponent and the direct carry sum.
    for length in range(1, 9):
        word = [1] * length
        powers3 = [3 ** (length - 1 - position) for position in range(length)]

        def visit(
            position: int,
            prefix_weight: int,
            carry_sum: int,
        ) -> None:
            if position == length:
                process(tuple(word), prefix_weight, carry_sum)
                return
            term = powers3[position] * 2**prefix_weight
            for letter in range(1, 7):
                word[position] = letter
                visit(
                    position + 1,
                    prefix_weight + letter,
                    carry_sum + term,
                )

        visit(0, 0, 0)

    audit.check(
        "Leg E recursive enumeration has the exact all/positive-side census",
        totals["all"] == 2_015_538 and totals["positive"] == 2_014_585,
        f"all={totals['all']}; Delta>0={totals['positive']}; "
        f"Delta<=0={totals['all']-totals['positive']}",
    )
    audit.check(
        "Leg E direct carry identity holds on every certificate-eligible word",
        totals["identity_failures"] == 0,
    )
    audit.check(
        "Leg E certificate fires 1003 times and never on integral x",
        totals["fires"] == 1_003 and totals["false_kills"] == 0,
        f"fires={totals['fires']}; false_kills={totals['false_kills']}",
    )
    audit.check(
        "Leg E integral-input census exposes the false-kill subcheck's vacuity",
        totals["integral_positive"] == 8
        and integral_words
        == [((2,) * length, 1) for length in range(1, 9)]
        and totals["eligible_integral"] == 0
        and totals["drop_tail_false"] == totals["drop_corr_false"] == 0,
        f"integral_positive={totals['integral_positive']}; "
        f"integral_shapes=all-2 lengths 1..8; "
        f"eligible_integral={totals['eligible_integral']}; "
        f"natural_mutation_false_kills="
        f"{totals['drop_tail_false']}/{totals['drop_corr_false']}",
    )
    audit.check(
        "Leg E natural tail/correction mutations change firing counts",
        totals["drop_tail_fires"] == 1_373
        and totals["drop_corr_fires"] == 51_773,
        f"real/drop-tail/drop-corr="
        f"{totals['fires']}/{totals['drop_tail_fires']}/"
        f"{totals['drop_corr_fires']}",
    )

    # Exact saturation identities, checked on a finite grid in addition to
    # their literal algebraic form.
    saturation_ok = True
    for small_k in range(3, 9):
        for t in range(2, small_k):
            depth1 = Fraction(3**small_k) * (1 + Q**t)
            saturation_ok &= (
                depth1.denominator == 1
                and depth1
                == 3**small_k + 2**t * 3 ** (small_k - t)
            )
            for t_prime in range(t + 1, small_k):
                depth2 = Fraction(3**small_k) * (
                    1 + Q**t + 2 * Q**t_prime
                )
                saturation_ok &= (
                    depth2.denominator == 1
                    and depth2
                    == (
                        3**small_k
                        + 2**t * 3 ** (small_k - t)
                        + 2 ** (t_prime + 1) * 3 ** (small_k - t_prime)
                    )
                )
    audit.check(
        "Leg E depth-1/depth-2 saturation identities are exact integers",
        saturation_ok,
    )

    # The listed 3n-1 controls are outside the positive-Delta theorem domain.
    twin_letters: list[int] = []
    value = 17
    for _ in range(7):
        even_value = 3 * value - 1
        exponent = 0
        while even_value % 2 == 0:
            even_value //= 2
            exponent += 1
        twin_letters.append(exponent)
        value = even_value
    twin_ok = value == 17 and tuple(twin_letters) == (1, 1, 1, 2, 1, 1, 4)
    for offset in range(7):
        rotation = tuple(twin_letters[offset:] + twin_letters[:offset])
        delta = 2 ** sum(rotation) - 3 ** len(rotation)
        twin_ok &= delta < 0 and certificate_components(rotation, delta) is None
    audit.check(
        "Leg E listed twin rotations are untouched (and out of positive-Delta scope)",
        twin_ok,
        f"letters={tuple(twin_letters)}",
    )
    return totals


def run_controls(
    arch: dict[str, object],
    census: dict[str, object],
    thresholds: dict[str, object],
    tail: dict[str, object],
    small: dict[str, object],
) -> None:
    controls = Audit()
    shifted_floor_detected = any(
        floor_fraction((arch["t_lower"] + 1) * (1 + Q**t))
        != expected
        for t, expected in zip(range(2, 27), EXPECTED_BASE_FLOORS)
    )
    controls.check(
        "CONTROL FLIPPED Leg A: floor(T)+1 breaks a base-floor certificate",
        shifted_floor_detected,
    )
    controls.check(
        "CONTROL FLIPPED Leg B: s=138 fails the exact G2 boundary",
        thresholds["margin138"] <= 0,
        f"margin={thresholds['margin138']}",
    )
    controls.check(
        "CONTROL FLIPPED Leg B: declaring 140 least is rejected by s=139",
        thresholds["exact_threshold"] == 139,
    )
    controls.check(
        "CONTROL FLIPPED Leg B: t=27 is not depth-1 live-certified",
        not thresholds["live27"],
    )
    controls.check(
        "CONTROL FLIPPED Leg C: expected LIVE count 9653 is rejected",
        census["counts"] == (9_654, 741, 0)
        and census["counts"] != (9_653, 741, 0),
    )
    controls.check(
        "CONTROL FLIPPED Leg C: witness relabelled LIVE is rejected",
        census["witness"][4] == "NONLIVE-TESTED",
    )
    controls.check(
        "CONTROL FLIPPED Leg D: pre-repair bound misses the true tail",
        tail["old_upper"] < tail["repaired_upper"]
        and tail["shortfall_lower"] > 0,
        f"shortfall is between 2^522 and 2^523 ulps",
    )
    controls.check(
        "CONTROL FLIPPED Leg E: expected fire count 1002 is rejected",
        small["fires"] == 1_003 and small["fires"] != 1_002,
    )
    controls.check(
        "CONTROL FLIPPED Leg E: positive-side count cannot be called all-sign",
        small["all"] == 2_015_538
        and small["positive"] == 2_014_585
        and small["all"] - small["positive"] == 953,
        "the author skips 953 nonpositive-Delta words before its tested count",
    )

    # A deliberately broadened applicability guard plus the dropped-correction
    # mutation admits the genuine integral word (2,2), x=1.
    word = (2, 2)
    delta = 2 ** sum(word) - 3 ** len(word)
    direct_sum = 3 + 4
    base = Fraction(3 ** len(word), delta) * (1 + Q)
    broadened_drop_correction_fires = (
        floor_fraction(base) < base < floor_fraction(base) + 1
    )
    controls.check(
        "CONTROL FLIPPED Leg E: broadened/drop-correction mutant false-kills (2,2)",
        delta == direct_sum == 7
        and Fraction(direct_sum, delta) == 1
        and broadened_drop_correction_fires,
        "word=(2,2), S=Delta=7, x=1, base=15/7",
    )
    controls.finish()
    print("ALL PLANTED CONTROLS FLIPPED")


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    out_dir = args.out_dir.resolve()
    audit = Audit()
    arch = leg_a_decimal_bracket(audit)
    census = leg_c_depth_two(repo_root, out_dir, arch, audit)
    thresholds = leg_b_thresholds(census, audit)
    tail = leg_d_expm1_tail(arch, audit)
    small = leg_e_small_cells(audit)
    audit.finish()
    print("L574 INDEPENDENT MATHEMATICAL LEGS: ALL CHECKS PASS")
    if args.controls:
        run_controls(arch, census, thresholds, tail, small)
    return 0


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser()
    result.add_argument("--repo-root", type=Path, required=True)
    result.add_argument("--out-dir", type=Path, required=True)
    result.add_argument("--controls", action="store_true")
    return result


if __name__ == "__main__":
    raise SystemExit(run(parser().parse_args()))
