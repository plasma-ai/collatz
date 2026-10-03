#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Disjoint, fail-loud audit battery for frozen L574.

The author brackets ``T`` with fixed-point integer atanh series and enumerates
small words one by one.  This verifier instead uses the standard library's
correctly-rounded Decimal logarithms, widens them by explicit decimal ulps,
then performs the exponential and every census comparison as exact Fractions
or cleared-denominator integers.  The small-word sign inventory is a
coefficient dynamic program rather than a word enumeration.  No author module
is imported; the author entry point is executed only in the final
reproducibility leg.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from decimal import Context, Decimal, ROUND_HALF_EVEN
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from common import Audit, CheckFailure, file_sha256, frozen_claim, require


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
FLOOR_T = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361
Q = Fraction(2, 3)
EDGE = 2**58
EXPECTED_FLOOR = 221_648_310_657_874_607
EXPECTED_TOTAL = 2_015_538
EXPECTED_POSITIVE = 2_014_585
EXPECTED_NONPOSITIVE = 953


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def parse_displayed_rational(refutation: str) -> tuple[Fraction, int]:
    pattern = re.compile(
        r"x - F < 2\^(?P<scale>\d+) "
        r"\(q\^(?P<t>\d+) \+ (?P<coefficient>\d+) q\^(?P<tp>\d+)\) "
        r"\+ 1/(?P<half>\d+) < 2\^(?P<bound>\d+)"
    )
    match = pattern.search(refutation)
    require(match is not None, "displayed q-power rational was not parsed")
    fields = {name: int(value) for name, value in match.groupdict().items()}
    require(fields["half"] == 2, "displayed constant is no longer one half")
    value = (
        2 ** fields["scale"]
        * (Q ** fields["t"] + fields["coefficient"] * Q ** fields["tp"])
        + Fraction(1, fields["half"])
    )
    return value, fields["bound"]


def word_cube_counts(max_k: int = 8, max_letter: int = 6) -> tuple[int, int, int]:
    """Count signs by coefficient convolution, never by generating words."""

    full = nonpositive = 0
    coefficients = [1]
    for k in range(1, max_k + 1):
        updated = [0] * (len(coefficients) + max_letter)
        for weight, multiplicity in enumerate(coefficients):
            for letter in range(1, max_letter + 1):
                updated[weight + letter] += multiplicity
        coefficients = updated
        full += max_letter**k
        nonpositive += sum(
            multiplicity
            for weight, multiplicity in enumerate(coefficients)
            if multiplicity and 2**weight <= 3**k
        )
    return full, full - nonpositive, nonpositive


def small_word_scan() -> dict[str, object]:
    """Recursively carry ``S`` through every small word.

    This traversal shares neither ``itertools.product`` nor the author's
    post-hoc ``S_of`` recomputation.  It is bounded by
    ``sum(6**k for k in range(1, 9))`` leaves.
    """

    positive = fires = false_kills = 0
    integral_words: list[tuple[int, ...]] = []

    def evaluate(word: tuple[int, ...], weight: int, carry_sum: int) -> None:
        nonlocal positive, fires, false_kills
        k = len(word)
        delta = 2**weight - 3**k
        if delta <= 0:
            return
        positive += 1
        fixed = Fraction(carry_sum, delta)
        if fixed.denominator == 1:
            integral_words.append(word)

        levels: list[int] = []
        for position, letter in enumerate(word[:-1], start=1):
            levels.extend([position] * (letter - 1))
        if (
            word[0] != 1
            or word[-1] < 2
            or not levels
            or (len(levels) > 1 and levels[1] == levels[0])
        ):
            return
        t_value = Fraction(3**k, delta)
        base = t_value * (1 + Q ** levels[0])
        tail = t_value * sum(
            Fraction(2**coefficient_exponent) * Q**level
            for coefficient_exponent, level in enumerate(levels[1:], start=1)
        )
        correction = t_value * 2 ** len(levels) * Q**k
        integer = floor_fraction(base - correction)
        fires_here = integer < base - correction and base + tail < integer + 1
        if fires_here:
            fires += 1
            if fixed.denominator == 1:
                false_kills += 1

    for k in range(1, 9):
        powers3 = [3 ** (k - 1 - position) for position in range(k)]

        def visit(
            position: int,
            prefix_weight: int,
            carry_sum: int,
            word: tuple[int, ...],
        ) -> None:
            if position == k:
                evaluate(word, prefix_weight, carry_sum)
                return
            term = powers3[position] * 2**prefix_weight
            for letter in range(1, 7):
                visit(
                    position + 1,
                    prefix_weight + letter,
                    carry_sum + term,
                    word + (letter,),
                )

        visit(0, 0, 0, ())

    return {
        "positive": positive,
        "fires": fires,
        "false_kills": false_kills,
        "integral_words": tuple(integral_words),
    }


def least_integer(predicate, cap: int) -> int:
    for value in range(1, cap + 1):
        if predicate(value):
            return value
    raise CheckFailure(f"bounded threshold scan exhausted cap={cap}")


def depth_one_thresholds() -> tuple[int, dict[int, int], int, int]:
    margin_138 = 3**138 - 200 * FLOOR_T * 2**138
    margin_139 = 3**139 - 200 * (FLOOR_T + 1) * 2**139
    exact = least_integer(
        lambda s: 200 * (FLOOR_T + 1) * 2**s < 3**s,
        500,
    )
    staircase = {
        index: least_integer(
            lambda p, index=index: (
                9_000
                * 2 ** (index - 1)
                * 2**p
                * (FLOOR_T + 1)
                < 3**p
            ),
            1_000,
        )
        for index in range(2, 92)
    }
    return exact, staircase, margin_138, margin_139


def outer_partition(edge: int = EDGE) -> dict[str, object]:
    """Reverse-enumerate the box using cleared integer inequalities."""

    live: list[tuple[int, int]] = []
    nonlive: list[tuple[int, int]] = []
    undecided: list[tuple[int, int]] = []
    witness_upper_floor = None
    for tp in range(400, 2, -1):
        denominator = 3**tp
        for t in range(min(28, tp - 1), 1, -1):
            # q^t + 2q^tp over the common denominator 3^tp.
            numerator = 2**t * 3 ** (tp - t) + 2 ** (tp + 1)
            lower_is_live = (
                FLOOR_T * numerator * 2**15 - denominator
                > edge * denominator * 2**15
            )
            upper_is_nonlive = (
                2 * (FLOOR_T + 1) * numerator + denominator
                <= 2 * edge * denominator
            )
            if lower_is_live:
                live.append((t, tp))
            elif upper_is_nonlive:
                nonlive.append((t, tp))
            else:
                undecided.append((t, tp))
            if (t, tp) == (28, 400):
                witness_upper_floor = (
                    2 * (FLOOR_T + 1) * numerator + denominator
                ) // (2 * denominator)
    return {
        "outer": len(live) + len(nonlive) + len(undecided),
        "live": live,
        "nonlive": nonlive,
        "undecided": undecided,
        "witness_upper_floor": witness_upper_floor,
    }


def decimal_ulp(value: Decimal) -> Fraction:
    exponent = value.as_tuple().exponent
    if exponent >= 0:
        return Fraction(10**exponent)
    return Fraction(1, 10 ** (-exponent))


def certified_t_interval(precision: int = 220) -> tuple[Fraction, Fraction]:
    """Rigorous T interval from correctly-rounded Decimal logs.

    ``decimal.Context.ln`` is correctly rounded.  We widen each returned value
    by one full last-place unit, propagate that interval with exact Fractions,
    and bound ``exp(u)-1`` by a positive Taylor sum plus a geometric tail.
    """

    context = Context(prec=precision, rounding=ROUND_HALF_EVEN)
    ln2 = context.ln(Decimal(2))
    ln3 = context.ln(Decimal(3))
    radius2 = decimal_ulp(ln2)
    radius3 = decimal_ulp(ln3)
    ln2_mid = Fraction(ln2)
    ln3_mid = Fraction(ln3)
    u_lo = A * (ln2_mid - radius2) - K * (ln3_mid + radius3)
    u_hi = A * (ln2_mid + radius2) - K * (ln3_mid - radius3)
    require(
        0 < u_lo <= u_hi < 1,
        f"precision {precision} cannot certify 0<u<1",
    )

    degree = 12
    expm1_lo = sum(
        u_lo**power / factorial(power) for power in range(1, degree + 1)
    )
    expm1_hi_partial = sum(
        u_hi**power / factorial(power) for power in range(1, degree + 1)
    )
    first_omitted = u_hi ** (degree + 1) / factorial(degree + 1)
    expm1_hi = expm1_hi_partial + first_omitted / (1 - u_hi)
    require(0 < expm1_lo <= expm1_hi, "expm1 interval is invalid")
    return 1 / expm1_hi, 1 / expm1_lo


def distance_interval(
    t_lo: Fraction,
    t_hi: Fraction,
    multiplier: Fraction,
) -> tuple[int, Fraction, Fraction]:
    lo, hi = t_lo * multiplier, t_hi * multiplier
    base_floor = floor_fraction(lo)
    require(floor_fraction(hi) == base_floor, "base interval straddles an integer")
    midpoint = Fraction(2 * base_floor + 1, 2)
    if hi <= midpoint:
        return base_floor, lo - base_floor, hi - base_floor
    if lo >= midpoint:
        return base_floor, base_floor + 1 - hi, base_floor + 1 - lo
    return (
        base_floor,
        min(lo - base_floor, base_floor + 1 - hi),
        Fraction(1, 2),
    )


def distance_census() -> dict[str, object]:
    t_lo, t_hi = certified_t_interval(220)
    require(
        floor_fraction(t_lo) == floor_fraction(t_hi) == FLOOR_T,
        "independent T interval does not reproduce floor(T)",
    )
    depth_one = {
        t: distance_interval(t_lo, t_hi, 1 + Q**t)
        for t in range(2, 27)
    }
    rows: dict[tuple[int, int], tuple[int, Fraction, Fraction]] = {}
    # Reverse order differs from the author's t-major enumeration.
    for tp in range(400, 2, -1):
        for t in range(min(28, tp - 1), 1, -1):
            rows[(t, tp)] = distance_interval(
                t_lo,
                t_hi,
                1 + Q**t + 2 * Q**tp,
            )
    worst_pair = min(rows, key=lambda pair: rows[pair][1])
    worst_lower = rows[worst_pair][1]
    worst_upper = rows[worst_pair][2]
    other_lower = min(
        interval[1] for pair, interval in rows.items() if pair != worst_pair
    )
    return {
        "t_lo": t_lo,
        "t_hi": t_hi,
        "depth_one": depth_one,
        "rows": rows,
        "worst_pair": worst_pair,
        "worst_lower": worst_lower,
        "worst_upper": worst_upper,
        "other_lower": other_lower,
    }


def depth_two_staircase(distance: Fraction) -> tuple[dict[int, int], Fraction]:
    staircase = {
        index: least_integer(
            lambda p, index=index: (
                89
                * 2 ** (index - 1)
                * 2**p
                * (FLOOR_T + 1)
                < distance * 3**p
            ),
            1_000,
        )
        for index in range(3, 92)
    }
    tail = sum(
        Fraction(2 ** (index - 1)) * Q ** staircase[index]
        for index in staircase
    )
    return staircase, tail


def run_author(claim: Path, out_dir: Path) -> tuple[str, int, int, int]:
    generated = out_dir / "author_generated"
    generated.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(
        [
            sys.executable,
            str(claim / "evidence" / "main.py"),
            "--out-dir",
            str(generated),
        ],
        cwd=claim / "evidence",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    output = completed.stdout
    (out_dir / "author_stdout.txt").write_text(output)
    lines = output.splitlines()
    theorem_start = lines.index("==== running util/theorem_g.py")
    depth_start = lines.index("==== running util/depth2.py")
    theorem_passes = sum(
        line.startswith("PASS  ") for line in lines[theorem_start:depth_start]
    )
    depth_passes = sum(line.startswith("PASS  ") for line in lines[depth_start:])
    return output, completed.returncode, theorem_passes, depth_passes


def controls(
    audit: Audit,
    claim: Path,
    out_dir: Path,
    parsed_value: Fraction,
    exact_threshold: int,
    partition: dict[str, object],
    distances: dict[str, object],
    author_output: str,
    author_returncode: int,
) -> None:
    audit.control(
        "floor+1 is rejected",
        floor_fraction(parsed_value) != EXPECTED_FLOOR + 1,
    )
    doubled_low_term = 2**74 * (2 * Q**28 + 2 * Q**400) + Fraction(1, 2)
    audit.control(
        "doubling q^28 destroys the displayed <2^58 bound",
        not doubled_low_term < 2**58,
    )

    audit.control(
        "off-by-one K range changes the word-cube inventory",
        word_cube_counts(max_k=7)
        != (EXPECTED_TOTAL, EXPECTED_POSITIVE, EXPECTED_NONPOSITIVE),
    )
    mutant_word = (2, 2)
    mutant_delta = 2 ** sum(mutant_word) - 3 ** len(mutant_word)
    mutant_sum = 3 + 4
    mutant_base = Fraction(3**2, mutant_delta) * (1 + Q)
    audit.control(
        "broadened guard/drop-correction mutation falsely kills (2,2)",
        mutant_sum == mutant_delta
        and floor_fraction(mutant_base) < mutant_base
        < floor_fraction(mutant_base) + 1,
        f"S=Delta={mutant_delta}; x=1; base={mutant_base}",
    )

    audit.control(
        "false least exact threshold 140 is rejected",
        exact_threshold != 140,
    )
    failure_crossing = (
        (3**138 + 200 * 2**138 - 1) // (200 * 2**138)
    ) - 1
    success_strict_max = (3**139 - 1) // (200 * 2**139)
    audit.control(
        "crossing the exact 138 lower boundary reverses its failure sign",
        3**138 - 200 * failure_crossing * 2**138 > 0,
        f"mutated_floor={failure_crossing}",
    )
    audit.control(
        "crossing the exact 139 upper boundary reverses its success sign",
        3**139 - 200 * (success_strict_max + 1) * 2**139 <= 0,
        f"mutated_floor={success_strict_max}",
    )

    shifted = outer_partition(2**57)
    real_counts = (
        len(partition["live"]),
        len(partition["nonlive"]),
        len(partition["undecided"]),
    )
    shifted_counts = (
        len(shifted["live"]),
        len(shifted["nonlive"]),
        len(shifted["undecided"]),
    )
    audit.control(
        "moving the cleared edge from 2^58 to 2^57 changes the partition",
        shifted_counts != real_counts,
        f"2^58={real_counts}, 2^57={shifted_counts}",
    )

    audit.control(
        "the false stronger distance floor >1e-3 is rejected",
        distances["worst_lower"] <= Fraction(1, 1_000),
    )
    try:
        certified_t_interval(40)
    except CheckFailure:
        starved_rejected = True
    else:
        starved_rejected = False
    audit.control(
        "precision-starved logarithm interval aborts rather than certifies",
        starved_rejected,
    )

    total_passes = sum(
        line.startswith("PASS  ") for line in author_output.splitlines()
    )
    audit.control(
        "wrong advertised author PASS count 45 is rejected",
        author_returncode == 0 and total_passes != 45,
        f"actual={total_passes}",
    )
    mutation_out = out_dir / "author_mutation_generated"
    mutation_out.mkdir(parents=True, exist_ok=True)
    mutation = subprocess.run(
        [
            sys.executable,
            str(claim / "evidence" / "util" / "depth2.py"),
            "--out-dir",
            str(mutation_out),
            "--expected-outer",
            "10394",
        ],
        cwd=claim / "evidence",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    (out_dir / "author_mutation_stdout.txt").write_text(mutation.stdout)
    audit.control(
        "author depth-two expected-count mutation exits nonzero",
        mutation.returncode != 0
        and "FAIL  outer box has the expected 10395 pairs" in mutation.stdout,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    audit = Audit()

    with tempfile.TemporaryDirectory(prefix="frozen_", dir=out_dir) as temporary:
        claim, archive_digest = frozen_claim(
            repo_root,
            Path(temporary) / "archive",
        )
        index_text = (claim / "_index.md").read_text()
        proof_text = (claim / "_proof.md").read_text()
        refutation_text = (claim / "_refutation.md").read_text()
        require("depends_on: [L2, L229, L370, L575]" in index_text, "dependency row changed")

        displayed, displayed_bound = parse_displayed_rational(refutation_text)
        audit.check(
            "leg 1: repaired displayed rational has the exact stated floor",
            floor_fraction(displayed) == EXPECTED_FLOOR,
            f"floor={floor_fraction(displayed)}",
        )
        audit.check(
            "leg 1: repaired floor is strictly between 2^57 and 2^58",
            2**57 < displayed < 2**58 and displayed_bound == 58,
        )

        counts = word_cube_counts()
        audit.check(
            "leg 2: coefficient DP gives full/positive/nonpositive counts",
            counts == (EXPECTED_TOTAL, EXPECTED_POSITIVE, EXPECTED_NONPOSITIVE),
            f"actual={counts}",
        )
        audit.check(
            "leg 2: repaired proof says the 953 nonpositive words are skipped",
            "the 953 nonpositive-Delta words are skipped" in proof_text,
        )
        small_scan = small_word_scan()
        expected_integral = tuple((2,) * length for length in range(1, 9))
        audit.check(
            "leg 2: recursive carry scan reproduces 1003 fires and zero false kills",
            small_scan["positive"] == EXPECTED_POSITIVE
            and small_scan["fires"] == 1_003
            and small_scan["false_kills"] == 0,
            "positive="
            f"{small_scan['positive']}; fires={small_scan['fires']}; "
            f"false_kills={small_scan['false_kills']}",
        )
        audit.check(
            "leg 2: the no-false-kill subcheck has no eligible integral input",
            small_scan["integral_words"] == expected_integral
            and all(word[0] != 1 for word in expected_integral),
            f"integral_words={small_scan['integral_words']}",
        )

        exact, staircase1, margin138, margin139 = depth_one_thresholds()
        audit.check(
            "leg 3: exact G2 endpoint signs give least threshold 139",
            margin138 < 0 < margin139 and exact == 139,
            f"margin138={margin138}; margin139={margin139}",
        )
        audit.check(
            "leg 3: uniform staircase is sufficient, with endpoints 150/302",
            (staircase1[2], staircase1[91]) == (150, 302)
            and all(
                staircase1[index] <= staircase1[index + 1]
                for index in range(2, 91)
            ),
        )
        coverage = 25 * comb(K - 489, 90)
        audit.check(
            "leg 3: gapped-subset count is exactly 25*C(K-489,90)",
            coverage > 10**1690,
            f"decimal_exponent={len(str(coverage)) - 1}",
        )
        audit.check(
            "leg 3: candidate cap 114 is disjoint from exact threshold 139",
            114 < exact,
        )
        audit.check(
            "leg 3: +/-1 floor perturbations preserve both signs (not controls)",
            3**138 - 200 * (FLOOR_T - 1) * 2**138 < 0
            and 3**139 - 200 * (FLOOR_T + 2) * 2**139 > 0,
        )

        partition = outer_partition()
        partition_counts = (
            len(partition["live"]),
            len(partition["nonlive"]),
            len(partition["undecided"]),
        )
        audit.check(
            "leg 4: integer reverse census is 9654/741/0 over 10395 pairs",
            partition["outer"] == 10_395
            and partition_counts == (9_654, 741, 0),
            f"actual={partition_counts}",
        )
        audit.check(
            "leg 4: (28,400) is nonlive with the exact upper floor",
            (28, 400) in partition["nonlive"]
            and partition["witness_upper_floor"] == 131_831_103_859_811_964,
            f"upper_floor={partition['witness_upper_floor']}",
        )

        distances = distance_census()
        depth_one_ok = all(
            lower > Fraction(1, 100) and upper < Fraction(99, 100)
            for _, lower, upper in distances["depth_one"].values()
        )
        audit.check(
            "leg 5: independent Decimal/Fraction bracket certifies all 25 bases",
            depth_one_ok,
        )
        audit.check(
            "leg 5: all 10395 bases avoid integers and none is within 1e-6",
            len(distances["rows"]) == 10_395
            and all(
                interval[1] > Fraction(1, 10**6)
                for interval in distances["rows"].values()
            ),
        )
        audit.check(
            "leg 5: true least-distance pair is uniquely (5,119), >1e-4",
            distances["worst_pair"] == (5, 119)
            and distances["worst_lower"] > Fraction(1, 10_000)
            and distances["worst_upper"] < distances["other_lower"],
            "pair="
            f"{distances['worst_pair']}; lower≈"
            f"{float(distances['worst_lower']):.12g}; next_lower≈"
            f"{float(distances['other_lower']):.12g}",
        )
        staircase2, tail2 = depth_two_staircase(distances["worst_lower"])
        audit.check(
            "leg 5: depth-two staircase endpoints 163/313 bound its full tail",
            (staircase2[3], staircase2[91]) == (163, 313)
            and all(
                staircase2[index] <= staircase2[index + 1]
                for index in range(3, 91)
            )
            and (FLOOR_T + 1) * tail2 < distances["worst_lower"],
        )

        author_output, author_returncode, theorem_passes, depth_passes = run_author(
            claim,
            out_dir,
        )
        print("===== FROZEN AUTHOR OUTPUT BEGIN =====")
        print(author_output.rstrip())
        print("===== FROZEN AUTHOR OUTPUT END =====")
        generated_table = out_dir / "author_generated" / "depth2.tsv"
        committed_table = claim / "evidence" / "output" / "depth2.tsv"
        generated_summary = out_dir / "author_generated" / "depth2_summary.txt"
        committed_summary = claim / "evidence" / "output" / "depth2_summary.txt"
        audit.check(
            "leg 6: author exits 0; 24 theorem rows plus 20 depth rows print",
            author_returncode == 0
            and theorem_passes == 24
            and depth_passes == 20
            and "L574 EVIDENCE: ALL LEGS PASS" in author_output,
            f"returncode={author_returncode}; passes={theorem_passes}+{depth_passes}",
        )
        audit.check(
            "leg 6: regenerated census artifacts match committed snapshots",
            file_sha256(generated_table) == file_sha256(committed_table)
            and file_sha256(generated_summary) == file_sha256(committed_summary)
            and sum(1 for _ in generated_table.open()) == 10_396,
            f"table_sha256={file_sha256(generated_table)}",
        )

        if args.controls:
            controls(
                audit,
                claim,
                out_dir,
                displayed,
                exact,
                partition,
                distances,
                author_output,
                author_returncode,
            )

        summary = {
            "archive_sha256": archive_digest,
            "displayed_floor": floor_fraction(displayed),
            "word_counts": {
                "full": counts[0],
                "positive_delta": counts[1],
                "nonpositive_delta": counts[2],
                "certificate_fires": small_scan["fires"],
                "false_kills": small_scan["false_kills"],
                "integral_inputs": len(small_scan["integral_words"]),
            },
            "threshold": exact,
            "threshold_margins": {"s138": margin138, "s139": margin139},
            "partition": {
                "outer": partition["outer"],
                "live": partition_counts[0],
                "nonlive": partition_counts[1],
                "undecided": partition_counts[2],
                "witness_upper_floor": partition["witness_upper_floor"],
            },
            "distance": {
                "pair": list(distances["worst_pair"]),
                "lower": str(distances["worst_lower"]),
                "upper": str(distances["worst_upper"]),
            },
            "author_passes_printed": theorem_passes + depth_passes,
            "author_check_sites": 24 + 10,
        }
        (out_dir / "summary.json").write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n"
        )

    audit.finish()
    print("L574 INDEPENDENT BATTERY: ALL REAL LEGS PASS")
    if args.controls:
        print("L574 INDEPENDENT BATTERY: ALL PLANTED CONTROLS FLIPPED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckFailure as error:
        print(f"FAIL  {error}", file=sys.stderr)
        raise SystemExit(1)
