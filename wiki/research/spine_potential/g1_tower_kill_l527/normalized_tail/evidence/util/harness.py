"""Optimization-safe named checks shared by all probes."""

from __future__ import annotations

from tools import Checker

CHECKER = Checker(quiet=True)
COUNT = 0


def check(value, label):
    global COUNT
    COUNT += 1
    if not CHECKER.check(f'{label} [{COUNT}]', bool(value)):
        raise ArithmeticError(f'{label} failed at check {COUNT}')
