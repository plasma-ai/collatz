"""Shared exact arithmetic and complete original-contact dependencies."""
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
PARENT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(PARENT / 'evidence/util'))
import selection as S

H = S.H
A = S.A
S.common.kernel = S.fast_kernel
