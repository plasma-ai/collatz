"""Explicit obligations remain active under optimized Python."""

def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))
