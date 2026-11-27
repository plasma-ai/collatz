"""Shared exact failure guard and script-relative corpus inputs."""
import sys
from pathlib import Path
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
PREFIX = ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms"
sys.path.insert(0, str(PREFIX / "evidence/util"))
sys.path.insert(0, str(ROOT / "wiki/theory/g1_tower/L3864_arithmetic_depth_ramps/evidence/util"))
import pade_checks as pc


def require(condition, detail="exact arithmetic obligation"):
    """The entry point records exceptions as Checker failures, also under -O."""
    if not condition:
        raise ArithmeticError(detail)
