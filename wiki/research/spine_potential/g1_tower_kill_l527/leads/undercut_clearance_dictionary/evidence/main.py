"""Thin exit-0 driver: the undercut/clearance dictionary's two checks.

Runs the independent dictionary re-derivation (blocks (A)-(D), the wash,
the toll, three mutation controls) and the pd-block chain check (clauses
(i)-(v), the staircase probe, four mutation controls), each in a fresh
interpreter, and exits 0 only if both print their PASS first lines.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

CHECKS = [
    ('independent_converge_check.py', 'INDEPENDENT CONVERGE CHECK PASS'),
    ('pd_block_chain.py', 'PD-BLOCK CHAIN CHECK PASS'),
]


def main() -> int:
    """Run both undercut/clearance dictionary checks and verify their PASS lines."""
    for script, pass_line in CHECKS:
        proc = subprocess.run(  # noqa: S603 -- trusted local check script
            [sys.executable, str(HERE / script)],
            capture_output=True,
            text=True,
            cwd=HERE,
            check=False,
        )
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        if proc.returncode != 0:
            raise AssertionError((script, proc.returncode))
        first = proc.stdout.splitlines()[0] if proc.stdout else ''
        if first != pass_line:
            raise AssertionError((script, first))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
