"""Shared exact obligations and disposable output paths for the phase probes."""

from pathlib import Path

from tools import Checker
from tools.core.exactlog import log2_enclosure


CHECKER = Checker(quiet=True)
OBLIGATIONS = 0


def need(ok, label):
    """Record each obligation and fail under both ordinary and optimized Python."""
    global OBLIGATIONS
    OBLIGATIONS += 1
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def output_path(source):
    """Keep regenerated transcripts and JSON outside the retained source tree."""
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(parents=True, exist_ok=True)
    return output / (Path(source).stem + '.json')


def surplus_bounds(precision, height):
    """Enclose precision-log2(height) with rational width at most 2^-24."""
    lower, upper = log2_enclosure(height, 24)
    return [str(precision-upper), str(precision-lower)]
