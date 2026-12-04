"""Evidence assertions that stay active with Python optimization enabled."""
def require(condition, message='evidence check failed'):
    if not condition:
        raise AssertionError(message)
