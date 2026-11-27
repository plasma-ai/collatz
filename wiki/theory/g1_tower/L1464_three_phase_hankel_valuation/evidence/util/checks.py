"""Named checks remain active under Python optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)
COUNT = 0


def ck(value, name='exact arithmetic'):
    global COUNT
    COUNT += 1
    if not CHECKER.check(f'{name} [{COUNT}]', bool(value)):
        raise ArithmeticError(f'{name} failed at check {COUNT}')
