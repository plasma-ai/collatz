"""Obligation checks remain active under Python optimization."""


def need(condition, context):
    if not condition:
        raise AssertionError(context)
