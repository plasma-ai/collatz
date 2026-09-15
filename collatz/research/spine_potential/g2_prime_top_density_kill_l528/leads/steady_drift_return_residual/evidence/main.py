#!/usr/bin/env python3
"""Green gate for the steady_drift_return_residual lead: runs the fifteen
drivers with pinned arguments and requires each one's printed verdict
line; exit 0 = green.

Every driver writes its JSON report into a fresh temporary directory
outside evidence/ (committed outputs carry zero evidentiary weight, and
nothing may write into evidence/ at run time); the drivers are also run
with that directory as their working directory. nw_zero_run_law.py and
nw_run_calculus.py exit 0 unconditionally, so their verdicts are
content-determined: the wrapper requires their printed zero-mismatch
lines. offset_window.py takes no output argument (it prints only and
writes nothing); every other driver takes its report path on the command
line.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(tempfile.mkdtemp(prefix="steady_drift_return_residual_"))

LEGS = [
    (["p5_steady_drift_return.py", "--max-blocks", "18",
      "--seed-limit", "1048576",
      "--output", str(OUT / "p5_steady_drift_return.json")],
     ["P5 DRIVER PASS"]),
    (["p5_zero_run_counterfamily.py", "--max-r", "64", "--full-r", "6",
      "--output", str(OUT / "p5_zero_run_counterfamily.json")],
     ["P5 ZERO-RUN FAMILY PASS", "mutations detected: 64/64"]),
    (["nw_zero_run_law.py", "--kmax", "18",
      "--output", str(OUT / "nw_zero_run_law.json")],
     ["49999 terminals tested, 0 mismatches",
      "all: True",
      "least J for run r: {1: 3, 2: 31, 3: 255}"]),
    (["nw_run_calculus.py", "--samples", "200000",
      "--output", str(OUT / "nw_run_calculus.json")],
     ["depth-2 49999 z tested, 0 mismatches",
      "depth-3 24999 tested, 0 mismatches",
      "random large 8000 tested, 0 mismatches"]),
    (["nw_switch_renewal.py", str(OUT / "nw_switch_renewal.json")],
     ["checks=198803 failures=0"]),
    (["r10_triadic_memory.py", "--words", "400", "--length", "24",
      "--mmax", "8", "--output", str(OUT / "r10_triadic_memory.json")],
     ["0 mismatches; mutation detected 400/400", "R10 PASS"]),
    (["q1_crt_wall.py", str(OUT / "q1_crt_wall.json")],
     ["PASS q1: 950736 checks, 237236 CRT cells, "
      "mutants 234188/234685 detected"]),
    (["q2_adaptive_dichotomy.py", str(OUT / "q2_adaptive_dichotomy.json")],
     ["PASS q2: 1270066 checks, 422076 decoder cells, "
      "254 compatible transcripts"]),
    (["q3_weld_check.py", str(OUT / "q3_weld_check.json")],
     ["PASS q3: 8190 packets, 3066 E0 factors, 50000 run endpoints"]),
    (["independent_bruteforce.py",
      str(OUT / "independent_bruteforce.json")],
     ["PASS independent brute: 346200 literal seeds, "
      "14940 odd-map points"]),
    (["offset_window.py"],
     ["total failures across all families: 0", "PASS offset_window"]),
    (["resolve_check.py", str(OUT / "resolve_check.json")],
     ["PASS B: theorem W, 6752 checks, W2 failures=0, "
      "W3 endpoint failures=123 (all at Sigma=4, all on all-2 suffixes, "
      "as predicted)",
      "PASS resolve_check"]),
    (["pb4_tschakaloff_verdict.py",
      str(OUT / "pb4_tschakaloff_verdict.json")],
     ["PASS pb4: ledger identity mod 2^3000, Pade degrees 1..24, "
      "60 parameter cells, 24 prefix forms, 40 short-form witnesses, "
      "64 real-place factors, mutations detected 5/5"]),
    (["sum_modulus_selection.py",
      str(OUT / "sum_modulus_selection.json")],
     ["PASS sum_modulus_selection: 1620 congruences, 1620 order checks, "
      "1020 witnesses, 268 jump levels, exhaustive r<=4, "
      "certificates at r=4,8,16,24, skew witnesses 3/3, "
      "interior witnesses 4/4, CM certificates 20/20, SH bounds 3/3, "
      "EF28 1/1, mutations detected 2/2"]),
    (["coprime_sp_separation.py",
      str(OUT / "coprime_sp_separation.json")],
     ["PASS coprime_sp_separation: fixed pair determinant, m=1..9, "
      "exact SP and failed SR2 at m=5..9, coprimality certificates 9/9, "
      "modular gcds 6/6, mutations detected 3/3"]),
]

fails = 0
for cmd, needles in LEGS:
    r = subprocess.run([sys.executable, "-B", str(HERE / cmd[0])] + cmd[1:],
                       cwd=OUT, capture_output=True, text=True)
    text = r.stdout + r.stderr
    missing = [n for n in needles if n not in text]
    if r.returncode != 0 or missing:
        fails += 1
        print(f"FAIL {cmd[0]}: exit {r.returncode}, missing {missing}")
        print(text[-2000:])
    else:
        print(f"ok   {cmd[0]}")

print("EVIDENCE", "PASS" if fails == 0 else f"FAIL ({fails})")
sys.exit(0 if fails == 0 else 1)
