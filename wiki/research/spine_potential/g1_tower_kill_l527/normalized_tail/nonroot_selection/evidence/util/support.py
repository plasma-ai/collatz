"""Shared explicit-check harness and file-relative repository location."""

from pathlib import Path
from tools import Checker

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir()
)
CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)
