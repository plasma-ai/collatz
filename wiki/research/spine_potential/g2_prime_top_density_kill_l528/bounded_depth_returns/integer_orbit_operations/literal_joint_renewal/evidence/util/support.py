"""Locate retained exact helpers from this file, independently of the cwd."""

import sys
from pathlib import Path

ROOT = next(
    path
    for path in Path(__file__).resolve().parents
    if (path / 'pyproject.toml').is_file()
)
for claim in ('L11328_literal_joint_potential', 'L11331_coupled_polynomial_consumer'):
    sys.path.insert(
        0, str(ROOT / 'wiki/theory/g2_divergence' / claim / 'evidence/util')
    )
import literal as lit


def output_path(name):
    target = Path(__file__).resolve().parents[1] / 'output' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target
