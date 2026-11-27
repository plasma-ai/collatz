"""Reprice formal truncations with exact supported denominators and error."""

from common import *
from lattices import WORDS
from boundary import vp


def sections(n, bits, L):
    ph = phi_bits(n, bits)
    c = bits[8 * n - 1]
    J = list(range(1 + c, n + 2 + c))
    m = n + 1
    ex = [[ph[i - k] for k in J] for i in range(1, n + 2)]
    inv = fmpq_mat([[int(e == 0) for e in row] for row in ex]).inv()
    require(
        all((x.q == 1 for x in inv.entries())), 'all((x.q == 1 for x in inv.entries()))'
    )
    ans = []
    for typ in (0, 1):
        u = [[0] * m for _ in range(L + 1)]
        for a in range(L + 1):
            rhs = [
                -int(a == ph[i]) if typ == 0 else int(i == n + 1 and a == 0)
                for i in range(1, n + 2)
            ]
            for i in range(m):
                for j in range(m):
                    e = ex[i][j]
                    if 0 < e <= a:
                        rhs[i] -= u[a - e][j]
            u[a] = [sum((int(inv[i, j]) * rhs[j] for j in range(m))) for i in range(m)]
        row = [ZERO] * (2 * n + 1)
        row[0] = ONE if typ == 0 else ZERO
        for j, k in enumerate(J):
            row[k] = P([u[a][j] for a in range(L + 1)])
        ans.append(row)
    return ans


def price(n, bits, row):
    q = F(8, 9)
    z = F(128, 243)
    M = 8 * n
    N = 9 * n
    t = q**M * z
    r = evaluate(row)
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    S = []
    val = F(0)
    for j in range(N + 1):
        val += q ** (j * (j - 1) // 2 + C[j]) * z**j
        S.append(val)
    A = sum((r[k] * t**k * S[M - k] for k in range(2 * n + 1)), F(0))
    B = sum((r[k] * t**k for k in range(2 * n + 1)), F(0))
    clear = math.lcm(A.denominator, B.denominator)
    ex = vp(clear, 3)
    require(clear == 3**ex, 'clear == 3 ** ex')
    AA, BB = (int(clear * A), int(clear * B))
    error = (B * S[-1] - A) * clear
    err_order = vp(error.numerator)
    omitted = 3 * (N * (N + 1) // 2 + C[N + 1]) + 7 * (N + 1)
    guaranteed = omitted if err_order is None else min(omitted, err_order)
    exact = err_order is not None and err_order < omitted
    E, V = E_V(n)
    return dict(
        pair_height_exceeds_precision=max(abs(AA), abs(BB)) > 2**guaranteed,
        pair_height_below_precision=max(abs(AA), abs(BB)) < 2**guaranteed,
        degree=degree(row),
        denominator_exponent=ex,
        exact_error=exact,
        error_order=guaranteed,
        omitted_bound=omitted,
        original_E=E,
        original_V=V,
        complete_price_surplus=guaranteed
        - (math.log2(5) + math.log2(max((abs(x) for x in r))) + E * math.log2(3)),
        exact_pair_surplus=guaranteed - math.log2(max(abs(AA), abs(BB))),
    )
