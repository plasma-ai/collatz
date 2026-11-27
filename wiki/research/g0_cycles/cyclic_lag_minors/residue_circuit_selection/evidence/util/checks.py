"""Explicit failures remain active under optimized Python."""
def require(ok, detail):
    if not ok:
        raise AssertionError(detail)
