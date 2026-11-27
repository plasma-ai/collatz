"""Replay closed source clocks, admission failures, and their exact repairs.

Run from the repository root with uv run --no-sync python -O <this path>.
Uses the repository environment and exact integer/Fraction arithmetic. The
full deterministic check takes seconds; no reduced or cached-success mode.
The evidence index states every finite scope and the unproved supplier.
"""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def check_certificate(checker):
    from quotient_recovery import cycle
    from dyadic_clocks import clock_loop
    data = json.loads((HERE / "assets" / "closed_return.json").read_text())
    w = tuple(data["source_word"])
    xs = cycle(w)
    q, p, Q = xs[0].denominator, data["cancelled_prime"], data["native_modulus"]
    checker.check("original reduced conductor", q == p * Q == 2428309)
    ids, cs = data["source_indices"], data["source_coefficients"]
    checker.check("four actual phases, mass one", len(set(ids)) == 4 and all(cs) and sum(cs) == 1)
    seed = sum(c * xs[i] for c, i in zip(cs, ids))
    checker.check("exact four-phase seed", seed == Fraction(data["root"], Q))
    result = clock_loop(w, q, 3, 1, data["root"], max(xs), p=p)
    checker.check("complete retained return exists", result is not None)
    if result is None:
        return
    checker.check("clock and normalized heights", result["normalized_lift"] == data["clock"]
                  and result["height"] == data["height"] and result["normalizing_shift"] == 0)
    checker.check("word, every phase, primitive period", list(result["target_word"]) == data["target_word"]
                  and result["cycle"] == [str(Fraction(n, Q)) for n in data["target_numerators"]]
                  and result["period"] == 15 and len(set(result["cycle"])) == 15)
    checker.check("strict original maximum and residual conductor",
                  Fraction(result["max"]) == Fraction(1853, 13) < max(xs) and result["q"] == 13)
    checker.check("actual-source unit for remaining rows", 4 * xs[13] - 3 * xs[12] == 1)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    output = args.outdir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    modules = ("quotient_recovery", "signed_seeds", "band_seeds", "arithmetic",
               "convex_transport", "convex_targets", "scalar_rounding", "integer_clocks",
               "source_relation", "dyadic_clocks", "band_clocks", "return_branches")
    results = {}
    for name in modules:
        capture = StringIO()
        try:
            with redirect_stdout(capture):
                runpy.run_module(name, run_name="__main__")
            raw = capture.getvalue()
            if name in ("signed_seeds", "band_seeds"):
                result = [json.loads(line) for line in raw.splitlines() if line.strip()]
            else:
                result = json.loads(raw)
            (output / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
            results[name] = result
            checker.check(name + " exact replay", True)
        except Exception as exc:
            checker.check(name + " exact replay", False, str(exc))
    if "quotient_recovery" in results:
        rows = results["quotient_recovery"]["quotient_recovery"]
        failures = {tuple(row["word"]) for row in rows if not row["matches"]}
        expected = {tuple(map(int, w)) for w in ("1111125114", "111121132135", "11112143113122")}
        checker.check("sixteen quotient inputs and exactly three failures", len(rows) == 16 and failures == expected)
    if "signed_seeds" in results:
        rows = {r["name"]: r for r in results["signed_seeds"]}
        checker.check("bounded four-phase retained obstruction", rows["retained"]["coefficient_tuples_tested"] == 152880
                      and rows["retained"]["filtered_seeds"] == 0)
        checker.check("all three quotient failures repaired", [len(rows[n]["accepted"]) for n in
                      ("quotient_fail_269", "quotient_fail_1319", "quotient_fail_1909")] == [15, 47, 66])
    if "arithmetic" in results:
        row = results["arithmetic"]
        checker.check("full finite forcing and arc scopes", row["forcing_word_checks"] == 492 and row["arc_checks"] == 310)
    if "source_relation" in results:
        row = results["source_relation"]
        checker.check("retained source relation", row["indices"] == [7, 11, 13, 14]
                      and row["coefficients"] == [-13561, 100198, -86610, -26])
    check_certificate(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
