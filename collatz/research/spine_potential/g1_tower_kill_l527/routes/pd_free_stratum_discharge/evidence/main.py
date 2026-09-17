#!/usr/bin/env python3
"""Exit-determining runner for the pd-free stratum discharge route.

Runs the two staged exact probes (util/) and re-asserts the decisive
content fields from the parsed payloads so that falsifying the asserted
content flips the exit:

  * probe_score_unbounded: the realizer certificate 2^(v_k+k) <= (M+1)3^k
    holds at every bounded orbit point (zero violations) and the one-bit
    tightening mutation fires on genuine orbits;
  * probe_doubling_ray: every checked position of the doubling rays has a
    later-anchor witness (empty word-level pd set) and the linear-depth
    tightening mutation exhibits a present-dominated initial anchor.

Exit 0 iff every check passes.
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

PROBES = ["probe_score_unbounded.py", "probe_doubling_ray.py"]

failures = []


def check(name: str, ok: bool) -> None:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
    if not ok:
        failures.append(name)


payloads = {}
for script in PROBES:
    proc = subprocess.run(
        [sys.executable, str(HERE / "util" / script)],
        capture_output=True, timeout=300,
    )
    check(f"{script} exits 0", proc.returncode == 0)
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
