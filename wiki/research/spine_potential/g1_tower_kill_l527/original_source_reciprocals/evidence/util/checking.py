"""Explicit obligations sharing the entry point's Checker."""

from contextlib import contextmanager

_checker = None
_scope = ""


class ObligationFailure(RuntimeError):
    """A failed obligation already recorded by Checker."""


def bind_checker(checker):
    global _checker
    _checker = checker


@contextmanager
def scope(name):
    global _scope
    previous = _scope
    _scope = name
    try:
        yield
    finally:
        _scope = previous


def require(ok, label, detail=""):
    if _checker is None:
        raise RuntimeError("bind_checker must precede every evidence obligation")
    name = f"{_scope}: {label}" if _scope else label
    if not _checker.check(name, bool(ok), str(detail)):
        raise ObligationFailure(name)
