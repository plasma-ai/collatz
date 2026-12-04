"""Mathematical checks that remain active under Python -O."""
def require(condition, detail="mathematical check failed"):
    if not condition:
        raise ValueError(detail)
