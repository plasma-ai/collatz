#!/usr/bin/env python3
"""Independent exact audit for Lot A/KAPPA.

The mathematical reproduction uses direct exponent enumeration and a single
common-denominator accumulator.  It does not import or execute the author's
closed-form/periodization checkers.  A separate mutation probe demonstrates
that one advertised "exit-determining" check in the pinned checker is
decorative.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path


def bernstein_prefix(bits: str) -> Fraction:
    """Directly sum the finite Bernstein series, one 1-position at a time."""
    numerator = 0
    ones = 0
    for exponent, bit in enumerate(bits):
        if bit == "1":
            numerator = 3 * numerator + 2**exponent
            ones += 1
    return Fraction(numerator, 3**ones)


def block(j: int) -> str:
    return "1" * (2 * j) + "0" * j


def block_data(j: int) -> tuple[Fraction, Fraction, Fraction]:
    word = block(j)
    a = bernstein_prefix(word)
    rho = Fraction(2 ** len(word), 3 ** word.count("1"))
    fixed = a / (1 - rho)
    return a, rho, fixed


def schedule(last_j: int) -> list[dict[str, int]]:
    rows: list[dict[str, int]] = []
    h = 0
    for j in range(2, last_j + 1):
        H = h + 2 * j
        N = 12 * H
        rows.append({"j": j, "h": h, "H": H, "N": N})
        h += 2 * j * N
    return rows


def first_differing_one(left: str, right: str) -> tuple[int, int, int]:
    le = [i for i, bit in enumerate(left) if bit == "1"]
    re = [i for i, bit in enumerate(right) if bit == "1"]
    for index, (x, y) in enumerate(zip(le, re)):
        if x != y:
            return index, x, y
    raise AssertionError("finite samples did not reach the first differing one")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    artifact_root = args.artifact_root.resolve()
    evidence = artifact_root / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "tail_fed_floor_instrument/evidence"
    )
    source = evidence / "compression_and_carry.py"
    if not source.is_file():
        raise SystemExit(f"missing pinned source: {source}")

    # The constant and the schedule are exact.
    c = Fraction(2**36, 3**23)
    assert c == 3 * Fraction(8, 9) ** 12
    assert c < Fraction(3, 4)
    rows = schedule(6)
    assert rows[:3] == [
        {"j": 2, "h": 0, "H": 4, "N": 48},
        {"j": 3, "h": 192, "H": 198, "N": 2376},
        {"j": 4, "h": 14448, "H": 14456, "N": 173472},
    ]

    # Direct finite summation of A_2^N_2 A_3^N_3.  The author's checker
    # instead composes affine block maps.  The unmaterialized tail begins at
    # stage 4 and is enclosed by [0,F_2].
    a2, rho2, fixed2 = block_data(2)
    _, rho3, fixed3 = block_data(3)
    assert (a2, rho2, fixed2, fixed3) == (
        Fraction(65, 81),
        Fraction(64, 81),
        Fraction(65, 17),
        Fraction(95, 31),
    )
    explicit_bits = block(2) * rows[0]["N"] + block(3) * rows[1]["N"]
    prefix_value = bernstein_prefix(explicit_bits)
    tail_scale = Fraction(
        2 ** len(explicit_bits), 3 ** explicit_bits.count("1")
    )
    lower_B = prefix_value
    upper_B = prefix_value + tail_scale * fixed2
    diff_lower = fixed2 - upper_B
    diff_upper = fixed2 - lower_B
    assert 0 < diff_lower <= diff_upper
    assert diff_upper < 4 * rho2 ** rows[0]["N"]
    assert 4 * rho2 ** rows[0]["N"] < Fraction(1, 3 ** (2 * rows[0]["H"]))
    assert fixed2.denominator < 3 ** rows[0]["H"]

    # Locate the first differing one by literal bit generation rather than by
    # a hand-entered exponent pair.
    left = block(2) * (rows[0]["N"] + 3)
    right = block(2) * rows[0]["N"] + block(3) * 3
    one_index, e_periodic, e_word = first_differing_one(left, right)
    assert (one_index, e_periodic, e_word) == (196, 294, 292)
    leading = Fraction(
        abs(2**e_periodic - 2**e_word), 3 ** (one_index + 1)
    )
    assert diff_lower > leading

    # Direct run-score and block-multiplier checks.  Expanding only the first
    # three stages suffices to falsify any sign/index error in the formula;
    # the displayed formulas then give the quantified monotonicity.
    scores: list[int] = []
    time = 0
    for row in rows[:3]:
        j = row["j"]
        for _ in range(row["N"]):
            scores.append(6 * j - 2 * time)
            time += 3 * j
        assert Fraction(3 ** (2 * j), 2 ** (3 * j)) > 1
    assert all(x > y for x, y in zip(scores, scores[1:]))
    assert all(4 * row["j"] >= 8 for row in rows)
    fixed_points = [block_data(j)[2] for j in range(2, 21)]
    assert all(x > y for x, y in zip(fixed_points, fixed_points[1:]))
    assert all(0 < value < fixed2 for value in fixed_points[1:])

    # Compression and triangle ratios are recomputed symbolically.
    kappas = [
        Fraction(row["h"] + 2 * row["j"] * row["N"], row["H"])
        for row in rows
    ]
    assert all(x < y for x, y in zip(kappas, kappas[1:]))
    assert kappas[0] == 48
    triangle = {
        delta: Fraction(2, 3)
        * Fraction(1 + 2**delta, 2**delta - 1)
        for delta in (1, 2, 3)
    }
    assert triangle == {
        1: Fraction(2),
        2: Fraction(10, 9),
        3: Fraction(6, 7),
    }

    # Evidence-contract attack 1: the pinned source advertises exact decisive
    # arithmetic, yet three predicates compare stored floats, and N5b uses the
    # literal predicate True.
    text = source.read_text(encoding="utf-8")
    float_predicate_fragments = [
        'growth_rows[k]["lower_bound_float"] <',
        'growth_rows[-1]["lower_bound_float"] >',
        'sparse_rows[k]["kappa_float"] <',
    ]
    assert all(fragment in text for fragment in float_predicate_fragments)
    assert (
        '"N5b both known Liouville witnesses on the page sit at Delta in {1, 2}",\n'
        "        True,"
    ) in text

    # Evidence-contract attack 2: mutate the asserted N5b boundary while
    # leaving its literal-True predicate untouched.  The checker still exits
    # zero and prints PASS for the false title.
    old = "N5b both known Liouville witnesses on the page sit at Delta in {1, 2}"
    new = "N5b both known Liouville witnesses on the page sit at Delta in {7, 8}"
    assert text.count(old) == 1
    with tempfile.TemporaryDirectory(prefix="lot_a_mutation_") as tmp:
        mutant = Path(tmp) / source.name
        mutant.write_text(text.replace(old, new), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(mutant), str(Path(tmp) / "out")],
            text=True,
            capture_output=True,
            timeout=120,
            check=False,
        )
    assert proc.returncode == 0
    assert f"PASS {new}" in proc.stdout

    # Logical attack on IX(e): the source labels bounded carry "not
    # necessary" without exhibiting a critical-band object satisfying B=n.
    # What is proved is only the conditional B=n => unbounded carry.  This
    # distinction is recorded rather than silently upgraded.
    result = {
        "result": "PASS_WITH_REFUTATION_FINDINGS",
        "arithmetic": "integers and fractions.Fraction only",
        "direct_prefix": {
            "bits": len(explicit_bits),
            "ones": explicit_bits.count("1"),
            "first_difference": [one_index, e_periodic, e_word],
            "difference_exceeds_leading": True,
        },
        "constant_c": [c.numerator, c.denominator],
        "kappas": [[x.numerator, x.denominator] for x in kappas],
        "triangle_ratios": {
            str(k): [v.numerator, v.denominator] for k, v in triangle.items()
        },
        "findings": [
            "N5b has literal predicate True and accepts a false boundary mutation",
            "three decisive checker predicates compare binary floats despite the exact-arithmetic claim",
            "IX(e) proves B=n implies unbounded carry but supplies no B=n witness, so 'not necessary' is not established without nonvacuity",
        ],
        "mutation_returncode": proc.returncode,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    reread = json.loads(args.output.read_text(encoding="utf-8"))
    assert reread == result
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
