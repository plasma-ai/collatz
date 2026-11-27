"""Exact general multiplier and signed toll circuit identities."""
from fractions import Fraction as Q

def check_identity(n, a, c, q):
    v0, x, heads = ((a - 2) * n + c, n, [])
    if not v0 > 0:
        raise RuntimeError('general multiplier/toll identity failed')
    for j in range(3 + q):
        v = (a - 2) * x + c
        d = (v & -v).bit_length() - 1
        if j >= 3:
            if not d == 0:
                raise RuntimeError('general multiplier/toll identity failed')
        heads.append((v, d))
        for _ in range(d):
            if not x % 2:
                raise RuntimeError('general multiplier/toll identity failed')
            x = (a * x + c) // 2
        if not x % 2 == 0:
            raise RuntimeError('general multiplier/toll identity failed')
        x //= 2
    final = (a - 2) * x + c
    r, s, D = (heads[j][1] for j in range(3))
    z = heads[2][0]
    A = Q(a ** (r + s), 2 ** (r + s + 2))
    b = c * Q(a ** s + 2 ** (s + 1), 2 ** (s + 2))
    C = Q(a ** D, 2 ** (D + q + 1))
    e = c * (1 - Q(1, 2 ** (q + 1)))
    k = D + q - r - s - 1
    if not z == A * v0 + b:
        raise RuntimeError('general multiplier/toll identity failed')
    if not final == C * z + e:
        raise RuntimeError('general multiplier/toll identity failed')
    residual = C * (1 - Q(a) ** (q - 1)) * z ** 2 + (e - C * b) * z - e * b
    if not residual == A * (final * v0 - Q(a, 2) ** k * z ** 2):
        raise RuntimeError('general multiplier/toll identity failed')
    if n in (97, 146) and a == 3 and (c == 1):
        if not residual == 0:
            raise RuntimeError('general multiplier/toll identity failed')
    return dict(n=n, a=a, c=c, q=q, r=r, s=s, D=D, residual=str(residual), relation_holds=residual == 0)
