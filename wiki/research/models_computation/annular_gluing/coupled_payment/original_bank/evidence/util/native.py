"""Exact native arithmetic and constructive comparison helpers.

The rational-nullspace LLL basis is an integer sublattice, not a claim of
saturation or minimum coefficient height. Returned rows are checked literally.
"""
import math
from fractions import Fraction as F
from pathlib import Path
import flint

P, Q, R = 243, 128, 115
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
MINIMA = ROOT / "wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/assets/height_minima.json"

def need(ok, label):
    if not ok:
        raise AssertionError(label)


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else 10**9


def native_source(word):
    n = len(word)
    mod = Q**n
    carry = sum(int(e) * Q**i * P**(n - 1 - i) for i, e in enumerate(word))
    r = -R * carry * pow(P, -n, mod) % mod
    return r + mod * ((106 - r) * pow(mod, -1, R) % R)


def path(y, eps):
    need(y > 0 and y % R == 106, 'positive native source coset')
    need(all(e in (0, 1) for e in eps), 'binary native digits')
    ys = [y]
    for e in eps:
        need((ys[-1] + e) % Q == 0, 'native phase')
        ys.append((P * ys[-1] + R * e) // Q)
    return ys


def legal_length(y, cap):
    """Number of legal native digits of y (stops at the first illegal residue)."""
    eps, s = [], y
    while len(eps) < cap:
        r = s % Q
        if r == 0:
            e = 0
        elif r == Q - 1:
            e = 1
        else:
            break
        eps.append(e)
        s = (P * s + R * e) // Q
    return eps


def kernel_rows(eps, d, N):
    rows = [[eps[k - j] if 0 <= k - j else 0 for j in range(d + 1)] for k in range(d + 1, N)]
    if not rows:
        return [[int(i == j) for j in range(d + 1)] for i in range(d + 1)]
    X, nul = flint.fmpz_mat(rows).nullspace()
    if nul == 0:
        return []
    basis = [[int(X[i, c]) for i in range(d + 1)] for c in range(nul)]
    red = flint.fmpz_mat(basis).lll()
    return [[int(red[r, c]) for c in range(d + 1)] for r in range(red.nrows())]


def conv(b, eps, k):
    return sum(b[j] * eps[k - j] for j in range(len(b)) if 0 <= k - j < len(eps))


def s_seq(b, ys, k):
    return sum(b[j] * ys[k - j] for j in range(len(b)))


def part1(word, y):
    eps = [int(c) for c in word]
    N = len(eps)
    d = 3 * N // 4
    ys = path(y, eps)
    checked = 0
    for b in kernel_rows(eps, d, N):
        a = [conv(b, eps, k) for k in range(d + 1)]
        U = sum(b[j] * Q**j * P**(d - j) for j in range(d + 1))
        V = sum(a[j] * Q**j * P**(d - j) for j in range(d + 1))
        D = P * y * U + R * V
        need(D % Q**N == 0, 'P4')
        need(D == Q**(d + 1) * s_seq(b, ys, d + 1), 's identity D=Q^(d+1)s_(d+1)')
        need(D * P**(N - d - 1) == Q**N * s_seq(b, ys, N), 'orbit form')
        for k in range(d, N):
            need(Q * s_seq(b, ys, k + 1) == P * s_seq(b, ys, k) + R * conv(b, eps, k), 's recurrence')
        need(s_seq(b, ys, d + 1) % Q**(N - d - 1) == 0, 'window divisibility')
        checked += 1
    return checked


def gauss_reduce(u, v):
    def n2(w):
        return w[0] * w[0] + w[1] * w[1]
    if n2(u) > n2(v):
        u, v = v, u
    while True:
        mu = round(F(u[0] * v[0] + u[1] * v[1], n2(u)))
        v = (v[0] - mu * u[0], v[1] - mu * u[1])
        if n2(v) >= n2(u):
            return u, v
        u, v = v, u


def pair_rows(r, M):
    """Reduced basis of {(a,d): a = d r mod M}; PAIR certified lower bound."""
    u, v = gauss_reduce((M, 0), (r % M, 1))
    rows = []
    for a, d in (u, v):
        if d < 0:
            a, d = -a, -d
        rows.append((a, d))
    bounds = [F(M + a, d) for a, d in rows if d > 0 and abs(a) < M]
    cert = min(bounds) if len(bounds) == 2 else None
    return rows, cert


def mixed_fixtures():
    out = {}
    # 71, word gf: h=3, J={0}; Y=p+5.
    h, M = 3, 2 * 8**3
    PJ = 9**(h - 0 - 2)
    res = 12 * PJ * pow(9**h, -1, M) % M
    Y = 76
    need(res == Y % M, '71 gf residue')
    rows, cert = pair_rows(res, M)
    need(set(rows) == {(4, 27), (-36, 13)}, 'reduced basis is (4,27),(-36,13)')
    need(1 * Y - 76 == 0 and 13 * Y + 36 == M and 27 * Y - 4 == 2 * M, 'zero row and dividends 1024, 2048')
    need((76, 1) == (4 - 2 * (-36), 27 - 2 * 13), 'zero row = row1 - 2 row2, excluded by reduction')
    out['gf71'] = {'rows': rows, 'pair_bound': str(cert), 'zero_row': [76, 1],
                   'dividends_over_M': [(27 * Y - 4) // M, (13 * Y + 36) // M]}
    need(cert == F(1028, 27) and cert >= 2**h, 'PAIR certifies Y>=1028/27>=2^h')
    # h19 word.
    word = 'gfffffgfffggfg'
    p = 47088540050221127
    h, J, w = 0, [], 0
    for ch in word:
        if ch == 'g':
            J.append(w)
            w += 2
        else:
            w += 1
    h = w
    need(h == 19, 'weight 19')
    M = 2 * 8**h
    PJ = sum(8**j * 9**(h - j - 2) for j in J)
    res = 12 * PJ * pow(9**h, -1, M) % M
    Y = p + 5
    need(Y % M == res, 'h19 residue')
    rows, cert = pair_rows(res, M)
    a, dd = 315372, 31609
    need((dd * Y - a) % M == 0 and dd * Y - a != 0, 'repair row is a lattice row with nonzero dividend')
    out['h19'] = {'rows': [list(r) for r in rows], 'pair_bound_log2': float(math.log2(cert)),
                  'mc2_log2': h, 'repair_bound_log2': math.log2((M + a) / dd),
                  'repair_dividend_over_M': (dd * Y - a) // M,
                  'pair_bound_ge_2^h': cert >= 2**h}
    return out


def p10_fixture():
    p, N = 10, 84
    coeff = [int(i % p == 0) + int(i % (p + 1) == 1) for i in range(101)]
    need(all(c in (0, 1) for c in coeff[:N]) and coeff[100] == 2, 'delayed overlap word')
    word = ''.join(map(str, coeff[:N]))
    y = native_source(word)
    eps = coeff[:N]
    ys = path(y, eps)
    Bp = [1] * p + [0] + [-1] * p      # (1+..+X^(p-1)) - (X^(p+1)+..+X^(2p))
    Ap = [1] + [2] * p
    d = len(Bp) - 1
    for k in range(d + 1, N):
        need(conv(Bp, eps, k) == 0, 'generator annihilates the prefix window')
    for k in range(d + 1):
        need(conv(Bp, eps, k) == (Ap[k] if k < len(Ap) else 0), 'A_p truncation')
    s = s_seq(Bp, ys, d + 1)
    U = sum(Bp[j] * Q**j * P**(d - j) for j in range(d + 1))
    V = sum((Ap[j] if j < len(Ap) else 0) * Q**j * P**(d - j) for j in range(d + 1))
    D = P * y * U + R * V
    need(D == Q**(d + 1) * s and D > 0 and U > 0 and V > 0, 'positive generator pays')
    need(D % Q**N == 0, 'P4 at N84')
    # the legal continuation of this least source
    full = legal_length(y, 400)
    L = len(full)
    first_fail = next((k for k in range(d + 1, L) if conv(Bp, full, k) != 0), None)
    rec = {'y_bits': y.bit_length(), 'legal_length': L, 'generator_height': sum(map(abs, Bp)),
           's_d1_log2_over_Q': math.log2(s) / 7, 'first_generator_failure_on_actual_path': first_fail}
    if first_fail is not None:
        cK = conv(Bp, full, first_fail)
        rec['c_K'] = cK
        rec['future_certified'] = cK % 128 != 0
    return rec


def odd_orbit(m, cap=100000):
    """Accelerated odd map with exact original-scale ledger."""
    t, A, n = 0, 0, m
    x, E = F(1), F(0)
    rows = []
    while True:
        S = x * n
        W = x * (n - 1)
        C = E * 3**t
        need(S == m + E and C.denominator == 1, 'S=m+E with integral C')
        need(W == m - 1 - F(2**A - C - 3**t, 3**t), 'W=m-1-D/3^t')
        rows.append({'t': t, 'n': n, 'A': A, 'x': x, 'E': E, 'S': S, 'W': W, 'j': n.bit_length() - 1})
        if n == 1 or t >= cap:
            break
        k = 3 * n + 1
        a = v2(k)
        E = E + x / 3
        x = x * F(2**a, 3)
        n = k >> a
        A += a
        t += 1
        need(x == F(2**A, 3**t), 'scale')
    return rows
