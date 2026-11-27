"""Re-derive the L10064 moving-source unit Hankel witnesses and test their quantifiers.

For (p,q,c0) and k, prescribe c_i=c0+1_(i=k-1) for i<2k-1, solve u0 mod q^(2k-1),
take the least positive representative, replay every literal ceiling step, compute
det(c_(i+j)) exactly, and record log_q(u0)/(2k-1). Then, at the largest window L
with 4L<=2k-1, compare the source with the forced-vanishing threshold q^L and run
the exact kernel check of hankel_span.analyse on the realized source.
"""

from .checks import require
import json
import math
from flint import fmpz_mat
from . import hankel_span as h


def witness(p, q, c0, k):
    Lw = 2 * k - 1
    c = [c0 + (1 if i == k - 1 else 0) for i in range(Lw)]
    C = sum((c[i] * p ** (Lw - 1 - i) * q**i for i in range(Lw)))
    mod = q**Lw
    u0 = -C * pow(p**Lw, -1, mod) % mod
    if u0 == 0:
        u0 = mod
    u = [u0]
    for i in range(Lw):
        num = p * u[-1] + c[i]
        require(num % q == 0, 'num % q == 0')
        nxt = num // q
        require(nxt == -(-p * u[-1] // q), 'nxt == -(-p * u[-1] // q)')
        u.append(nxt)
    H = fmpz_mat([[c[i + j] for j in range(k)] for i in range(k)]).det()
    require(
        int(H) == (-1) ** (k * (k - 1) // 2) * (1 + c0 * k),
        'int(H) == (-1) ** (k * (k - 1) // 2) * (1 + c0 * k)',
    )
    return (u, c, int(H))
