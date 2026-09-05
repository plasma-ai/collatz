#!/usr/bin/env python3
"""CONVERGE 121.2 N5: what the mass floor 2*Phi prices the corner window at.

Inputs read from the tracked corpus (cited, never re-proved):
  * L619 corner window (t0, X*]  -- the row in collatz/lemmas.md;
  * rung 8's sandwich  2x(1-nu) < M <= 4x(1-nu)/nu * 2^(1/K), 1-nu = 1/T;
  * this seat's N2:  every admissible corner vector has M >= 2*Phi.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

T0 = 11235001691093021257301          # L619 certified corner floor  t0 = floor(T)
XSTAR = 17233559145553948757361       # L619/L230 closing price      X*
HI = F(767, 125)                      # rung 8's corridor ceiling today
PHI = F(19727038767508649726905141139924242956456383344918215731665986251058651,
        13803492693581127574869511724554050904902217944340773110325048447598592)

checks, failures = [], 0
def check(name, cond, detail=""):
    global failures
    ok = bool(cond); failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))

ratio = F(XSTAR, T0)
today = HI
perfect = 2 * ratio                    # 2 X* (1-nu) with 1-nu ~ 1/T ~ 1/t0
empty = 2 * PHI

print(f"window ratio X*/t0            = {float(ratio):.9f}")
print(f"rung-8 ceiling today          = {float(today):.9f}")
print(f"ceiling of a PERFECT sandwich = 2 X*/t0 = {float(perfect):.9f}")
print(f"emptiness threshold  2*Phi    = {float(empty):.9f}")
check("today's ceiling reproduces 4 X*/t0 to better than 0.1 percent "
      "(so the slack really is the ladder spread times the window width)",
      abs(4 * ratio - today) / today < F(1, 1000),
      f"4 X*/t0 = {float(4*ratio):.6f} vs 767/125 = {float(today):.6f}")
check("a perfect sandwich alone does NOT empty the window",
      perfect > empty,
      f"{float(perfect):.6f} > {float(empty):.6f}, short by a factor "
      f"{float(perfect/empty):.6f}")
need_xstar = PHI * T0
check("emptiness needs X* below Phi*t0 once the sandwich is exact",
      need_xstar < XSTAR,
      f"X* would have to fall from {XSTAR} to {int(need_xstar)} "
      f"(-{float(1 - need_xstar/XSTAR)*100:.3f} percent)")
check("with today's sandwich the mass floor gives no new lower bound on x",
      empty * T0 / 4 < T0,
      f"x >= 2Phi t0/4 = {float(empty/4):.6f} t0 < t0")
check("with an exact sandwich the mass floor would cut the window by "
      "more than three quarters",
      PHI * T0 > T0 and (XSTAR - PHI * T0) / (XSTAR - T0) < F(1, 4),
      f"surviving window fraction = "
      f"{float((XSTAR - PHI*T0)/(XSTAR - T0)):.6f}")

report = {"stamp": "121.2", "seat": "CONVERGE N5 re-pricing",
          "t0": T0, "Xstar": XSTAR, "ratio": float(ratio),
          "ceiling_today": float(today), "ceiling_perfect_sandwich": float(perfect),
          "emptiness_threshold": float(empty),
          "factor_needed_today": float(today / empty),
          "factor_needed_after_exact_sandwich": float(perfect / empty),
          "Xstar_needed": int(PHI * T0),
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "reprice-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'reprice-report.json'}\nfailures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
