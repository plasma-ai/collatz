#!/usr/bin/env python3
"""Evidence leg for the eventually_periodic_tif lead (tier 0).

Runs the independent checkers `periodic_tif.py` and `consequence_check.py`
beside this driver and requires each to exit 0 with `RESULT PASS`, zero failures, at least the recorded
number of named checks, and every required named check present.
Exit-determining: any missing PASS, any FAIL line, any nonzero child exit, or
a check count below the recorded floor makes this driver exit nonzero.

Deterministic, stdlib only; full run is the default (about one minute).

Usage:  main.py [output_dir]
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent

# module -> (minimum number of named checks, substrings that MUST appear)
MODULES: dict[str, tuple[int, tuple[str, ...]]] = {
    "periodic_tif.py": (
        5,
        (
            "N1(i) purely periodic: nu(w) = -C_p/D exactly",
            "N1(ii) DIV* holds iff 3^k > 2^p on purely periodic words",
            "N1(iii) divergent-regime periodic words have nu < 0",
            "N1(iv) eventually periodic",
            "N1(v) the gcd-23 witness word fails DIV*",
        ),
    ),
    "consequence_check.py": (
        3,
        (
            "B1 the proved implication E=>R does not supply",
            "B2 pure period 1110 has the exact rational tape",
            "B3 the exact-rational 1110 tape also satisfies",
        ),
    ),
}

COUNT_RE = re.compile(r"^CHECKS=(\d+) FAILURES=(\d+)$", re.M)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output"
    out.mkdir(parents=True, exist_ok=True)

    legs: dict[str, dict[str, object]] = {}
    ok_all = True
    for name, (min_checks, required) in MODULES.items():
        script = HERE / name
        done = subprocess.run([sys.executable, str(script)], text=True,
                              capture_output=True, check=False)
        text = done.stdout + done.stderr
        (out / f"{name}.log").write_text(text)
        m = COUNT_RE.search(text)
        checks = int(m.group(1)) if m else -1
        failures = int(m.group(2)) if m else -1
        missing = [s for s in required if f"PASS {s}" not in text
                   and not any(line.startswith("PASS ") and s in line
                               for line in text.splitlines())]
        ok = (done.returncode == 0
              and "RESULT PASS" in text
              and "FAIL " not in text
              and failures == 0
              and checks >= min_checks
              and not missing)
        legs[name] = {"sha256": sha256(script), "returncode": done.returncode,
                      "checks": checks, "failures": failures,
                      "missing_required": missing, "ok": ok}
        ok_all &= ok
        print(f"{'PASS' if ok else 'FAIL'} {name} :: checks={checks} "
              f"failures={failures}"
              + (f" missing={missing}" if missing else ""))

    result = {"legs": legs, "result": "PASS" if ok_all else "FAIL"}
    target = out / "results.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != json.loads(json.dumps(result)):
        print("FAIL output read-back")
        return 1
    print(result["result"])
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
