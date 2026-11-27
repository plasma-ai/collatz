"""Resolve declared public dependencies and disposable evidence output."""

from pathlib import Path
import sys

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
BASE = (
    ROOT
    / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal'
)
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(
    0,
    str(ROOT / 'wiki/theory/g2_divergence/L11333_exact_local_row_census/evidence/util'),
)
from reserve_replay import canonical, lit
import row_census as ca


def output_path(name):
    target = Path(__file__).resolve().parents[1] / 'output' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target
