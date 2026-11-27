"""Shared exact arithmetic and optimization-immune evidence obligations."""

from pathlib import Path
import sys

from tools import Checker

# The original source constructor remains in its mathematical owner's tree.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'evidence' / 'util'))
from exact_tools import primitive, rho, source, v2

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def signed_rho(alpha, reversals):
    total = 0
    exponent = 0
    sign = 1
    for i, letter in enumerate(alpha):
        total += sign * 3 ** (len(alpha) - 1 - i) * 2 ** exponent
        exponent += letter
        if i in reversals:
            sign = -sign
    return total
