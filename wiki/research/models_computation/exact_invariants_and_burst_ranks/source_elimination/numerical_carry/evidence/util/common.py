"""Shared checks and disposable output, local to this evidence owner."""
from pathlib import Path
import json
from tools import Checker

CHECKER = Checker(quiet=True)
OUT = Path(__file__).resolve().parent.parent / "output"

def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)

def write_result(name, result):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
