from tools import Checker
checker=Checker(quiet=True)

def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise RuntimeError(message)
