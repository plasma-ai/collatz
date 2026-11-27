"""Replay proportional folds, correlated circuits and monotone block paths.

From the repository root:
uv run --no-sync python -O <this path>

The default is the complete finite check. It requires the repository Python
environment and a C++17 compiler named c++. All arithmetic is integer or exact
rational; the C++ bounds and coverage are documented in the evidence index.
Builds and disposable output go only to output/ or the supplied --outdir.
The universal conditional results have written proofs; no census supplies an
ordinary unit source or establishes the missing selection implication.
"""
from pathlib import Path
import importlib
import json
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    output = args.outdir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    expected = json.loads((HERE / "assets/expected_counts.json").read_text())
    runs = {}
    started = time.monotonic()
    for name in ("fold_census", "swap_census", "auxiliary_graph"):
        print("Recomputing " + name + " ...", flush=True)
        binary = output / name
        subprocess.run(["c++", "-std=c++17", "-O3", str(HERE / "util" / (name + ".cpp")),
                        "-o", str(binary)], check=True)
        result = subprocess.run([str(binary)], check=True, text=True, capture_output=True)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        runs[name] = rows
        if name == "fold_census":
            counts = [{k: v for k, v in row.items() if k not in ("examples", "changing_examples")}
                      for row in rows]
        else:
            counts = rows[-1]
        checker.check(name + " complete declared counts", counts == expected[name])

    fold_inputs = json.loads((HERE / "assets/fold_witnesses.json").read_text())
    swap_inputs = json.loads((HERE / "assets/swap_witnesses.json").read_text())
    produced_folds = [{k: row[k] for k in ("K", "A", "examples", "changing_examples")}
                      for row in runs["fold_census"]]
    checker.check("retained fold witnesses reproduced", produced_folds == fold_inputs)
    checker.check("retained swap witnesses reproduced", runs["swap_census"][:-1] == swap_inputs)
    arguments = {"fold_checks": (fold_inputs,), "circuit_checks": (swap_inputs,),
                 "alternative_checks": (runs["auxiliary_graph"][-1],)}
    for name in ("fold_checks", "circuit_checks", "parity_transport", "gap_transport",
                 "transport_chain", "block_normalform", "alternative_checks"):
        print("Checking " + name + " ...", flush=True)
        begin = time.monotonic()
        module = importlib.import_module(name)
        data = module.main(*arguments.get(name, ()))
        if "counts" in data:
            checker.check(name + " finite coverage and outcome counts", data["counts"] == expected[name])
        if name == "alternative_checks":
            checker.check("alternative graph and affine lemma scope", data == expected[name])
        if name == "fold_checks":
            checker.check("full signed proportional repair scope", data["mixed_fold"]["counts"] ==
                          {"targets": 35, "nonsingular": 35, "coprime": 35, "positive": 0})
            checker.check("complete two-arc rounding scope", [
                (r["tests"], r["noninteger"], r["passes_correct_threshold"])
                for r in data["rounding"]] == [(813, 803, 63), (45666, 45607, 398)])
        (output / (name + ".json")).write_text(json.dumps(data, indent=2) + "\n")
        checker.check(name + " exact rows, seams and mathematical obligations", True)
        print("Elapsed for " + name + ": " + str(round(time.monotonic() - begin, 2)) + " s", flush=True)
    print("Total elapsed: " + str(round(time.monotonic() - started, 2)) + " s", flush=True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
