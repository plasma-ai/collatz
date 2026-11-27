"""One explicit, optimization-safe check callback for the selection helpers."""

_CHECK = None

def bind(check):
    global _CHECK
    _CHECK = check

def need(condition, label):
    if _CHECK is None:
        raise RuntimeError("Selection evidence must bind its Checker callback")
    _CHECK(condition, label)
