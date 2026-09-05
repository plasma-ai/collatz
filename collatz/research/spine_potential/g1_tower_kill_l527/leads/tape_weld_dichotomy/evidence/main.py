#!/usr/bin/env python3
"""Evidence leg for the tape_weld_dichotomy lead (tier 0).

Runs the five independent checkers beside this driver (`weld_dichotomy.py`,
`band_run_route.py`, `lane_closure.py`, `repair_checks.py`,
`lift_freedom_and_band_sign.py`) and requires every one of them to exit 0
with `RESULT PASS`, zero failures, the recorded check-count floors, and every
required named check present.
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
    "weld_dichotomy.py": (
        8,
        (
            "(d) seed-1 prefix: Xhat = D, gcd = D > 1, at all eight rungs",
            "(a)+(b) a UNIT lift into a prescribed class exists",
            "(c) exact prefix count landing in L568's family at rung (19,12)",
            "(c) EXHAUSTIVE at rung j=3",
        ),
    ),
    "band_run_route.py": (
        6,
        (
            "N3(i) the principal-orbit run bound (governing the minus-sheet "
            "words) EXCEEDS every ladder band length",
            "N3(iii) rung j=3: prefixes landing in the coset",
            "N3(v) VERDICT",
        ),
    ),
    "lane_closure.py": (
        4,
        (
            "N4(i) the convergent conductor signs alternate along the ladder",
            "N4(ii) coherence: X_j === -3^{K_j-K_{j+1}} X_{j+1}",
            "N4(iii) unwinding the twist returns exactly prefix compatibility",
            "N4(iv) exhaustive at A=19",
        ),
    ),
    "repair_checks.py": (
        5,
        (
            "R1 omitted rule: all 256 outputs are valid lifts",
            "R2 omitted rule: membership in {1} is exactly",
            "R4 finite-prefix identity",
            "R5 old sequence dichotomy fails",
        ),
    ),
    "lift_freedom_and_band_sign.py": (
        18,
        (
            "F2 for every prefix set S and nonempty proper F, some rule "
            "detects exactly S",
            "S3 NO prefix with Xhat in the principal coset <2> has an "
            "all-zero band",
            "S5 the -1-in-<2> rung table",
            "V1 the all-zero-band prefixes are exactly the words with "
            "nu < 2^{A_prev}",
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
