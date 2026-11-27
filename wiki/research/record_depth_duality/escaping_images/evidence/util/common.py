"""Exact native arithmetic and optimization-safe certificate checks."""


def require(condition, message="certificate obligation"):
    if not condition:
        raise ValueError(message)


def native(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a*x+c) // 2


def predecessors(v, bound, a=3, c=1):
    result = [2*v] if 2*v < bound else []
    if (2*v-c) % a == 0:
        u = (2*v-c) // a
        if 0 < u < bound:
            require(u % 2 == 1 and native(u, a, c) == v)
            result.append(u)
    return result
