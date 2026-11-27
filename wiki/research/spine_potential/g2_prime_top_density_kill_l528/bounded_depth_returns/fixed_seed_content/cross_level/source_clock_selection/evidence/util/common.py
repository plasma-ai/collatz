"""Repository-relative paths and checks that remain active under optimization."""
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images'
TMP = Path(__file__).resolve().parents[1] / 'output'
TMP.mkdir(exist_ok=True)
sys.path.insert(0, str(BASE / 'evidence/util'))

def need(condition, label):
    if not condition:
        raise ArithmeticError(label)
