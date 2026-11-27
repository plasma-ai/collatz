"""Runtime checks that remain active under Python optimization."""
def need(condition, message):
    if not condition:
        raise ValueError(message)


def exact_part(value):
    if isinstance(value, dict):
        return {k: exact_part(v) for k, v in value.items()
                if not k.startswith("log2") and not isinstance(v, float)}
    if isinstance(value, (list, tuple)):
        return [exact_part(v) for v in value]
    return value
