"""Replay complete moment majorants and the signed-cycle obstruction.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence/main.py

The full finite domain also runs with --quick. Allow one minute, one thread,
and 4 GiB. Exact rational comparisons certify every upper bound. Nothing is
written. Finite replay is not independent review or a cofinal H1 estimate.
"""

from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / "L3717_ordered_character_corrections/evidence/util"
sys.path.insert(0, str(COMMON))
sys.path.insert(0, str(HERE / "util"))

from hermite import run
from moment_arithmetic import full_moments, gauss2, log_bounds
from polynomials import checker, mul, norm, orbit, require


def main():
    evidence_parser(__doc__).parse_args()
    print("Full declared finite domain; --quick has the same coverage.")
    cases = json.loads((HERE / "assets/cases.json").read_text())
    require(len(cases["upper"]) == 7, "seven complete moment cases")
    require(cases["cycle_m"] == [1, 2, 4, 8, 16, 32], "cycle formula finite coverage")
    for row in cases["upper"]:
        result = run(
            **{k: row[k] for k in ["n", "N", "a", "c", "seed", "period"]},
            max_level=len(row["energy_upper"]) + 1,
        )
        require(
            result["moments"] == row["moments"],
            "complete moments independently recomputed",
        )
        prior = Q(result["moments"][1])
        for certificate, expected in zip(result["certificates"], row["energy_upper"]):
            upper = Q(certificate["energy_upper"])
            require(upper == Q(expected), "retained rational energy certificate")
            require(
                log_bounds(upper)[0] >= Q(certificate["mass_upper"]),
                "energy display is an outward certified upper bound",
            )
            require(upper <= prior, "tested certificate hierarchy decreases")
            prior = upper
    for m in cases["cycle_m"]:
        xs = orbit(5, 3, -1, 3 * m)
        graph = {(t, Q(x - 1)): 1 for t, x in enumerate(xs)}
        q = {(0, Q(1)): 1, (1, Q(3, 2)): -1}
        actual, _ = full_moments(q, graph)
        expected = [
            1,
            2 + 2 * m,
            4 * m**3 + 10 * m + 6,
            11 * m**5 + 29 * m**3 + 52 * m + 20,
        ]
        require(actual == expected, "signed-cycle moments from full products")
        periodic = {(0, Q(1)): 1, (3, Q(1)): -1}
        require(
            norm(periodic) + norm(mul(periodic, graph)) <= 8,
            "signed cycle periodic multiplier pays complete energy",
        )
    # These values use the proved polynomial formula, not a large orbit expansion.
    for m in [64, 128, 256, 512, 1024, 4096]:
        moments = [
            1,
            2 + 2 * m,
            4 * m**3 + 10 * m + 6,
            11 * m**5 + 29 * m**3 + 52 * m + 20,
        ]
        certificate = gauss2(moments)
        require(
            Q(certificate["energy_upper"]) > m / Q(2),
            "loose fixed-level cycle certificate",
        )
        require(
            log_bounds(Q(certificate["energy_upper"]))[0]
            >= Q(certificate["mass_upper"]),
            "cycle formula upper enclosure",
        )
    print(
        "Replayed seven moment cases, all rational Hermite bases, six full-product "
        "cycle checks and six larger evaluations of the proved cycle formula."
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
