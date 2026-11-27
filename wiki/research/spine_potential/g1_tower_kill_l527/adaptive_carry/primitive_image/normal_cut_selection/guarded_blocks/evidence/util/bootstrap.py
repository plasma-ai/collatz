"""Portable access to the existing complete coefficient-norm implementation."""

# ruff: noqa: E402
from pathlib import Path
import sys
from tools import Checker

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
BASE = HERE.parents[1]
sys.path.insert(0, str(BASE / "block_exchange" / "evidence" / "util"))
import integral
import exchange as exchange
import norms as norms

cs = integral.cs
CHECKS = Checker(quiet=True)


def _require(condition, detail):
    if not CHECKS.check(str(detail), bool(condition)):
        raise ValueError(detail)
