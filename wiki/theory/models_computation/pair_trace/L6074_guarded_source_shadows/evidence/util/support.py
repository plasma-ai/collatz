"""Explicit, optimization-immune mathematical guards shared by this packet."""
from tools import Checker
checks = Checker(quiet=True)

def require(name, ok, detail=""):
    if not checks.check(name, bool(ok), str(detail)):
        raise ArithmeticError(f"{name}: {detail}")
