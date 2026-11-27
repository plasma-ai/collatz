"""Exact forward affine data and optimization-safe obligations."""


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def affine(word):
    J = K = E = 0
    for d in word:
        E = 3**d * E + 2 ** (J + d)
        J += d + 1
        K += d
    return J, K, E


def v2(n):
    return (n & -n).bit_length() - 1
