"""Replay the finite checks for the frozen 2026-10-27 L2320 examination.

From the repository root: uv run --no-sync python -O
wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/ps_barrier_verification/evidence/main.py

Default coverage: the frozen author's reduced replay, its full 24000-form
wide sample and 1000-draw narrow sample, and the independent exact legs.
The independent legs use rational logarithm enclosures, inverse affine cycle
construction, explicit block elimination, and coefficient-kernel enumeration.
Requires installed tools.Checker, tools.evidence_parser and gmpy2. No network,
Lean, or source checkout is used. Expect a few minutes, below 2 GiB resident.
These finite checks do not establish an asymptotic cutoff or avoidance theorem.
Use --work-dir to place all reconstructed runtime files in explicit scratch.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
AUTHOR = Path(
    'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/'
    'block_completion/parity_sources/evidence'
)


def main() -> int:
    """Reconstruct the frozen inputs and execute every declared review leg."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--work-dir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    args.work_dir.mkdir(parents=True, exist_ok=True)
    frozen = HERE / 'assets/frozen'
    manifest = json.loads((frozen / 'MANIFEST.json').read_text())
    with tempfile.TemporaryDirectory(prefix='replay_', dir=args.work_dir) as temp:
        stage = Path(temp)
        for row in manifest['files']:
            relative = Path(row['path'])
            kept = (
                Path(str(relative) + '.txt')
                if relative.suffix in {'.md', '.py'}
                else relative
            )
            destination = stage / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(frozen / kept, destination)
        for argv in (
            [stage / AUTHOR / 'main.py', '--quick'],
            [HERE / 'util/author_structural.py', stage / AUTHOR],
            [HERE / 'util/independent.py', stage / AUTHOR / 'assets'],
        ):
            # Every executable comes from this record's fixed retained paths.
            subprocess.run([sys.executable, '-O', *map(str, argv)], check=True)  # noqa: S603
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
