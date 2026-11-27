"""Exact rational moments and full integer saturation on specified supports."""

from fractions import Fraction as F
from functools import lru_cache
import math
import random
import flint

flint.ctx.threads = 1


def require(condition, message):
    if not condition:
        raise ValueError(message)


def word(name, length, seed=17):
    if name == 'zero':
        return [0] * length
    if name == 'one':
        return [1] * length
    if name == 'tm':
        return [j.bit_count() % 2 for j in range(length)]
    if name == 'p10':
        period = [1, 0, 1, 0, 0, 1, 0, 1, 0, 0]
        return [period[j % 10] for j in range(length)]
    if name == 'rand':
        rng = random.Random(seed)
        return [rng.randrange(2) for _ in range(length)]
    raise ValueError(name)


def exponents(n, eps):
    M = 18 * n
    C = [0]
    for e in eps:
        require(e in (0, 1), 'Binary input')
        C.append(C[-1] + e)
    require(len(eps) >= M + 2 * n + 2, 'Complete finite exponent domain')
    u = {h: h * (h - 1) // 2 + C[M + h] - C[M] for h in range(-2 * n, 2 * n + 2)}
    require(min(u.values()) >= 0, 'Nonnegative integer exponents')
    return C, u


def local_word(n, bits):
    M = 18 * n
    require(len(bits) == 3 * n, 'Declared local word length')
    eps = [0] * (20 * n + 4)
    eps[M - 2 * n + 1 : M + n + 1] = list(map(int, bits))
    return eps


def int_rows(u, rows, cols):
    out = []
    for i in rows:
        es = [u[i - k] for k in cols]
        lo, hi = min(es), max(es)
        out.append([8 ** (e - lo) * 9 ** (hi - e) for e in es])
    return out


def inflate(v, cols, n):
    r = [0] * (2 * n + 1)
    for k, x in zip(cols, v):
        r[k] = int(x)
    return r


def budget(n):
    return 9 ** (n * n + 1) * 2 ** (16 * n * n)


def norm(v):
    return max(map(abs, v))


def primitive(v):
    den = math.lcm(*(x.denominator for x in v))
    out = [int(x * den) for x in v]
    g = math.gcd(*out)
    require(g > 0, 'Nonzero rational vector')
    return [x // g for x in out]


def int_val(a, p):
    a = abs(int(a))
    if not a:
        return None
    if p == 2:
        return (a & -a).bit_length() - 1
    lo, hi = (0, a.bit_length() + 1)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if a % p**mid == 0:
            lo = mid
        else:
            hi = mid
    return lo


def val(x, p):
    x = F(x)
    return None if not x else int_val(x.numerator, p) - int_val(x.denominator, p)


@lru_cache(None)
def weights(us):
    hi = max(us)
    return (tuple(((1 << 3 * e) * 9 ** (hi - e) for e in us)), 9**hi)


def moment(v, i, u):
    ws, den = weights(tuple((u[i - k] for k in range(len(v)))))
    return F(sum((x * y for x, y in zip(v, ws))), den)


def kernel_hnf(mat, ncols):
    nr = len(mat)
    rows = []
    for k in range(ncols):
        rows.append(
            [mat[i][k] for i in range(nr)] + [1 if j == k else 0 for j in range(ncols)]
        )
    H = flint.fmpz_mat(rows).hnf().tolist()
    ker = [[int(x) for x in r[nr:]] for r in H if all((int(x) == 0 for x in r[:nr]))]
    if ker:
        ker = [[int(x) for x in r] for r in flint.fmpz_mat(ker).lll().tolist()]
    return ker


def small_kernel(mat, ncols):
    A = flint.fmpz_mat(mat)
    K, b = A.nullspace()
    require(b > 0, 'Exact arithmetic obligation')
    free = []
    for k in reversed(range(ncols)):
        cand = free + [k]
        T = flint.fmpq_mat([[K[i, j] for j in range(b)] for i in cand])
        if T.rank() > len(free):
            free = cand
        if len(free) == b:
            break
    free.sort()
    V = flint.fmpq_mat([[K[i, j] for j in range(b)] for i in free])
    H = flint.fmpq_mat([[K[i, j] for j in range(b)] for i in range(ncols)]) * V.inv()
    B = flint.fmpz_mat([[int(i == j) for j in range(b)] for i in range(b)])
    for i in range(ncols):
        if i in free:
            continue
        v = flint.fmpq_mat([[H[i, j] for j in range(b)]]) * B.transpose()
        d = math.lcm(*(int(v[0, j].denominator) for j in range(b)))
        if d == 1:
            continue
        a = [int(v[0, j] * d) for j in range(b)]
        sol = kernel_hnf([a + [-d]], b + 1)
        require(len(sol) == b, 'Exact arithmetic obligation')
        P = flint.fmpz_mat([r[:b] for r in sol])
        B = (P * B).lll()
    R = H * B.transpose()
    require(
        all((R[i, j].denominator == 1 for i in range(ncols) for j in range(b))),
        'Exact arithmetic obligation',
    )
    rows = [[int(R[i, j]) for i in range(ncols)] for j in range(b)]
    rows = [[int(x) for x in row] for row in flint.fmpz_mat(rows).lll().tolist()]
    require(
        A * flint.fmpz_mat(rows).transpose() == flint.fmpz_mat(A.nrows(), b),
        'Exact arithmetic obligation',
    )
    return rows


def profile(r, n, u):
    weights = [None if not x else val(x, 2) + 3 * u[n + 1 - k] for k, x in enumerate(r)]
    a = min((x for x in weights if x is not None))
    initial = [k for k, x in enumerate(weights) if x == a]
    m = moment(r, n + 1, u)
    v = None if not m else val(m, 2)
    require((len(initial) % 2 == 1) == (v == a), 'Exact arithmetic obligation')
    return dict(
        bits=max(map(abs, r)).bit_length(),
        a=a,
        beta=v,
        delta=None if v is None else v - a,
        initial=initial,
    )


def construct(n, eps, cols=None, small=False):
    C, u = exponents(n, eps)
    if cols is None:
        b = (n + 1) // 2
        cols = list(range(n - b + 1, 2 * n + 1))
    mat = int_rows(u, range(1, n + 1), cols)
    kernel = small_kernel(mat, len(cols)) if small else kernel_hnf(mat, len(cols))
    require(len(kernel) == len(cols) - n, 'Full row rank on specified support')
    K = [inflate(v, cols, n) for v in kernel]
    for r in K:
        require(
            all(moment(r, i, u) == 0 for i in range(1, n + 1)),
            'Every original rational moment vanishes',
        )
    K.sort(key=norm)
    return C, u, K
