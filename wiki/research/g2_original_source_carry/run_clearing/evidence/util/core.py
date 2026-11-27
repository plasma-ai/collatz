"""Optimization-immune obligations shared by the retained evidence."""
from pathlib import Path
from tools import Checker
CHECKER=Checker(quiet=True)
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(parents=True,exist_ok=True)
class EvidenceFailure(Exception):
    """An exact retained obligation failed."""
def require(value,message):
    if not CHECKER.check(str(message),bool(value)):
        raise EvidenceFailure(message)
