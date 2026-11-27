"""Checks remain active under optimized Python; output is disposable."""
from tools import Checker

checker = Checker(quiet=True)
records = []

def need(ok, name):
    if not checker.check(name, bool(ok)):
        raise ValueError(name)

def emit(**row):
    records.append(row)
