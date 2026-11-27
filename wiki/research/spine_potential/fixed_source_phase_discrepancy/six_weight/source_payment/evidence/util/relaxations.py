"""Exact failure tests for two specified relaxations, not Collatz counterexamples."""

from fractions import Fraction as F

from .model import window, actual_cost




def scalar_coprime_atom():
    n, o, y = 20, 17, 439
    parent = []
    for h in range(n + 1):
        w = window(n, h)
        if w is None:
            continue
        j, A, D = w
        v = F(actual_cost(y, o, A, D), A * 6**h)
        if v >= F(1, 2):
            raise AssertionError("parent fails")
        parent.append(dict(h=h, j=j, ratio=str(v)))
    x1 = (3 * y + 1) // 2
    x2 = (3 * x1 + 1) // 2
    if y % 3 == 0 or y % 2 != 1 or x1 % 2 != 1:
        raise AssertionError("coprimality or genuine subsequent odd steps")
    j, A, D = window(22, 19)
    child = F(actual_cost(x2, 19, A, D), A * 6**19)
    if child <= F(1, 2):
        raise AssertionError("coprime scalar atom no longer defeats child")
    return dict(n=n, o=o, y=y, theta=str(F((1 << n) * y, 3**o)),
                parent=parent, child=[22, 19, j, x2, str(child)],
                actual_source_prefix=False)


def frozen_head_countermodel(M, k):
    # One source outside the frozen head, held fixed as k varies.
    m = M + 1
    j = 2 * m * 3**k
    h = 2 * (j + k + 1)
    q = 3**h
    n = q.bit_length() - j
    o = h + k
    D = 1 << n
    if not (0 <= h <= o <= n):
        raise AssertionError("window or height domain")
    if not (D << (j - 1) < q <= D << j):
        raise AssertionError("scale is not j")
    numerator = 3**k * q * m
    x = (numerator + D - 1) // D
    if x % 3 == 0:
        x += 1
    b = D * x - 3**o * m
    if not (x > 0 and x % 3 and 0 <= b < 2 * D):
        raise AssertionError("integer endpoint and positive affine carry")
    if not (2 * D * x >= j * q and 3 * D * x < 2 * j * q):
        raise AssertionError("endpoint is between one half and two thirds of R")
    # Its own normalized benefit exceeds 6**k/3.  This also obeys the
    # ordinary one-source realizer envelope, since theta >= m.
    benefit_num = 6**k * (j * q - D * x)
    if 3 * benefit_num <= 6**k * j * q:
        raise AssertionError("formal lower profile")
    return dict(M=M, fixed_source=m, k=k, n=n, h=h, o=o, j=j,
                benefit_lower=str(F(6**k, 3)), endpoint_bits=x.bit_length(),
                affine_carry_nonnegative=True, endpoint_coprime_to_three=True,
                preserved_actual_history=False)


def run():
    result = dict(coprime_scalar_atom=scalar_coprime_atom(),
                  frozen_head_countermodels=[frozen_head_countermodel(M, k)
                                            for M, ks in ((32, range(4)), (32768, (1,)))
                                            for k in ks])
    return result
