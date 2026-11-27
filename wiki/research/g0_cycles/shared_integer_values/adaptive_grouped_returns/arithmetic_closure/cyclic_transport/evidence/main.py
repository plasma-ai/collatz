"""Replay cyclic shared-value transport and its exact limits.

From the repository root run:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/evidence/main.py

Default: all finite classifications, count allocations, retained source
calibrations and native controls. Exact integer/rational arithmetic; Python,
sympy, gmpy2 and tools from the project environment. Allow fifteen minutes
and two GiB. No independent review, infinite supplier or proof of L526.
Outputs are regenerated in ignored output/ and are never evidence inputs
from an earlier run. Exceptions and failed obligations exit nonzero with -O.
"""

import json
from pathlib import Path
import subprocess
import sys
import time

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def run(name, *args, result=None):
    started = time.monotonic()
    target = OUT / (result or (name + ".json"))
    if target.exists():
        target.unlink()
    command = [sys.executable, *(["-O"] if sys.flags.optimize else []),
               str(BASE / "util" / (name + ".py")), *args]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    (OUT / (name + ("_" + "_".join(args) if args else "") + ".log")).write_text(
        completed.stdout + completed.stderr)
    if completed.returncode:
        print(completed.stdout[-3000:] + completed.stderr, file=sys.stderr)
    need(completed.returncode == 0, name + ": exact replay")
    need(target.is_file(), name + ": fresh generated report")
    print(f"{name}: passed ({time.monotonic() - started:.1f}s)", flush=True)
    return json.loads(target.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    core = run("core_tests")
    need(core["mixing_regression"]["correct"] == ["27/64", "125/192"]
         and core["mixing_regression"]["wrong_residual"] == "1/12",
         "transported weights are required at the final mixing step")
    zeros = core["joint_zeros"]
    need(zeros["run_zeros_39"]["zero_joint"] == "1771"
         and zeros["run_zero_813"]["zero_joint"] == "1771"
         and zeros["square_free_179"]["zero_lengths"] == [],
         "joint run zeros have the stated exact finite scope")
    need(core["prime_audit"]["second"]["q_primes"] == [],
         "compressed second source refutes universal short-prefix q-detection")
    run("lemma_checks")
    pairs = run("coupled_exact")
    names = ("run_zeros_39", "coprime_contents_61", "square_free_179")
    for name, total, literal in zip(names, (1312032, 8358444, 3476272), (20, 0, 1)):
        row = pairs[name]["counts"]
        need(row["count_allocations"] == total
             and row.get("literal_Q", 0) == literal
             and row.get("literal_target", 0) == 0,
             name + ": all stated odd-cut count allocations")
    triples = run("three_signed")
    for name, total in zip(names, (168318, 345906, 1016028)):
        row = triples[name]["counts"]
        need(row["slope_pairs"] == total and row.get("literal_targets", 0) == 0,
             name + ": specified signed three-path scope")
    even = run("run_repairs", "even", result="even_phase_repair.json")
    for name, total in zip(names, (1342480, 8476560, 3493306)):
        row = even[name]["counts"]
        need(row["count_allocations"] == total and row.get("literal_target", 0) == 0,
             name + ": complete even-cut count scope")
    folds = json.loads((OUT / "stationary_even_repair.json").read_text())
    need([row["counts"]["tested"] for row in folds] == [33153, 2829056, 748476]
         and [row["counts"].get("literal_target", 0) for row in folds] == [127, 0, 0],
         "complete stationary pair and triple scopes")
    need(json.loads((OUT / "three_even_repair.json").read_text())["binary_decoding_checks"] == 8190,
         "every binary word of lengths one through twelve decodes")
    run("run_repairs", "signed-large", result="signed_large_fast.json")
    classification = run("borrowed_cuts")
    counts = classification["counts"]
    need([counts[k] for k in ("first_binary_words", "localized_charts", "loop_03", "loop_13", "loop_43")]
         == [330, 1557296, 1396, 154, 9]
         and classification["solutions"] == 0,
         "complete nonconstant previous-label class is empty")
    partial = run("partial_segment")
    need(len(partial) == 4 and all(r["lift_respects_source_U"] for r in partial),
         "four fractional mixed means admit ordinary source path lifts")
    transport = run("adaptive_transport")
    need(sum(len(s["records"]) for s in transport["sources"]) == 56,
         "exact adaptive chart and phase grid")
    heights = run("height_certificate")
    need(sum(r["outcome"] == "subunit" for s in heights["sources"] for r in s["results"]) == 32,
         "exact thirty-two absorbed height witnesses")
    limits = run("certificate_limits")
    need(len(limits["cylinder_dominance"]) == 32
         and [r["initial_integer"] for r in limits["integral_prefix_controls"]]
         == [1219997, 813331, 2186921423],
         "ordinary cylinder domination and three literal transient controls")
    defect = run("defect_reset")
    need([r["word"] for r in defect["repairs"]]
         == [[2, 2, 3, 1, 4, 1], [1, 3, 3, 1, 4, 1]],
         "two exact literal defect identities")
    need(not defect["short_resets"]
         and all(r["reset"] is None for r in defect["actual_prefix_resets"]),
         "explicit finite reset scopes have no return")
    late = defect["late_defect"]
    need((late["k"], late["E"], late["physical_min_floor"]) == (417, 661, 232)
         and late["one_circuit"]["outcome"] == "undecided_at_bound"
         and late["two_circuits"]["shortcut_steps"] == 685
         and late["two_circuits"]["odd_steps"] == 426
         and late["unpaid_fixed_point_floor"] == 3,
         "complete late-defect rational counterexample and unpaid fixed point")
    run("extra_checks")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
