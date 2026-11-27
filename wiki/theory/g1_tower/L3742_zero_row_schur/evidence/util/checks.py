from tools import Checker

checker = Checker(quiet=True)


def check(name, condition):
    checker.check(name, condition)
    if not condition:
        raise ValueError(name)
