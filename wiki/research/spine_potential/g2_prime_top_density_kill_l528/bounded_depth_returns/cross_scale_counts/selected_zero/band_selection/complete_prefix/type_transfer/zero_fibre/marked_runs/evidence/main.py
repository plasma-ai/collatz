"""Finite evidence for marked runs, mixed fibres and rooted pd controls.

Check exact rounded branches, 510 periods repeated 1..32 at two precisions
and two height choices, the active rooted core and two-place countermodel,
1022 joint cylinders with three real lifts each, selected-phase correction,
and the six globally pd CRT family members r=1,2,3,8,21,55.
All certifying arithmetic uses integers or Fraction; displayed log ratios
are descriptive. No uniform count or infinite positive orbit is certified.
Dependencies: Python standard library and repository tools.Checker.
Run from the repository root: uv run --no-sync python <this directory>/main.py
Expected runtime: under two minutes. Quick mode retains full finite coverage.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print("Full finite coverage retained.")
    here = Path(__file__).resolve().parent
    output = here / "output"
    output.mkdir(exist_ok=True)
    fresh = Path(tempfile.mkdtemp(prefix="marked_", dir=output))
    env = dict(os.environ, P5_MARKED_RUN_OUTPUT=str(fresh))
    checker = Checker()
    for name in ("guarded_runs", "periodic_unpadded", "root_and_series", "joint_fibres"):
        log = fresh / (name + ".log")
        print("Checking " + name, flush=True)
        with log.open("w") as stream:
            result = subprocess.run(
                [sys.executable, "-O", str(here / "util" / (name + ".py"))],
                env=env,
                stdout=stream,
                stderr=subprocess.STDOUT,
                check=False,
            )
        checker.check(name, result.returncode == 0, f"Exit {result.returncode}; {log}")
        if result.returncode:
            print(log.read_text())
            return checker.finish()
    guarded = json.loads((fresh / "guarded_runs.json").read_text())
    unpadded = json.loads((fresh / "periodic_unpadded.json").read_text())
    joint = json.loads((fresh / "joint_fibres.json").read_text())
    checker.check(
        "declared period grid",
        guarded["periodic"]["tests"] == 16320 and unpadded["candidate_tests"] == 32640,
    )
    checker.check("distinct terminal-guard coverage", unpadded["endpoint_failures"] == 26746)
    checker.check(
        "complete short-word grid",
        joint["mixed"]["checked_words"] == 1022 and joint["mixed"]["checked_real_lifts"] == 3066,
    )
    checker.check(
        "rooted family range",
        [row["blocks"] for row in joint["rooted"]["family"]] == [1, 2, 3, 8, 21, 55],
    )
    print("Disposable output:", fresh)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
