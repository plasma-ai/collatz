"""Exact evidence for complete evaluated profiles and polynomial section limits.

Full coverage: 22 saturated native point lattices, 210 explicit integral lifts,
18 residual sections, 30 weighted polynomial sections, 12 coefficient-valuation
rows, a prescribed-jet lower bound, the index-one minimum drop, the complete
2048-word order-four endpoint census, native-three/native-five root division,
and the fixed-pin image bound. Reconstructs full lattices and complete original
integers with python-flint and exact integer/rational arithmetic. --quick omits
only the 2048-word census. Run uv run --no-sync python <this path>.
Outputs are disposable and go only to evidence/output/. Expected runtime is
several minutes, one thread, under 4 GiB. These finite checks do not prove the
uniform mathematical arguments, off-pin escape, source acquisition or L528.
All failed obligations fail under python -O as well.
"""

from __future__ import annotations
import contextlib
import io
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from common import ASSETS, OUTPUT, require
import polynomial_sections as poly
import polynomial_witnesses as pw
import residual_sections as rs
import witnesses
import point_geometry as geom
import point_scan
import point_descent
import fixed_pin


def polynomial_constructions():
    poly.jet("expensive", 10, 2)
    poly.shift_drop("tm", 8, 2)
    poly.rank_check("tm", 10, 0)
    _, empty = poly.el.eliminate(10, poly.bits_for_test(10, "expensive"), 0)
    require(not empty, "Irregular order-ten polynomial cutoff zero has no row")
    poly.zero_control(35)
    for path in sorted(ASSETS.glob("weighted_*.json")):
        d = json.loads(path.read_text())
        poly.weighted(d["word"], d["n"], d["t"], d["j"])
        fresh = json.loads((OUTPUT / path.name).read_text())
        require(
            all(fresh[k] == d[k] for k in ("prefix", "level", "dim", "content")),
            "Exact retained weighted character ideal",
        )
    for path in sorted(ASSETS.glob("adic_*.json")):
        d = json.loads(path.read_text())
        r = d["rows"][0]
        poly.adic(r["word"], r["n"], r["t"], [a["offset"] for a in d["rows"]])
        fresh = json.loads((OUTPUT / path.name).read_text())
        require(
            len(fresh["rows"]) == len(d["rows"]), "All valuation levels reconstructed"
        )
        for a, b in zip(fresh["rows"], d["rows"]):
            require(
                all(a[k] == b[k] for k in ("B", "dim", "sublattice_index")),
                "Exact retained congruence sublattice index",
            )
            require(
                bool(a["odd_count"]) == bool(b["odd_count"]),
                "Exact odd-coset existence",
            )


def residual_constructions():
    for path in sorted(ASSETS.glob("residual_sections_*.json")):
        d = json.loads(path.read_text())
        rs.run(d["word"], d["n"], d["t"], d["offset"])
        fresh = json.loads((OUTPUT / path.name).read_text())
        require(
            all(
                fresh[k] == d[k]
                for k in (
                    "prefix",
                    "dim",
                    "free",
                    "weighted_index",
                    "path_factor",
                    "signed_factor",
                    "condition_trace",
                    "effective_factor_sq",
                    "free_positions",
                )
            ),
            "Exact complete residual conditioning chart",
        )


def geometry_checks():
    for path in sorted(ASSETS.glob("geometry_*.json")):
        d = json.loads(path.read_text())
        fresh = geom.geometry(d["name"], d["n"], d["base"])
        require(
            fresh["endpoint_contents"] == d["endpoint_contents"],
            "Exact retained endpoint ideals",
        )
        require(
            fresh["index"] == d["index"] and fresh["sigma"] == d["sigma"],
            "Exact retained volume input",
        )


def descent_checks():
    point_descent.run("edgeR", 4, 3)
    point_descent.run("tm", 6, 5)
    point_descent.zero_control(35)


def main():
    args = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    checks = [
        ("polynomial complete lattices and character ideals", polynomial_constructions),
        ("retained polynomial witnesses and exact lower bounds", pw.main),
        (
            "complete residual congruence lattices and real lift bounds",
            residual_constructions,
        ),
        (
            "retained evaluated lattices, full originals and both native controls",
            witnesses.point_replay,
        ),
        ("retained residual full lifts", witnesses.residual_replay),
        ("quadratic covolume identity and endpoint obstructions", geometry_checks),
        ("profile-preserving common-zero contraction", descent_checks),
        ("fixed-pin image intersection and lower bound", fixed_pin.run),
    ]
    if not args.quick:
        checks.append(
            (
                "complete order-four endpoint and extremum census",
                lambda: point_scan.census(4, 2048),
            )
        )
    for label, check in checks:
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                check()
        except Exception as exc:
            checker.check(label, False)
            print(f"{type(exc).__name__}: {exc}", flush=True)
            print(stream.getvalue()[-4000:], flush=True)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
