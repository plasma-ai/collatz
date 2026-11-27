"""Shared author-check harness; no predicates disappear under optimization."""
CHECKER = None

def need(value, message):
    if CHECKER is None:
        raise RuntimeError('Checker not bound')
    if not CHECKER.check(message, bool(value)):
        raise RuntimeError(message)
