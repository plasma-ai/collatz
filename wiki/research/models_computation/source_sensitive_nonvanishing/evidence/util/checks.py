"""Shared failure path; obligations remain active under python -O."""
from tools import Checker

CHECKER = Checker(quiet=True)


def require(ok, name, detail=''):
    if not CHECKER.check(name, bool(ok), str(detail) if not ok else ''):
        raise ArithmeticError(f'{name}: {detail}')
