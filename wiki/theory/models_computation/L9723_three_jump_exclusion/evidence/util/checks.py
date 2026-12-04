from tools import Checker

CHECK = Checker(quiet=True)


def require(ok, label):
    if not CHECK.check(str(label), bool(ok)):
        raise ValueError(label)
