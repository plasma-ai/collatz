#!/usr/bin/env python3
"""Exit-determining runner for the pd-free stratum discharge route.

Runs the two staged exact probes (util/), pins each payload byte-for-byte
by SHA-256, and re-asserts the decisive content fields from the parsed
payloads so that falsifying the asserted content flips the exit:

  * probe_score_unbounded: the realizer certificate 2^(v_k+k) <= (M+1)3^k
    holds at every bounded orbit point (zero violations) and the one-bit
    tightening mutation fires on genuine orbits;
  * probe_doubling_ray: every checked position of the doubling rays has a
    later-anchor witness (empty word-level pd set) and the linear-depth
    tightening mutation exhibits a present-dominated initial anchor.

Exit 0 iff every check passes.
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Pinned payload digests: byte-identity with the recorded deterministic runs.
PINS = {
    "probe_score_unbounded.py": "e4a5446b9c74dc25d3fafe12c4bfc48fdcfcf72deb22a8c990a2291453ffa327",
    "probe_doubling_ray.py": "ff6d80e1cf4a27a04916d3c1e7e4b9265347cdeaf2cf490a0ea2c1c28823de9f",
}

failures = []


def check(name: str, ok: bool) -> None:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
    if not ok:
        failures.append(name)


payloads = {}
for script, pin in PINS.items():
    proc = subprocess.run(
        [sys.executable, str(HERE / "util" / script)],
        capture_output=True, timeout=300,
    )
    check(f"{script} exits 0", proc.returncode == 0)
    digest = hashlib.sha256(proc.stdout).hexdigest()
    check(f"{script} payload sha256 == {pin[:12]}...", digest == pin)
    payloads[script] = json.loads(proc.stdout)

# Content assertions (falsifying the asserted content must flip the exit).
score = payloads["probe_score_unbounded.py"]
check("score: 164,864 certificate points, zero violations",
      score["certificate_points"] == 164864
      and score["certificate_violations"] == 0)
check("score: tightening mutation fires on genuine orbits",
      score["tightening_mutation"]["violations"] > 0)
check("score: realizer floors reach thousands of bits at every d",
      all(f["last_realizer_floor_bits"] > 1000
          for f in score["doubling_families"].values()))

ray = payloads["probe_doubling_ray.py"]
check("ray: no position lacks a later-dominance witness (every d)",
      all(f["missing_later_dominance_witnesses"] == 0
          for f in ray["doubling_ray"].values()))
check("ray: kernel-reading pd set empty",
      ray["kernel_reading"]["pd_set"].startswith("empty"))
check("ray: linear-depth mutation has a pd initial anchor",
      ray["tightening_mutation"]["pd_at_zero"] is True)

print(f"{'ALL CHECKS PASSED' if not failures else 'FAILURES: ' + str(failures)}")
sys.exit(0 if not failures else 1)
