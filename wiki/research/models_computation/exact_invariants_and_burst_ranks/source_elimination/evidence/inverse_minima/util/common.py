"""Active author checks; failed obligations raise under normal and optimized Python."""
from pathlib import Path
from tools import Checker

checker = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parent.parent / 'output'


def require(condition, message='exact obligation'):
    if not checker.check(str(message), bool(condition)):
        raise AssertionError(message)


def output_folder(name):
    path = OUTPUT / name
    path.mkdir(parents=True, exist_ok=True)
    return path
