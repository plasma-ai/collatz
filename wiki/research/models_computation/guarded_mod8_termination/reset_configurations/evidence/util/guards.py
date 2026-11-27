"""Optimization-safe invariant guard, reported by the shared Checker entry point."""


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))
