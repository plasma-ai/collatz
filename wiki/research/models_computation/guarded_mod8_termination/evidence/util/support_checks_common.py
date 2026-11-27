"""Optimization-safe checks shared by finite support and carry probes."""
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, clause):
    if not CHECKER.check(clause, bool(condition)):
        raise RuntimeError(clause)


def output_file(name):
    output = Path(__file__).resolve().parent.parent / 'output'
    output.mkdir(exist_ok=True)
    return output / name
