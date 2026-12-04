"""Shared exact constants and checks that remain active under optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)
CNUM = 17 * 2**30 - 5 * 3**23
D = 3**23
SIGMA = {-5: 1, -7: 2, -10: 3}


def need(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)


def Rmod(j, precision):
    need("ordinary parameter and positive precision", j >= 0 and precision >= 1)
    N = 181549864782 + 188286357654 * j
    numerator = pow(2, N + 36, 3 ** (23 + precision)) + 17 * 2**30
    need("source family integrality", numerator % D == 0)
    return (numerator // D - 4) % 3**precision
