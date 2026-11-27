"""Exact finite evidence for cross-scale integer translation counts.

Run from the repository root:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/main.py

Default coverage: complete CRT sets in bands 3..60; all labelled difference
collisions and factorial moments; six aligned and transported models; six
selected-translation CRT queries; retained affine, epoch, pd, fixed-source,
signed and quinary witnesses. Python integer arithmetic, exact rational
arithmetic, and numpy signed int64 differences (band bound checked). Uses
the adjacent affine_translation_energy/evidence/util/arithmetic.py.
Expected runtime: under one minute; memory below 4 GiB; one numerical thread.
No files are written. This is finite evidence, not an all-scale count or an
independent review. Every obligation remains active under python -O.
"""

import json
from pathlib import Path

from util import alignment, moments, shifted, structures, transport
from util.cylinders import require

from tools import Checker, evidence_parser


def normal(value):
    return json.loads(json.dumps(value))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    fixture = json.loads(
        (Path(__file__).parent / "assets/finite_models.json").read_text()
    )
    checks = Checker()

    def check_moments():
        result = moments.run()
        require(
            normal(result) == fixture["moments"],
            "complete band-3..60 moments and collision witnesses",
        )
        return True

    def check_alignment():
        require(
            normal(alignment.run()) == fixture["alignment"],
            "six aligned binary-prefix models",
        )
        return True

    def check_shifted():
        result = [
            {k: v for k, v in row.items() if k != "cuts"} for row in shifted.run()
        ]
        require(
            normal(result) == fixture["shifted"],
            "six exact selected-translation CRT queries",
        )
        return True

    def check_structures():
        result = structures.run()
        for key in (
            "four_history_fixture",
            "rooted_source_examples",
            "depth_four_positive_completions",
        ):
            require(normal(result[key]) == fixture[key], key)
        require(len(result["ternary_replenishment"]) == 15, "ternary family coverage")
        require(len(result["binary_release"]) == 36, "binary family coverage")
        require(len(result["arbitrary_epoch_cylinders"]) == 4, "epoch pattern coverage")
        require(
            len(result["finite_pd_examples"]) == 11, "finite pd calibration coverage"
        )
        return True

    def check_transport():
        result = transport.run()
        counts = [
            [a["b"], a["retained"], b["retained"]]
            for a, b in zip(result["transport"], result["fifth_transport"])
        ]
        require(
            counts == fixture["transport_counts"],
            "all retained transport multiplicities",
        )
        rows = next(
            row["records"] for row in result["fifth_transport"] if row["b"] == 40
        )
        require(
            fixture["transport_witness"] in rows,
            "nonzero full-window transported witness",
        )
        require(
            normal(result["rooted"]) == fixture["rooted_first_anchors"],
            "four fixed-source first-anchor models",
        )
        for key in ("shallow_pd_strip_counterexample", "native_transport_controls"):
            require(normal(result[key]) == fixture[key], key)
        require(result["rigidity"]["words"] == 510, "fixed-point strip word coverage")
        require(
            result["rigidity"]["literal_same_band_displacement_tests"] == 85,
            "literal displacement coverage",
        )
        require(
            result["zero_control"]["ordered_cross_count"] == 2,
            "selected zero fibre survives",
        )
        return True

    for name, check in (
        ("complete CRT factorial and separated counts", check_moments),
        ("aligned binary-prefix weights", check_alignment),
        ("shifted CRT queries with complete guards", check_shifted),
        ("affine, epoch, pd, and native control witnesses", check_structures),
        (
            "transport, rigidity, fixed-source counts, and pd counterexample",
            check_transport,
        ),
    ):
        try:
            checks.check(name, check())
        except Exception as exc:
            checks.check(name, False, f"{type(exc).__name__}: {exc}")
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
