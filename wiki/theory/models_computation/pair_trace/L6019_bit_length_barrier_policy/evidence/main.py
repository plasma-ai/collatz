"""Verify five fixed-source failures of the twice-bit-length forward policy.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence/main.py

Both modes run all retained witnesses. Each CRT parameter is reconstructed;
every prefix through the first side event and every original prefix through
its first descent is checked. Exact integers/Fraction, tools, and L6016's
retained trajectory helper. Normally seconds, no output files. This checks
the specified finite policy, not impossibility of a joint-survival supplier.
"""

from fractions import Fraction as F
from pathlib import Path
import json
import runpy

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
helpers = runpy.run_path(str(HERE.parents[1] / (
    "L6016_shifted_completion_comparison/evidence/util/completion.py"
)))
require, trajectory = helpers["require"], helpers["trajectory"]


def stopped(row, target):
    return row.clock < 1 or row.completion >= target.completion or row.shifted >= target.shifted


def main():
    evidence_parser("Exact bit-length-policy refutation; full in both modes.").parse_args()
    checker = Checker()
    source, time = 16199998659579, 44
    base = trajectory(source, time)[-1]
    require(F(3, 4) * base.clock < 1
            and F(3, 4) * base.value + F(1, 4) < source,
            "uniform affine descent inequality at the least parameter")
    base_side = trajectory(source + 4, time)[-1]
    witnesses = json.loads((HERE / "assets/witnesses.json").read_text())
    require([(r["extra_odd_steps"], r["ternary_count_cutoff"]) for r in witnesses]
            == [(8, 2), (24, 4), (64, 8), (96, 12), (128, 16)], "exact witness domain")
    for witness in witnesses:
        h, k = witness["extra_odd_steps"], witness["ternary_count_cutoff"]
        binary, ternary = 2**h, 3**k
        first = (-(base_side.value + 1) * pow(3**31, -1, binary)) % binary
        second = ((3 - source) * pow(2**time, -1, ternary)) % ternary
        parameter = first + binary * ((second - first) * pow(binary, -1, ternary) % ternary)
        n, y = source + 2**time * parameter, source + 4 + 2**time * parameter
        require(parameter == witness["parameter"] and n == witness["source"],
                "CRT reconstructs the retained fixed integer")
        require(n.bit_length() == witness["source_bits"]
                and 2 * n.bit_length() == witness["policy_cap"], "actual source height")
        require(n % ternary == 3 and y % ternary == 7, "complete bounded-count guard class")
        original = trajectory(n, time + 2)
        target = original[time]
        event_time = witness["first_side_event"]
        side = trajectory(y, max(event_time, time + h))
        require(target.word == "11011011010" * 4, "actual original word")
        require(n < y < target.completion, "candidate in physical source pool")
        require(side[time].clock == 27 * target.clock
                and side[time].value + 1 == 27 * (target.value - 1),
                "coupled clocks and endpoints")
        require(target.completion - side[time].shifted == 1 / target.clock,
                "positive all-odd margin")
        require(side[time + h].word[time:] == "1" * h, "prescribed actual odd extension")
        require(all(not stopped(row, target) for row in side[:event_time])
                and stopped(side[event_time], target), "exact first side stopping event")
        require(event_time > 2 * n.bit_length(), "proposed height horizon fails")
        require(target.value % 4 == 1, "coupling forces original next 10")
        require(all(row.clock >= 1 and row.value >= n for row in original[:46]),
                "no earlier original contraction or descent")
        require(original[46].clock == F(3, 4) * target.clock < 1
                and original[46].value == witness["smaller_descent_value"] < n,
                "original first descent at 46")
        checker.check(f"fixed height-{n.bit_length()} witness and its original descent", True)

    # Positive carry bounds a strict incoming-gain source at 7 by 1,...,6.
    for smaller in range(1, 7):
        value, seen = smaller, set()
        for _ in range(100):
            require(value != 7, "completed smaller-source trajectory avoids 7")
            if value in seen:
                break
            seen.add(value)
            value = (3 * value + 1) // 2 if value & 1 else value // 2
        else:
            raise RuntimeError("smaller-source completion certificate exhausted")
    checker.check("incoming gains with the bounded ternary conductor reduce to target 7", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
