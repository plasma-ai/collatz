"""Evidence driver for transfer_reach_fence.

Re-runs the reach-profile and prefix-exclusion probes and checks the
decisive markers (the 291-bit reach ceiling with collapse, and the L567
depth-equality refinement with zero violations).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(script: str) -> str:
    """Run one local evidence utility script and return its stdout."""
    proc = subprocess.run(  # noqa: S603 -- trusted local evidence utility
        [sys.executable, str(HERE / 'util' / script)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise AssertionError(f'{script} exited {proc.returncode}')
    return proc.stdout


def main() -> int:
    """Run both utility probes and verify all decisive markers."""
    reach = run('reach_profile.py')
    if 'best reach over probed K (bits of seed): 291' not in reach:
        raise AssertionError('reach ceiling marker missing')
    last_rows = [ln for ln in reach.splitlines() if ln.startswith('500 ')]
    if not (last_rows and int(last_rows[0].split()[-1]) < 0):
        raise AssertionError('reach collapse at K=500 not negative')
    prefix = run('prefix_exclusion.py')
    if 'pairs checked: 408 violations: 0' not in prefix:
        raise AssertionError('L567 refinement marker missing')
    print('transfer_reach_fence evidence: all decisive markers present')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
