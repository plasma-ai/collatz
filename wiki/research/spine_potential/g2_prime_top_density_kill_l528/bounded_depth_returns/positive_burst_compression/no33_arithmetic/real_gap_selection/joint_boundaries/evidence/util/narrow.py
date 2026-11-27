"""The d=n+1 rectangle: pair rank two unless its central bits are 10."""

from __future__ import annotations

from core import phi_bits, require
from flint import ctx, nmod_mat

ctx.threads = 1
p = 2**61 - 1
q = 8 * pow(9, -1, p) % p
z = 128 * pow(243, -1, p) % p


def check(n, mask):
    M = 8 * n
    d = n + 1
    bits = [0] * (9 * n + 2)
    bits[M - n : M + n] = [mask >> j & 1 for j in range(2 * n)]
    ph = phi_bits(n, bits)
    T = [[pow(q, ph[i - k], p) for k in range(d + 1)] for i in range(1, n + 1)]
    require(nmod_mat(T, p).rank() == n, 'Exact check: nmod_mat(T, p).rank() == n')
    S = []
    tot = 0
    cs = 0
    for j in range(M + 1):
        tot = (tot + pow(q, j * (j - 1) // 2 + cs, p) * pow(z, j, p)) % p
        S.append(tot)
        cs += bits[j]
    tt = pow(q, M, p) * z % p
    Q = [pow(tt, k, p) for k in range(d + 1)]
    P = [Q[k] * S[M - k] % p for k in range(d + 1)]
    r = nmod_mat(T + [P, Q], p).rank() - n
    central = (bits[M - 1], bits[M])
    if central != (1, 0) or (n + 2) % 3:
        require(r == 2, (n, mask, central, r))
    return (''.join(map(str, central)), r)
