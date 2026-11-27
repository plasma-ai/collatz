"""Recompute exact congruence, packet, protected-entry and reflection checks.

Run with uv run --no-sync python and this repository-relative path from the
repository root. Uses integer/Fraction arithmetic and the shared tools package.
Expected to finish within a few minutes using less than 1 GiB. Full coverage
is described in the evidence index; no external data, scratch or Lean is used.
The all-depth implications are supplied by the written proofs, not finite tests.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

from util.checks import require
from util.histories import replay
from util.packet import packet_tests, protected_entries, small_formal_sources
from util import cycles, rational_centers, reflections, phases
from util.windows import finite_window, formal_and_height

BOUNDS = (F(1579, 1035), F(4018441, 2263545), F(251, 115))


def known_cycles():
    rows = [cycles.scan_original(f, B) for f, B in zip(replay()["histories"], BOUNDS)]
    require(
        [r["stats"]["parameter_pairs"] for r in rows] == [1831, 6911, 15665],
        "complete known-cycle parameter domains",
    )
    require(
        all(r["stats"]["congruence_hits"] == 0 for r in rows),
        "no necessary known-cycle congruence",
    )
    return dict(
        calibration=cycles.calibration(),
        cycles=cycles.negative_cycles(),
        originals=rows,
    )


def rational_templates():
    rows = [rational_centers.scan(f, B) for f, B in zip(replay()["histories"], BOUNDS)]
    require(
        len(rational_centers.templates()) == 19,
        "nineteen declared literal primitive templates",
    )
    require(
        [r["parameter_pairs"] for r in rows] == [428, 1339, 2935],
        "complete rational-center parameter domains",
    )
    require(
        all(r["arithmetic_hits"] == 0 for r in rows), "no rational-center congruence"
    )
    return dict(
        calibration=rational_centers.calibrate(),
        templates=rational_centers.templates(),
        originals=rows,
    )


def reflected(phased=False):
    module = phases if phased else reflections
    rows = []
    for f, B in zip(replay()["histories"], BOUNDS):
        n = f["original"]
        anchors = [f["entry_steps"] + 7 * j for j in range(f["K"] + 1)]
        for u in (n, n + 2):
            cand, stats = module.candidate_bank(n, B, u)
            hits = reflections.match_candidates(n, cand, anchors)
            require(
                stats["arithmetic_hits"] == 0 and not hits,
                "complete original-dependent reflection exclusion",
            )
            rows.append(
                dict(original=n, reflected=u, blocks=f["K"], stats=stats, hits=hits)
            )
    expected = (
        [2558, 17861, 7032, 31447, 20916, 51577]
        if phased
        else [1830, 4594, 6575, 14417, 16191, 28231]
    )
    require(
        [r["stats"]["parameter_pairs"] for r in rows] == expected,
        "complete bounded reflection domains",
    )
    if phased:
        return dict(originals=rows, unit_threshold=phases.unit_period_threshold())
    return dict(
        originals=rows,
        calibrations=reflections.calibrations(),
        complete_sources=reflections.complete_unit_sources(),
        variable_centers=reflections.unit_hard_instance(),
        native_reflections=reflections.reflection_controls(),
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    legs = [
        ("complete_originals_and_controls", replay),
        ("literal_zero_residue_packet", packet_tests),
        ("protected_entry_constants", protected_entries),
        ("formal_small_positive_paths", small_formal_sources),
        ("exact_ternary_window", finite_window),
        ("formal_survivors_and_original_height", formal_and_height),
        ("known_negative_cycles", known_cycles),
        ("rational_negative_centers", rational_templates),
        ("original_dependent_reflections", reflected),
        ("partial_copy_reflections", lambda: reflected(True)),
    ]
    for name, run in legs:
        try:
            value = run()
            (output / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n")
            checker.check(name, True)
        except (
            ValueError,
            KeyError,
            IndexError,
            TypeError,
            ZeroDivisionError,
            OSError,
        ) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
