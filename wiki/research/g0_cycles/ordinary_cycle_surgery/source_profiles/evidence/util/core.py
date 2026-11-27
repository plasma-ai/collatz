"""Explicit arithmetic obligations, active with optimized Python."""

CHECK_COUNT = 0


def require(condition, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not condition:
        raise RuntimeError(label)
