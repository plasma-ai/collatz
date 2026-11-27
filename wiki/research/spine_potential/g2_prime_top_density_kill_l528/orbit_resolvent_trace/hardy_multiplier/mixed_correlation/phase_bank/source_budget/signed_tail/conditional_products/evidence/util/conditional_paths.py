"""Locate retained dependencies from an ordinary repository checkout."""
from pathlib import Path
import sys
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
BASE = ROOT/'wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier'
sys.path.insert(0, str(BASE/'mixed_correlation/phase_bank/source_budget/signed_tail/evidence/util'))
import tail_paths  # noqa: F401, E402
