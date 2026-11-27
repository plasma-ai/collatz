"""Resolve dependencies solely from the checked-out corpus."""

from pathlib import Path
import sys

ROOT = next(
    parent
    for parent in Path(__file__).resolve().parents
    if (parent / "pyproject.toml").is_file()
)
SHARED = (
    ROOT
    / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/util"
)
sys.path.insert(0, str(SHARED))
