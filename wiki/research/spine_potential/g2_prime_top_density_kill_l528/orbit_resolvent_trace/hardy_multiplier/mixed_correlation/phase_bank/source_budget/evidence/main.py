# ruff: noqa: E402
"""Exact finite evidence for the same-source endpoint and scale budget.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/main.py

Checks: unchanged-space endpoint comparisons; exact dyadic alias counts;
shifted-cycle roots and full-pd witnesses; coupled parity windows through
formal cut 2^32; scale-closed successor Gram systems and their three-term
dissipation; complete-source counterexamples to scale contraction; all-lag
halving controls; paid deeper cutoffs; independent block-Schur identities;
fixed-time spatial moments and complete periodic-tail identities.

All deciding arithmetic is integer or rational (python-flint). Large cycle
cuts use closed exact correlations, never orbit allocation. The shifted-word
census covers h<=18, with the positive-root scan limited to h<=9 and
|delta|<=2^(2h). Other orbit cuts are at most 512, except finite completed
halving controls of length 512. No cached success or private input is read.
All assertions are optimization-safe and failure is propagated by Checker.
The checks supplement author proofs; they prove neither the infinite supplier
nor the all-N source lower bound by finite extrapolation.

Dependencies: repository tools, python-flint, and the adjacent retained-bank,
mixed-correlation and formal-control helpers. Expected runtime: a few minutes.
--quick retains full coverage. --outdir optionally writes disposable records.
"""

from pathlib import Path
import json
import os
import sys

for variable in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
    os.environ[variable] = "1"

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
import endpoint_grid
import shifted_cycle
import amortized_parity
import scale_dissipation
import scale_witnesses
import deep_scale
import persistent_source
from flint import fmpq
from phase_guard import require


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        data = records["endpoint_grid"] = endpoint_grid.run()
        require(
            [
                len(data[key])
                for key in [
                    "endpoints",
                    "retained_endpoints",
                    "aliases",
                    "grams",
                    "nonorbit_forcing",
                ]
            ]
            == [160, 150, 60, 30, 6],
            "endpoint and grid coverage",
        )
        glide = [
            row
            for row in data["aliases"]
            if row["source"] == "glide" and row["N"] == 512
        ]
        require(
            [(v["q"], v["continuous_pairs"], v["modular_pairs"]) for v in glide]
            == [(9, 0, 5807), (512, 0, 0)],
            "exact coarse-grid false collisions",
        )
        checker.check("310 endpoint systems, 90 grid tests, six forcing failures", True)

        data = records["shifted_cycle"] = shifted_cycle.run()
        require(
            len(data["sources"]) == 10 and len(data["census"]) == 18,
            "shifted-cycle coverage",
        )
        require(
            [row["maximum"] for row in data["census"][:9]]
            == [1, 3, 4, 3, 6, 4, 6, 11, 6],
            "positive-root census",
        )
        row = data["census"][7]
        require(
            row["delta"] == -58530
            and len(row["roots"]) == 11
            and len(row["shallow_roots"]) == 2
            and len(row["maximum_chain"]) == 1,
            "root incidence witness",
        )
        checker.check(
            "shifted-cycle identities, positivity and common-suffix controls", True
        )

        data = records["amortized_parity"] = amortized_parity.run()
        require(
            len(data["adjacent"]) == 90 and len(data["long"]) == 12,
            "amortized parity coverage",
        )
        row = next(v for v in data["adjacent"] if v["r"] == 0 and v["B"] == 2**32)
        require(
            fmpq(row["cumulative"]["cross"]) < -1
            and fmpq(1, 6) < fmpq(row["cumulative"]["gain"]) < fmpq(1, 5)
            and fmpq(row["cumulative"]["separate"]) > fmpq(8, 5),
            "separate parity accumulation retains a large negative cross term",
        )
        checker.check("102 exact coupled windows through cut 2^32", True)

        data = records["scale_dissipation"] = scale_dissipation.run()
        rows = [row for block in data for row in block["rows"]]
        require(
            len(data) == 70
            and len(rows) == 490
            and sum("dissipation" in row for row in rows) == 420,
            "scale-closed bank coverage",
        )
        source27 = next(v for v in data if v["source"] == "source27" and v["N"] == 64)
        require(
            [fmpq(v["w"]) for v in source27["rows"][:4]]
            == [fmpq(64, 65), fmpq(16, 17), fmpq(4, 5), fmpq(1, 2)],
            "complete source-27 constant-bank profile",
        )
        checker.check("490 successor systems and 420 complete scale identities", True)

        data = records["scale_witnesses"] = scale_witnesses.run(data)
        require(
            len(data["shallow_counterexamples"]) == 4
            and len(data["constant_profiles"]) == 30
            and len(data["completed_power_controls"]) == 6,
            "source-charge witness coverage",
        )
        row = next(v for v in data["shallow_counterexamples"] if v["N"] == 511)
        require(
            row["rows"][2]["dimension"] == row["rows"][3]["dimension"] == 1
            and fmpq(row["rows"][2]["w"]) == fmpq(511, 527)
            and fmpq(row["rows"][3]["w"]) == fmpq(511, 575)
            and fmpq(row["rows"][3]["defect"]) == fmpq(195713, 1212100)
            and fmpq(row["rows"][3]["defect"]) - fmpq(1, 8) == fmpq(88401, 2424200),
            "exact full-pd scale counterexample",
        )
        checker.check(
            "full-pd failures, exact scale profiles, completed all-lag controls", True
        )

        data = records["deep_scale"] = deep_scale.run()
        require(
            len(data) == 13 and sum(v["J"] for v in data) == 103,
            "paid deeper-cutoff coverage",
        )
        checker.check("13 paid budgets and 103 independent Schur block checks", True)

        data = records["persistent_source"] = persistent_source.run()
        require(
            len(data["moments"]) == 9
            and len(data["tails"]) == 33
            and len(data["completed_sources"]) == 9,
            "persistent source coverage",
        )
        checker.check(
            "fixed-phase moments and all endpoint terms of periodic tails", True
        )
    except Exception as exc:
        checker.check("all required obligations complete", False, str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / "checks.json").write_text(json.dumps(records, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
