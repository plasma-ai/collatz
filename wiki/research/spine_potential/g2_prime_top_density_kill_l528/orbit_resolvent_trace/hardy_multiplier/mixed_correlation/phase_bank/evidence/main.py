"""Exact finite evidence for retained phase banks and collapsed-filter failures.

Run from the repository root with:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/main.py

All deciding operations are integer or rational, using python-flint and the
shared mixed-correlation helpers in this tree. Floating values only display
exact results. Full pd on the six glides uses an explicit infinite-future
height certificate; completed controls use their actual periodic tails.
The largest formal cycle cut is 2^256, evaluated through closed correlation
formulas without allocating that orbit. Other controls use cuts at most 256;
the explicit matched polynomial check uses at most 8192 states. Quotient
controls use moduli at most 2^20. No stored success or private input is read.
These finite checks supplement the proofs, and do not establish the open
uniform supplier or prove the asymptotic assertions by extrapolation.
Dependencies: repository tools, python-flint, and the shared phase/formal
control helpers. Runtime: about a minute. --quick retains the same coverage.
--outdir optionally writes recomputed certificates to disposable storage.
"""

from pathlib import Path
import json
import os
import sys

for variable in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
    os.environ[variable] = "1"

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
import global_controls
import collision_transport
import grouped_filters
import birth_residual
import cycle_collapse
import retained_bank
import branch_schur
from flint import fmpq
from phase_guard import require


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        data = records["global_controls"] = global_controls.run()
        require(
            [(v["n"], v["G"], v["X"], v["full_shallow_count"]) for v in data["glides"]]
            == [
                (27, 59, 16, 20),
                (703, 81, 0, 25),
                (10087, 105, 0, 33),
                (63728127, 376, 0, 122),
                (12235060455, 547, 0, 145),
                (2081751768559, 606, 0, 172),
            ],
            "six retained full-pd glide witnesses",
        )
        checker.check(
            "full-future glide certificates and finite quotient controls", True
        )
        data = records["collision_transport"] = collision_transport.run()
        require(
            len(data["local_algebra"]) == 3
            and len(data["windows"]) == 36
            and len(data["critical"]) == 24,
            "transport coverage",
        )
        checker.check(
            "three pointwise transport domains, 36 windows, 24 energy tests", True
        )
        data = records["grouped_filters"] = grouped_filters.run()
        require(
            sum(map(len, data["controls"].values())) == 84
            and sum(map(len, data["periodic_certificates"].values())) == 189,
            "grouped filter coverage",
        )
        checker.check(
            "matched-cycle polynomials, 84 grouped tests, 189 periodic certificates",
            True,
        )
        data = records["birth_residual"] = birth_residual.run()
        require(
            len(data["flux"]) == 9 and len(data["windows"]) == 60,
            "birth residual coverage",
        )
        checker.check("nine birth/death controls and 60 paid centered trials", True)
        data = records["cycle_collapse"] = cycle_collapse.run()
        require(len(data) == 21, "long-window cycle coverage")
        checker.check("21 exact long-window cycle tests through cut 2^256", True)
        data = records["retained_bank"] = retained_bank.run()
        rows = [row for block in data.values() for row in block["rows"]]
        require(
            len(rows) == 325 and sum("window" in row for row in rows) == 275,
            "retained bank coverage",
        )
        for key, bound in [
            ("s1", fmpq(5, 2)),
            ("s16", fmpq(16, 5)),
            ("s27", fmpq(16, 3)),
        ]:
            record = next(v for v in data[key]["scale_budgets"] if v["N"] == 256)
            require(
                fmpq(record["rational_mass_upper"]) < bound,
                "stated complete mass bound",
            )
        checker.check(
            "325 retained bank systems, 275 windows, all finite scale tails", True
        )
        data = records["branch_schur"] = branch_schur.run()
        require(len(data) == 27, "branch Schur coverage")
        row = next(
            v
            for v in data
            if v["n"] == 1 and v["A"] == 8 and v["B"] == 16 and v["r"] == 2
        )
        require(
            4 * fmpq(row["gain"]) < 3 * fmpq(row["sum_separate_energies"]),
            "three-quarter separate-energy payment fails",
        )
        require(
            2 * fmpq(row["terms"][0][1]) == -fmpq(329744040, 81814135397),
            "exact negative parity cross term",
        )
        checker.check("27 endpoint-preserving parity cross-block identities", True)
    except Exception as exc:
        checker.check("all required obligations complete", False, str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / "checks.json").write_text(json.dumps(records, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
