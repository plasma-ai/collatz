#!/usr/bin/env python3
"""Aggregating entry point for the 2-adic Hankel-window route evidence.

Runs the three drivers beside this file, captures each one's stdout, and
fails unless every process exits 0 AND its printed content carries the
driver's own computed all-green verdict.  Every gate below is computed
from the captured output — never a hardcoded boolean (the L600UNLOCK
evidence-decoration finding is the named anti-pattern):

  window_constant.py         -- rigorous rational enclosures for the
                                m = 2 window: gamma, the lower threshold
                                tau0, the corridor edge, the KRVZ
                                Archimedean control, the naive role-swap
                                control, two mutation controls; the
                                printed JSON payload is the gated content;
  window_falsifier.py        -- the exact day-one sign certificate at
                                (c,h) = (30,1): all-integer certificate
                                chain, decisive exponent >= 17/1080, two
                                mutation controls; gated on its computed
                                `PASS: ...` verdict;
  independent_rochev_audit.py -- the independent audit written from the
                                primary page images: reproduces Rochev's
                                own printed Corollary 1.1 (lambda < 12/5)
                                and Remark 1.2 (lambda < 45/28), derives
                                Gamma from definition (1.7), the integer
                                sweep c <= 120, hypotheses (i)/(ii) for
                                all positive parameters; 28/28 checks.

Each run's full stdout is written under output/ (along with the JSON
result files the drivers emit, which this entry point directs or
relocates there); the gates assert on the captured text.  Exit 0 =
green.  Runtime is a couple of minutes (exact-rational enclosures).
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

RESULT_RE = re.compile(r"^RESULT: (\d+)/(\d+) checks passed$")


def gate_window_constant(text: str) -> str | None:
    """The payload's computed booleans: both mutations fire, the dividend
    strictly widens the window downward, the naive role-swap lands outside
    the corridor, and the effective reach clears 0.780776."""
    payload = json.loads(text)
    muts = payload["mutations"]
    if not all(muts.values()):
        return f"mutation controls did not all fire: {muts}"
    ctl = payload["exact_controls"]
    for key in ("dividend_strictly_widens_downward",
                "naive_role_swap_outside_corridor",
                "effective_upper_reach_ge_0.780776"):
        if ctl.get(key) is not True:
            return f"exact control {key!r} is {ctl.get(key)!r}"
    if "covers the whole corridor" not in payload["verdict"]:
        return f"verdict does not state whole-corridor coverage: {payload['verdict']!r}"
    return None


def gate_window_falsifier(text: str) -> str | None:
    """The computed PASS verdict, both mutations, the integer certificates."""
    payload = json.loads(text)
    if not payload["verdict"].startswith("PASS:"):
        return f"verdict is not PASS: {payload['verdict']!r}"
    muts = payload["mutations"]
    if not all(muts.values()):
        return f"mutation controls did not all fire: {muts}"
    certs = payload["certificates"]
    for key in ("3^5_lt_2^8", "3^2_gt_2^3", "2^21_lt_3^16"):
        if certs.get(key) is not True:
            return f"certificate {key!r} is {certs.get(key)!r}"
    if payload["exact_constants"]["decisive_exponent_strict_lower"] != "17/1080":
        return ("decisive exponent lower bound is not 17/1080: "
                f"{payload['exact_constants']['decisive_exponent_strict_lower']!r}")
    return None


def gate_rochev_audit(text: str) -> str | None:
    """A `RESULT: X/Y checks passed` line with X == Y == 28 and no
    per-check FAIL line anywhere in the output."""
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
            if total != 28:
                return f"check count {total} != expected 28"
            return None
    return "no `RESULT: X/Y checks passed` line found"


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    legs = [
        ("window_constant.py",
         ["--output", str(out / "window_constant_results.json")],
         gate_window_constant),
        ("window_falsifier.py",
         ["--output", str(out / "window_falsifier_results.json")],
         gate_window_falsifier),
        ("independent_rochev_audit.py", [], gate_rochev_audit),
    ]
    for script, extra, gate in legs:
        print(f"== {script}", flush=True)
        proc = subprocess.run(
            [sys.executable, str(HERE / script), *extra],
            cwd=out, capture_output=True, text=True)
        (out / (Path(script).stem + ".txt")).write_text(proc.stdout)
        # independent_rochev_audit.py writes its JSON beside itself; keep
        # output/ the single home for run products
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
        print(f"ok: {script} (gate satisfied)")
    print("all three drivers green (content-sense gates verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
