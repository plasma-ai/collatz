"""Replay complete residual, checkpoint and source-circuit evidence.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/main.py

Default and --quick run the same checks. Allow two minutes and 4 GiB;
use one numerical thread. Integer/Fraction convolution and elimination
rebuild every finite source witness and every product endpoint. The
physical-scale mass certificate uses the proved analytic strip error,
enclosed root grids, a Taylor logarithm and a stated binary64 error bound.
The formal schedules are diagnostics, never ordinary integer orbits.
No cached output, scratch path or infinite H1 assertion is an input.
"""

import json
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser
from util import circuit_source_test, exact_tests, growing_circuit_test
from util import residual_certificate, residual_circuit, skeleton_tests


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    report = {}
    functions = {
        "finite": exact_tests.main,
        "formal_schedules": skeleton_tests.main,
        "moments": residual_circuit.exact,
        "physical_scale": residual_certificate.run,
        "source_dependence": circuit_source_test.main,
        "growing_circuit": growing_circuit_test.main,
    }
    for name, fn in functions.items():
        try:
            report[name] = fn()
        except Exception as exc:
            check.check(name + " obligations", False, str(exc))
        else:
            check.check(name + " obligations", True)
    if "finite" in report:
        rows = report["finite"]["trials"]
        check.check(
            "complete residual first-direction energies",
            [Q(r["total"]) for r in rows]
            == [
                Q(2178, 269),
                Q(499, 52),
                Q(6563842, 141607),
                Q(8649848, 174775),
                Q(4238074, 78367),
                Q(7, 2),
                Q(39886, 3273),
            ],
        )
        _, _, _, pairs, _ = exact_tests.pd_data(27)
        check.check(
            "present-domination equality is retained",
            any(p["h"] == 14 and p["next"] == 18 and p["eps"] == 0 for p in pairs),
        )
        need = []
        for j in range(34):
            k = 0
            while 3**k < 12 * (j + 1) ** 2 * 2**k:
                k += 1
            need.append(k)
            check.check(
                f"residual tail cutoff at block {j}",
                4 * Q(2, 3) ** k / (k + 1) <= Q(1, 3 * (j + 1) ** 2),
            )
        check.check("complete 34-block safe cutoff", max(need) == 24)
    if "moments" in report:
        r = report["moments"]
        for name, expected in {
            "old": [8, 128, 2816, 74176, 2191358],
            "actual": [10, 202, 5620, 189850, 7305210],
            "independent": [10, 198, 5500, 190534, 7711610],
        }.items():
            check.check(
                name + " complete power moments through ten",
                [row["value"] for row in r[name][:5]] == expected,
            )
        check.check(
            "actual analytic strip coefficients",
            r["strip_coefficients"]["actual"] == [728, 128, 32, 32],
        )
        check.check(
            "independent analytic strip coefficients",
            r["strip_coefficients"]["independent"] == [608, 32, 32, 32, 32],
        )
    if "physical_scale" in report:
        r = report["physical_scale"]
        check.check(
            "physical signed credit with paid remainder",
            r["signed_interval"][1] < -1 / 50,
        )
        check.check(
            "complete return still has positive price",
            r["full_increment_interval"][0] > 7 / 50,
        )
    if "growing_circuit" in report:
        r = report["growing_circuit"]
        check.check(
            "balanced finite search scope and sources",
            r["k_max"] == 128
            and r["positive_roots"] == 13837
            and [v["source"] for v in r["compatible_hits"]] == [1, 97],
        )
        check.check(
            "unbalanced finite search scope and sources",
            r["unbalanced_test"]["k_max"] == 32
            and [v["source"] for v in r["unbalanced_test"]["compatible_hits"]]
            == [1, 97],
        )
    out = Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    (out / "checks.json").write_text(json.dumps(report, indent=2) + "\n")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
