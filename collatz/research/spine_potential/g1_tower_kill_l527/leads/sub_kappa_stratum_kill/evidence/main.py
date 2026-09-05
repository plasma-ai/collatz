#!/usr/bin/env python3
"""Evidence driver for sub_kappa_stratum_kill.

Runs util/join_probe.py fresh at the reference bounds (exact integer
arithmetic: the word/residue bijection through length 15, escape
cutoffs and collision-free factor censuses over seeds 1..4096, the
universal growth inequality, and the sharp cutoff witness), compares
the payload JSON-equal (modulo elapsed time) against the staged
reference, then runs both content mutations (carry exponent, cutoff
widening through tau), each required to exit nonzero. Exits 0 = green.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'

BOUNDS = ['--max-seed', '4096', '--max-word-length', '15', '--max-N', '12',
          '--max-steps', '5000', '--max-seconds', '120']


def run_probe(output: Path, mutation: str) -> int:
    proc = subprocess.run(
        [sys.executable, str(UTIL / 'join_probe.py'), *BOUNDS,
         '--mutation', mutation, '--output', str(output)],
        capture_output=True, text=True)
    return proc.returncode


def main() -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as scratch:
        fresh = Path(scratch) / 'result_fresh.json'
        rc = run_probe(fresh, 'none')
        if rc != 0:
            print(f'FAIL clean run: exit {rc}')
            failures += 1
        else:
            got = json.loads(fresh.read_text())
            want = json.loads((UTIL / 'result_reference.json').read_text())
            got.pop('elapsed_seconds', None)
            want.pop('elapsed_seconds', None)
            if got != want:
                print('FAIL reproduction: payload differs from reference')
                failures += 1
            else:
                print('ok clean run reproduces reference payload')
        for mutation in ('carry', 'cutoff'):
            rc = run_probe(Path(scratch) / f'result_{mutation}.json', mutation)
            if rc == 0:
                print(f'FAIL mutation escaped: {mutation}')
                failures += 1
            else:
                print(f'ok mutation fired: {mutation} (exit {rc})')
    if failures:
        print(f'{failures} failure(s)')
        return 1
    print('all green')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
