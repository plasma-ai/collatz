"""Explicit checks remain active with python -O."""


def require(ok, message):
    if not ok:
        raise AssertionError(message)
