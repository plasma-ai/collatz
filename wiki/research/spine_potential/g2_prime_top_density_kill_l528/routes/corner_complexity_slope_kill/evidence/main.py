"""Evidence driver for corner_complexity_slope_kill.

Re-runs the exact verification suite and checks the decisive markers
(identity checks all PASS, the effective exclusion-index table, and the
periodic sign-contradiction).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MARKERS = [
    'ALL CHECKS COMPLETE',
    'seed budget 2^64: certified exclusion index K = 74',
    'seed budget 2^128: certified exclusion index K = 145',
    'in-block peak <= (9 X_k + 5)/4 on all blocks: PASS',
    'envelope x_n+1 <= (3/2) z_0 2^(Delta_max+E) + 4 along the chain: PASS',
    '2-adic partial sums converge to -z* (= the would-be seed, negative rational): PASS',
]


def main() -> int:
    """Run the verification suite and check all decisive markers."""
    proc = subprocess.run(  # noqa: S603 -- trusted local evidence utility
        [sys.executable, str(HERE / 'util' / 'verify.py')],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise AssertionError(f'verify.py exited {proc.returncode}')
    out = proc.stdout
    for marker in MARKERS:
        if marker not in out:
            raise AssertionError(f'missing marker: {marker!r}')
    if 'FAIL' in out:
        raise AssertionError('verification suite reported a FAIL line')
    print('corner_complexity_slope_kill evidence: all decisive markers present')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
