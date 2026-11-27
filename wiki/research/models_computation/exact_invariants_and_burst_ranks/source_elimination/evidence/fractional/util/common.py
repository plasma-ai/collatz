"""Shared exact-predicate harness and ignored output home."""
from pathlib import Path
from tools import Checker

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(parents=True,exist_ok=True)
checker=Checker(quiet=True)

def record_check(ok, reason):
    name=reason if isinstance(reason,str) else (reason[0] if isinstance(reason,tuple) and reason and isinstance(reason[0],str) else 'exact predicate')
    if not checker.check(name,bool(ok)):
        raise AssertionError(name)
