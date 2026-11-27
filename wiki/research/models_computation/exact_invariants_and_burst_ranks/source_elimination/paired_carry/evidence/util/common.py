"""Shared fail-closed checks and clone-relative asset resolution."""
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def corpus_root():
    for directory in Path(__file__).resolve().parents:
        if (directory / "pyproject.toml").is_file() and (directory / "wiki").is_dir():
            return directory
    raise RuntimeError("Cannot find corpus root containing pyproject.toml and wiki")


def center_asset():
    relative = Path("wiki/research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/evidence/assets/center_witnesses.json")
    path = corpus_root() / relative
    need(path.is_file(), "retained center witnesses exist in corpus")
    return path
