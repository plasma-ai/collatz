"""Optimization-immune mathematical obligations."""
from tools import Checker
CHECKER = Checker(quiet=True)
class EvidenceFailure(Exception):
    """A named mathematical obligation failed."""
def require(value, message):
    if not CHECKER.check(message, bool(value)):
        raise EvidenceFailure(message)
