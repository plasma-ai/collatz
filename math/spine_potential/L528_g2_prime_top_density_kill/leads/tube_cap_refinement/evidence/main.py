#!/usr/bin/env python3
"""Evidence driver for tube_cap_refinement: certificate read-back.

Runs the two exact read-back verifiers on the staged certificate
outputs (util/result_155.json, util/result_300.json): every load-bearing
comparison is an exact integer power comparison. Then runs one content
mutation per certificate on a scratch copy (the legal-word count
perturbed by +2), each required to fail. Exits 0 = green.

The deep generator util/tube_certificate.py reproduces both counts from
scratch (recorded runtimes: 22.3 s at L=155, 159.5 s at L=300, with a
byte-identical second run at L=300); it is the reproduction path, not
part of this driver's bounded run.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'

LEGS = [
    ('verify_certificate.py', 'result_155.json', 155),
    ('verify_deep_certificate.py', 'result_300.json', 300),
]


def run_verifier(script: Path, payload: Path, max_length: int) -> int:
    proc = subprocess.run(
        [sys.executable, str(script), '--input', str(payload),
         '--max-length', str(max_length), '--max-seconds', '120'],
        capture_output=True, text=True)
    return proc.returncode


def main() -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as scratch:
        for script_name, payload_name, max_length in LEGS:
            script = UTIL / script_name
            payload = UTIL / payload_name
            # True data must verify.
            rc = run_verifier(script, payload, max_length)
            if rc != 0:
                print(f'FAIL true-data leg {script_name}: exit {rc}')
                failures += 1
            else:
                print(f'ok true-data leg {script_name}')
            # Content mutation on a scratch copy must fail.
            data = json.loads(payload.read_text())
            data['certificate']['legal_words'] += 2
            mutated = Path(scratch) / f'mutated_{payload_name}'
            mutated.write_text(json.dumps(data))
            rc = run_verifier(script, mutated, max_length)
            if rc == 0:
                print(f'FAIL mutation escaped {script_name}')
                failures += 1
            else:
                print(f'ok mutation fired {script_name}: exit {rc}')
    if failures:
        print(f'{failures} failure(s)')
        return 1
    print('all green')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
