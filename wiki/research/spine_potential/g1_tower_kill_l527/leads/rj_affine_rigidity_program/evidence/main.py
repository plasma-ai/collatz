#!/usr/bin/env python3
"""Aggregate the three exact probes for rj_affine_rigidity_program.

Usage: python3 evidence/main.py [OUTPUT_DIR]
Default output is evidence/output.  Runtime is about ten seconds.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> str:
    """Run a local utility probe and return its stdout, exiting on nonzero return."""
    p = subprocess.run(  # noqa: S603 -- trusted local utility probe
        cmd,
        text=True,
        capture_output=True,
        check=False,
    )
    if p.returncode:
        print(p.stdout, end='')
        print(p.stderr, end='', file=sys.stderr)
        raise SystemExit(p.returncode)
    return p.stdout


def main() -> None:
    """Run all three probes, check summary markers, and write aggregate output."""
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument('output_dir', nargs='?', type=Path, default=here / 'output')
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    a = run(
        [
            sys.executable,
            str(here / 'util' / 'haar_proxy_probe.py'),
            str(args.output_dir / 'haar'),
        ]
    )
    b = run(
        [
            sys.executable,
            str(here / 'util' / 'affine_balance_probe.py'),
            str(args.output_dir / 'balance'),
        ]
    )
    c = run(
        [
            sys.executable,
            str(here / 'util' / 'guarded_corridor_check.py'),
            str(args.output_dir / 'guarded'),
            '6',
        ]
    )
    if 'FAILURES=0' not in a or 'mutation_control_changed=408/408' not in a:
        raise AssertionError('haar_proxy_probe output missing expected PASS markers')
    if 'FAILURES=0' not in b or 'NON_HAAR=PASS' not in b:
        raise AssertionError(
            'affine_balance_probe output missing expected PASS markers'
        )
    if 'FAILURES=0' not in c or 'FIRES (H1 destroyed)' not in c:
        raise AssertionError(
            'guarded_corridor_check output missing expected PASS markers'
        )
    (args.output_dir / 'aggregate.txt').write_text(a + b + c)
    print(a, end='')
    print(b, end='')
    print(c, end='')
    print('RJ_AFFINE_ALL_EVIDENCE_LEGS_PASSED')


if __name__ == '__main__':
    main()
