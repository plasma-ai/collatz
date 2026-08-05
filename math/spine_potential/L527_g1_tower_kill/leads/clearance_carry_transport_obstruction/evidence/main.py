#!/usr/bin/env python3
"""Aggregating entry point for the compatibility-transport evidence (tier 0).

Runs the two checkers beside this driver and exits 0 only if both exit 0
and each writes a JSON result whose top-level ``status`` field is ``PASS``
(the field is parsed from the result file, never substring-matched from
the log, so a nested decoy ``"status": "PASS"`` cannot mask a top-level
FAIL):

  compatibility_transport_check.py
                        the primary exact checker: the general transport (T)
                        against real and synthetic prefixes, the anchor form
                        (A) with its wrap term, the headroom law (H)/(H*),
                        and the exact constant certificates (3^41 < 2^65,
                        2^79 < 3^50, the 14/41 depth-strip coefficients),
                        each with its dropped-omega_N*2^N and
                        dropped-(2^g-1) mutation controls;
  independent_transport_audit.py
                        a structurally independent, refutation-first audit by
                        direct T iteration (no import of the primary checker;
                        closed-sum carry, not the recurrence), with its own
                        dropped-(2^g-1) control and coefficient certificate.

Each leg pins every displayed result to its exact value and accepts its
output directory as a positional argument, writing its named JSON result
there; this driver runs both into output/ (or the directory given as its own
positional argument) and preserves each leg's stdout as a log. Deterministic,
stdlib only; exact integer/Fraction arithmetic in every decision. Expected
runtime: about a minute (the orbit sweeps dominate).

Usage:  main.py [output_dir]
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = [
    ("compatibility_transport_check.py",
     "compatibility_transport_results.json"),
    ("independent_transport_audit.py",
     "independent_transport_audit.json"),
]


def main() -> int:
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "output"
    out.mkdir(parents=True, exist_ok=True)
    for leg, result_name in LEGS:
        print(f"== {leg}", flush=True)
        proc = subprocess.run(
            [sys.executable, str(HERE / leg), str(out)],
            stdout=subprocess.PIPE,
            text=True,
        )
        (out / f"{leg}.log").write_text(proc.stdout)
        try:
            status = json.loads((out / result_name).read_text()).get("status")
        except (OSError, ValueError):
            status = None
        if proc.returncode != 0 or status != "PASS":
            print(f"FAIL: {leg} exited {proc.returncode} with top-level "
                  f"status {status!r} (need exit 0 and PASS)",
                  file=sys.stderr)
            return 1
        print(f"ok: {leg} wrote top-level status PASS")
    print("RESULT PASS -- both checkers green, both top-level statuses PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
