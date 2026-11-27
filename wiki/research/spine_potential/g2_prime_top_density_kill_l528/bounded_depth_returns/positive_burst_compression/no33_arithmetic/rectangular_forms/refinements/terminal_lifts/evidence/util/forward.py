"""Integral causal lift and its terminal residual, in exact coefficients."""

from common import require
from common import word


def lift(n, name, L=None, free_input=None):
    if L is None:
        L = n * n
    M = 18 * n
    eps = word(name, M + 4 * n + 10, 17)
    C = [0]
    for e in eps:
        C.append(C[-1] + e)
    u = {h: h * (h - 1) // 2 + C[M + h] - C[M] for h in range(-2 * n, n + 2)}
    a = -1 if u[-1] == 0 else 0
    b = 1 if u[1] == 0 else 0
    pivots = [j - a for j in range(1, n + 1)]
    free = [k for k in range(1, 2 * n + 1) if k not in pivots]
    R = [[0] * (L + 1) for _ in range(2 * n + 1)]
    if free_input is None:
        R[n + 1 - a][0] = 1
    else:
        require(set(free_input).issubset(free), 'set(free_input).issubset(free)')
        for k, coeff in free_input.items():
            require(len(coeff) <= L + 1, 'len(coeff) <= L + 1')
            R[k][: len(coeff)] = coeff
    H = max([1] + [abs(x) for k in free for x in R[k]])
    for ell in range(L + 1):
        for i, k in enumerate(pivots, 1):
            rhs = -sum(
                (R[kk][ell - u[i - kk]] for kk in free if 0 <= ell - u[i - kk] <= L)
            )
            rhs -= sum(
                (R[kk][ell - u[i - kk]] for kk in pivots if 0 < u[i - kk] <= ell)
            )
            rhs -= sum((R[pivots[j - 1]][ell] for j in range(max(1, i - (b - a)), i)))
            R[k][ell] = rhs
    for k in pivots:
        for ell, x in enumerate(R[k]):
            require(
                abs(x) <= H * 2 ** (4 * ell + n + 6),
                'abs(x) <= H * 2 ** (4 * ell + n + 6)',
            )
    residual = []
    for i in range(1, n + 1):
        out = [0] * (L + max((u[i - k] for k in range(2 * n + 1))) + 1)
        for k, rr in enumerate(R):
            for ell, x in enumerate(rr):
                out[ell + u[i - k]] += x
        require(not any(out[: L + 1]), 'not any(out[:L + 1])')
        residual.append(out)
    tag = sum((R[k][0] for k in range(2 * n + 1) if u[n + 1 - k] == 0))
    return (
        R,
        residual,
        dict(
            n=n,
            name=name,
            L=L,
            a=a,
            b=b,
            tag=tag,
            free=free,
            bits=max((abs(x).bit_length() for rr in R for x in rr)),
            bound_bits=4 * L + n + 6 + H.bit_length(),
            residual_bits=max(
                [0] + [abs(x).bit_length() for rr in residual for x in rr]
            ),
            first_residual=min(
                [len(rr) for rr in residual]
                + [j for rr in residual for j, x in enumerate(rr) if x]
            ),
        ),
    )
