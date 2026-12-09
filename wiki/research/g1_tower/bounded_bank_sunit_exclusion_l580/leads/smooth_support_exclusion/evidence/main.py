"""Thin exit-0 driver: the smooth-support exclusion lead's four legs.

Runs, in order: the primary battery (smooth_prime_price.py), the staircase
certificate battery (staircase_completion.py), the adversarial audit of both
result files (independent_audit.py — a DEPENDENT leg: it consumes the two
JSONs the first two legs write), and the fully independent re-derivation on
a disjoint battery (independent_check.py). Each leg runs in a fresh
interpreter and must print its RESULT GREEN line and exit 0.

Expected runtime: the first three legs take under a minute together; the
independent re-derivation is the expensive leg (a 713,686-bit even-tail
completion replayed to 1) and dominates. Pass --quick to skip that leg for
a fast smoke run; the default run is the full check.
"""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
UTIL = HERE / 'util'
OUT = HERE / 'output'


def run(script: str, args: list[str]) -> None:
    """Execute one local utility leg and verify its RESULT GREEN line."""
    proc = subprocess.run(  # noqa: S603 -- trusted local evidence script invoked with sys.executable
        [sys.executable, str(UTIL / script), *args],
        capture_output=True,
        text=True,
        cwd=HERE,
    )
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        raise AssertionError((script, proc.returncode))
    if 'RESULT GREEN' not in proc.stdout.splitlines():
        raise AssertionError(script)


def main() -> int:
    """Run the smooth-support exclusion legs and print the overall status."""
    ap = argparse.ArgumentParser()
    ap.add_argument(
        '--quick',
        action='store_true',
        help='skip the expensive independent re-derivation leg',
    )
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)

    smooth = OUT / 'smooth_prime_price_results.json'
    stair = OUT / 'staircase_completion_results.json'
    run('smooth_prime_price.py', ['--output', str(smooth)])
    run('staircase_completion.py', ['--output', str(stair)])
    run(
        'independent_audit.py',
        [
            '--smooth-results',
            str(smooth),
            '--staircase-results',
            str(stair),
            '--output',
            str(OUT / 'independent_audit_results.json'),
        ],
    )
    if not args.quick:
        run(
            'independent_check.py',
            ['--output', str(OUT / 'independent_check_results.json')],
        )
    print(
        'MAIN RESULT GREEN'
        + (' (quick: independent_check.py skipped)' if args.quick else '')
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
