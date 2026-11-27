from tools import Checker

CHECK = Checker(quiet=True)

def need(ok, label):
    if not CHECK.check(str(label), bool(ok)):
        raise RuntimeError(str(label))
