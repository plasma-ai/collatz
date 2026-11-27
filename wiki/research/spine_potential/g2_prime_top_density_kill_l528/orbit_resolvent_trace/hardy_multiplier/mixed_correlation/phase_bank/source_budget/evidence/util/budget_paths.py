"""Resolve all mathematical dependencies from this checkout."""

from pathlib import Path
import sys

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
BASE = (
    ROOT
    / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier"
)
for relative in [
    "mixed_correlation/evidence/util",
    "mixed_correlation/phase_bank/evidence/util",
]:
    sys.path.insert(0, str(BASE / relative))

from phase_guard import require as require  # noqa: E402
