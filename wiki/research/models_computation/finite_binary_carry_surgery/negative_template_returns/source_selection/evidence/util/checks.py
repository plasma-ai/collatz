"""Shared explicit author checks; failed obligations remain active under -O."""

from pathlib import Path

from tools import Checker

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def save(name, text):
    output = Path(__file__).resolve().parents[1] / "output"
    output.mkdir(exist_ok=True)
    (output / name).write_text(text)
