"""Shared checked exact linear algebra; no private inputs."""

from pathlib import Path
import sys

COMMON = (
    Path(__file__).resolve().parents[3]
    / 'L3717_ordered_character_corrections/evidence/util'
)
sys.path.insert(0, str(COMMON))
from polynomials import checker, require, solve_bareiss

solve = solve_bareiss
