"""Exact coupled inverse via signed negacyclic blocks and four-mode border.

No whole-orbit assertion. All modular divisions have explicit precision loss.
"""
from checks import require
from pathlib import Path
import sys, json, time, math
from flint import fmpz, fmpz_mat, fmpq_mat
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/util'))
from inverse_modular import smith_values, run as original_run

def negacyclic(B):
    t = lambda i: 1 - 2 * (i.bit_count() % 2)
    return fmpz_mat([[t((i + j) % B) * (-1 if i + j >= B else 1) for j in range(B)] for i in range(B)])

def matrix_mod(a, q):
    return fmpz_mat(a.nrows(), a.ncols(), [a[i, j] % q for i in range(a.nrows()) for j in range(a.ncols())])

def minval(a, cap):
    g = fmpz(3) ** cap
    for row in a.tolist():
        for x in row:
            g = g.gcd(x)
    return vp(g)

def vp(x):
    if not x:
        return math.inf
    x = abs(fmpz(x))
    lo, hi = (0, 1)
    while x % fmpz(3) ** hi == 0:
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if x % fmpz(3) ** mid:
            hi = mid
        else:
            lo = mid
    return lo

def inv_scaled(a, p):
    """Return 3^k a^-1 modulo 3^(p-k), k=largest Smith valuation.

    Inverse perturbation loses twice k, and the scaling returns k of it.
    The whole determinant valuation need not fit below p.
    """
    piv, ok = smith_values(a.tolist(), p)
    require(ok, 'ok')
    k = piv[-1]
    delta = sum(piv)
    ai = fmpq_mat(a).inv()
    q = fmpz(3) ** (p - k)
    out = []
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            f = ai[i, j] * fmpz(3) ** k
            require(f.q % 3, 'f.q % 3')
            out.append(f.p * pow(f.q, -1, q) % q)
    return (fmpz_mat(a.nrows(), a.ncols(), out), k, p - k, piv)

def inv_scaled_modular(matrix, p):
    """Integral pivot operations, retaining the exact scaled inverse."""
    q = fmpz(3) ** p
    n = matrix.nrows()
    a = [[fmpz(x) % q for x in row] for row in matrix.tolist()]
    E = [[fmpz(int(i == j)) for j in range(n)] for i in range(n)]
    perm = list(range(n))
    piv = []
    for k in range(n):
        best = p
        pi = pj = k
        floor = piv[-1] if piv else 0
        for i in range(k, n):
            for j in range(k, n):
                v = vp(a[i][j])
                if v < best:
                    best, pi, pj = (v, i, j)
                if best == floor:
                    break
            if best == floor:
                break
        require(best < p, '(n, p, k, piv)')
        a[k], a[pi] = (a[pi], a[k])
        E[k], E[pi] = (E[pi], E[k])
        if pj != k:
            for row in a:
                row[k], row[pj] = (row[pj], row[k])
            perm[k], perm[pj] = (perm[pj], perm[k])
        z = fmpz(3) ** best
        iv = pow(a[k][k] // z, -1, q)
        for i in range(k + 1, n):
            c = a[i][k] // z * iv % q
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] - c * a[k][j]) % q
            a[i][k] = 0
            for j in range(n):
                E[i][j] = (E[i][j] - c * E[k][j]) % q
        piv.append(best)
    kappa = max(piv)
    prec = p - kappa
    Q = fmpz(3) ** prec
    Y = [[fmpz(0) for _ in range(n)] for _ in range(n)]
    for i in range(n - 1, -1, -1):
        z = fmpz(3) ** piv[i]
        row = [x // z % Q for x in a[i]]
        rhs = [fmpz(3) ** (kappa - piv[i]) * x % Q for x in E[i]]
        iv = pow(row[i], -1, Q)
        for j in range(n):
            Y[i][j] = (rhs[j] - sum((row[l] * Y[l][j] for l in range(i + 1, n)), fmpz(0))) * iv % Q
    out = [[fmpz(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        out[perm[i]] = Y[i]
    return (fmpz_mat(out), kappa, prec, piv)

def aligned(B, precision=None, full=False):
    require(B > 0 and B & B - 1 == 0, 'B > 0 and B & B - 1 == 0')
    start = time.monotonic()
    d = 2 * B
    b = 2 * B + 1
    p = precision or 180 * B + 256
    q = fmpz(3) ** p

    def frac(a, c):
        return fmpz(a) * pow(fmpz(c), -1, q) % q
    F = negacyclic(B)
    det = F.det()
    require(abs(det) == fmpz(2) ** (B - 1), 'abs(det) == fmpz(2) ** (B - 1)')
    Fi = fmpq_mat(F).inv()
    FI = fmpz_mat(B, B, [frac(Fi[i, j].p, Fi[i, j].q) for i in range(B) for j in range(B)])
    u = frac(3 ** 6, 2 ** 10)
    tau = pow(u, B, q)
    up = [pow(u, i, q) for i in range(B)]
    ju = [pow(fmpz(2), 30 * i, q) for i in range(d)]
    ca = -pow(fmpz(2), 25 + 20 * b, q) * pow(fmpz(3), 10 + 6 * b, q) % q
    cv = frac(7 * 2 ** (43 + 30 * b), 17)
    a0 = ca * tau * tau * pow((1 - tau) % q, -2, q) % q
    b0 = cv * pow((1 - tau) % q, -2, q) % q
    ni = []
    for i in range(d):
        ai, ii = divmod(i, B)
        for j in range(d):
            aj, jj = divmod(j, B)
            x = (a0 * up[ii] * up[jj] + b0 * pow(tau, ai + aj, q)) * FI[ii, jj]
            ni.append(x * ju[i] * ju[j] % q)
    NI = fmpz_mat(d, d, ni)
    require(minval(NI, p) >= 0, 'minval(NI, p) >= 0')
    specs = [(0, 0), (6, 10), (16, 20), (22, 30)]
    U = fmpz_mat(d, 4, [pow(fmpz(3), (22 - e) * (d - 1 - i), q) * pow(fmpz(2), -den * i, q) % q for i in range(d) for e, den in specs])
    Cinv = [pow(fmpz(3), 22 * b + 24 + 44 * (d - 1), q), -frac(7 * 2 ** (23 + 10 * b), 17) * pow(fmpz(3), 16 * b + 11 + 32 * (d - 1), q) % q, frac(2 ** (25 + 20 * b), 5) * pow(fmpz(3), 6 * b + 10 + 12 * (d - 1), q) % q, -frac(7 * 2 ** (43 + 30 * b), 85) % q]
    V = matrix_mod(NI * U, q)
    K = matrix_mod(U.transpose() * V, q)
    for i in range(4):
        K[i, i] = (K[i, i] + Cinv[i]) % q
    KI, k, remaining, piv = inv_scaled(K, p)
    qq = fmpz(3) ** remaining
    XI = matrix_mod(fmpz(3) ** k * NI - V * KI * V.transpose(), qq)
    low = minval(XI, remaining)
    require(low < remaining, 'low < remaining')
    mu = k - low
    out = dict(B=B, d=d, b=b, precision=p, F_determinant=str(det), F_inverse_height=max((int(abs(Fi[i, j].p)) for i in range(B) for j in range(B))), border_smith=piv, border_bound=k, mu=mu, sufficient=mu < 10 * b - 3, border_sufficient=k < 10 * b - 3, seconds=round(time.monotonic() - start, 3))
    if B <= 8:
        orig = original_run(d, b, extra=32)
        require(orig['complete'] and orig['defect'] == mu, "orig['complete'] and orig['defect'] == mu")
        out['original_smith_crosscheck'] = True
    if full:
        return (out, XI, k, remaining)
    return out
if __name__ == '__main__':
    cases = [int(x) for x in sys.argv[1:]] or [1, 2, 4, 8, 16, 32, 64]
    out = []
    for B in cases:
        row = aligned(B)
        out.append(row)
        print(row, flush=True)
        (OUTPUT / 'negacyclic_inverse.json').write_text(json.dumps(out, indent=2))
