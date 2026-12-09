"""Thin exit-0 driver: the anchor-chain drop-forcing lead's three checks.

Runs the anchor-chain non-dropping run bound check (per-step laws A-D, the
geometric display, mutation controls with honest accounting), the N5 drop
demand check, and the detailed witness audit for the disproof of "every
undercut drops", each in a fresh interpreter, and exits 0 only if every
script prints its PASS line.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

CHECKS = [
    ('anchor_chain_drop.py', 'ANCHOR-CHAIN DROP CHECK PASS'),
    ('n5_drop_demand.py', 'N5 DROP-DEMAND CHECK PASS'),
    (
        'n2_refuted_verify.py',
        'N1 step law holds on every strictly-deeper witness.',
    ),
]


def main() -> int:
    """Run the three anchor-chain drop-forcing checks and verify PASS lines."""
    for script, pass_line in CHECKS:
        proc = subprocess.run(  # noqa: S603 -- trusted local evidence script invoked with sys.executable
            [sys.executable, str(HERE / script)],
            capture_output=True,
            text=True,
            cwd=HERE,
        )
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        if proc.returncode != 0:
            raise AssertionError((script, proc.returncode))
        lines = proc.stdout.splitlines()
        if pass_line not in lines:
            raise AssertionError((script, lines[:1]))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
