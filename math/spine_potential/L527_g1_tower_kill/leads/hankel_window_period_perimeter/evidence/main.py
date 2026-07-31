#!/usr/bin/env python3
"""Aggregating entry point for the Hankel-window period-perimeter evidence.

Runs the seven drivers beside this file, captures each one's stdout, and
fails unless every process exits 0 AND its printed content carries the
driver's own all-green verdict.  Every gate below is computed from the
captured output — never a hardcoded boolean (the L600UNLOCK
evidence-decoration finding is the named anti-pattern):

  rochev_perimeter.py      -- P1/the successor demand: the exact (m, s)
                              perimeter of Rochev (1.13) over the corridor,
                              with the two exact rational certificates;
                              closing line `PASS rochev_perimeter`;
  general_period_bridge.py -- P2: the period-p bridge (2p points, one
                              modulus) verified against the L601 carry
                              recursion at p = 1..6, five mutation
                              controls, hypothesis (i); 11/11 checks;
  period_graded_reach.py   -- P3: the bridge re-verified (p = 1, 2, two
                              independent summation routes) plus the
                              period-graded reach law B1-B4; 12/12 checks;
  encoding_robustness.py   -- P4: the two encodings (E1 naive, E2 degree)
                              and the encoding-robust perimeter; 5/5
                              checks;
  tape_form_widening.py    -- P5: the DIV*-free frame — off-corridor
                              lambda = 1, the uncovered low band, the
                              named open question; 7/7 checks;
  r1_word_h1_boundary.py   -- P6: the H1 boundary WordH1(v) iff 3c > 2h
                              against the kernel definitions (20418
                              checks, four mutation controls);
  r1a_third_check.py       -- P7's carrier re-checked: a third independent
                              implementation of both sides of R1(a) at
                              fresh points mod 2^300 (4 identity checks,
                              three mutation controls).

Each run's full stdout is written under output/ (along with the JSON
result files the drivers emit, which this entry point relocates there);
the gates assert on the captured text.  Exit 0 = green.  Full run takes a
few minutes (exact-rational tail enclosures dominate).
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

RESULT_RE = re.compile(r"^RESULT: (\d+)/(\d+) checks passed$")
PASS_RE = re.compile(
    r"^RESULT: PASS \((\d+) (?:identity )?checks, 0 failures, "
    r"mutations all fired\)$")


def gate_closing(text: str, closing: str) -> str | None:
    """The driver's last line must be its own all-green closing line."""
    lines = text.rstrip("\n").splitlines()
    if not lines or lines[-1] != closing:
        last = lines[-1] if lines else "<empty>"
        return f"closing line {last!r} != {closing!r}"
    return None


def gate_ratio(text: str, expected_total: int) -> str | None:
    """A `RESULT: X/Y checks passed` line with X == Y == expected_total,
    and no per-check FAIL line anywhere in the output."""
    lines = text.rstrip("\n").splitlines()
    fails = [ln for ln in lines if ln.startswith("FAIL")]
    if fails:
        return f"per-check FAIL lines: {fails[:3]}"
    for ln in lines:
        m = RESULT_RE.match(ln)
        if m:
            passed, total = int(m.group(1)), int(m.group(2))
            if passed != total:
                return f"only {passed}/{total} checks passed"
            if total != expected_total:
                return f"check count {total} != expected {expected_total}"
            return None
    return "no `RESULT: X/Y checks passed` line found"


def gate_pass(text: str, expected_checks: int) -> str | None:
    """A closing `RESULT: PASS (N ... 0 failures, mutations all fired)`
    line with N == expected_checks, and every mutation FIRED."""
    lines = text.rstrip("\n").splitlines()
    if any("DID NOT FIRE" in ln for ln in lines):
        return "a mutation control did not fire"
    if any(ln.strip().startswith("FAIL ") for ln in lines):
        return "per-check FAIL lines present"
    m = PASS_RE.match(lines[-1]) if lines else None
    if not m:
        last = lines[-1] if lines else "<empty>"
        return f"closing line {last!r} is not the PASS line"
    if int(m.group(1)) != expected_checks:
        return f"check count {m.group(1)} != expected {expected_checks}"
    return None


LEGS: list[tuple[str, object]] = [
    ("rochev_perimeter.py",
     lambda t: gate_closing(t, "PASS rochev_perimeter")
     or (None if "max m covering the whole corridor : 2" in t
         else "perimeter summary line missing")),
    ("general_period_bridge.py", lambda t: gate_ratio(t, 11)),
    ("period_graded_reach.py", lambda t: gate_ratio(t, 12)),
    ("encoding_robustness.py", lambda t: gate_ratio(t, 5)),
    ("tape_form_widening.py", lambda t: gate_ratio(t, 7)),
    ("r1_word_h1_boundary.py", lambda t: gate_pass(t, 20418)),
    ("r1a_third_check.py", lambda t: gate_pass(t, 4)),
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for script, gate in LEGS:
        print(f"== {script}", flush=True)
        proc = subprocess.run(
            [sys.executable, str(HERE / script)],
            cwd=out, capture_output=True, text=True)
        (out / (Path(script).stem + ".txt")).write_text(proc.stdout)
        # some drivers write their JSON beside themselves; keep output/ the
        # single home for run products
        stray = HERE / (Path(script).stem + ".json")
        if stray.exists():
            shutil.move(str(stray), out / stray.name)
        if proc.returncode != 0:
            print(f"FAIL: {script} exited {proc.returncode}", file=sys.stderr)
            print(proc.stderr, file=sys.stderr)
            return 1
        reason = gate(proc.stdout)
        if reason is not None:
            print(f"FAIL: {script}: {reason}", file=sys.stderr)
            return 1
        last = proc.stdout.rstrip("\n").splitlines()[-1]
        print(f"ok: {script} ({last})")
    print("all seven drivers green (content-sense gates verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
