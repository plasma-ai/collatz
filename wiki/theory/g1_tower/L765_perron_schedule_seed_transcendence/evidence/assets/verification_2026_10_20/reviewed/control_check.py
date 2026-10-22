"""Run the keeper's deliberate failures, with optimization enabled.

Each control must reach its named mathematical obligation and exit 1. An
unrelated crash or a successful run is not an accepted negative control.
The final positive quick run must exit 0. Standard library only, no writes.
"""

import sys
from pathlib import Path

_cwd = Path.cwd().resolve()
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != _cwd]

import json
import subprocess


EXPECTED = {
    "determinant": "matrix determinant by fraction-free elimination",
    "polynomial": "degree-five irreducibility by Frobenius gcd",
    "primitive": "length-17 paths connect every pair",
    "matrix": "witness: matrix orientation versus polynomial evaluation",
    "rows": "witness: displayed finite certificate",
    "cone": "witness: six strictly positive initial rows",
    "sign": "witness: backward seed realizes literal word",
    "normalization": "witness: backward seed equals normalized carrier",
    "carrier_shift": "witness: backward seed equals normalized carrier",
    "tail": "every omitted carrier term in the finite window has zero residue",
    "clearance": "finite pd-depth mismatch at block=0, time=2",
}


def main():
    keeper = Path(__file__).parent / "independent_check.py"
    command = [sys.executable, "-I", "-B", "-O", str(keeper), "--quick"]
    for fault, obligation in EXPECTED.items():
        result = subprocess.run(
            [*command, "--fault", fault], capture_output=True, text=True, timeout=60
        )
        expected_error = f"FAIL: {obligation}\n"
        if result.returncode != 1 or result.stderr != expected_error:
            print(json.dumps({
                "control": fault, "exit": result.returncode,
                "stdout": result.stdout, "stderr": result.stderr,
                "result": "UNEXPECTED CONTROL RESULT",
            }), file=sys.stderr)
            return 1
        print(json.dumps({
            "control": fault, "exit": result.returncode,
            "rejected_by": obligation,
        }, sort_keys=True))
    positive = subprocess.run(command, capture_output=True, text=True, timeout=60)
    if positive.returncode != 0 or '"result": "PASS"' not in positive.stdout:
        print(positive.stdout, end="")
        print(positive.stderr, end="", file=sys.stderr)
        return 1
    print(json.dumps({
        "controls": len(EXPECTED), "optimization": True,
        "positive_quick_exit": positive.returncode, "result": "PASS",
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
