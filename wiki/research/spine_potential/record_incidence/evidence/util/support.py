"""Explicit checks survive Python optimization."""

def require(ok, detail="failed mathematical obligation"):
    if not ok:
        raise ValueError(detail)
