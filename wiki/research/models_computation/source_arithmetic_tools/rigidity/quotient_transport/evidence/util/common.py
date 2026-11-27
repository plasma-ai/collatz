"""Shared exact checks and ignored outputs for quotient transport evidence."""
from pathlib import Path
from tools import Checker
checks=Checker()
OUT=Path(__file__).resolve().parents[1]/'output'
def check(ok,message):
    checks.check(message,bool(ok))
    if not ok:
        raise ValueError(message)
