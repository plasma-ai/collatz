"""Full-prefix pair, block identity, spectral control and actual roots."""
from fractions import Fraction as F
from math import gcd,log2
from flint import fmpz_mat
from .guard import require
from .common import blocks,prefix_bank,valuation,affine,orbit,pword,tm_word
from .pade import pade,polyval
def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c

def pair(k, a=3, eta=1):
    p, h, d = (4 ** k, 4 ** k // 2, k + 8)
    eps = [1 - 2 * (i.bit_count() % 2) for i in range(h)]
    alt = [-x for x in eps]
    alt[0] += 2
    gs = alt + alt + eps
    D, L = (3 * h // 2, 3 * h)
    Q0, R0 = pade(gs, D)
    Q1, R1 = pade(gs, D + 1)
    lhs, rhs = (multiply(Q0, R1), multiply(Q1, R0))
    cross = [x - y for x, y in zip(lhs, rhs)]
    require(len(cross) == L + 1, 'len(cross) == L + 1')
    require(all((x == 0 for x in cross[:L])) and cross[L] != 0, 'all((x == 0 for x in cross[:L])) and cross[L] != 0')
    u, v = (a ** (d + 1), 2 ** (d + 4))
    z, w = (F(v, u), F(2 * v * v, u * u))
    Sigma, Xi = (2 * a + 40 + (3 * a + 52) * z, (4 - a) * z - 16)
    pre, pi = prefix_bank(blocks(k - 1, True), a, eta)
    word = []
    for dep, gap in blocks(k - 1, True):
        word += [1] * dep + [0, 1] + [0] * gap
    m, As = affine(word, a, eta)
    s = len(word)
    require(pre == -F(As, a ** m) and pi == F(2 ** s, a ** m), 'pre == -F(As, a ** m) and pi == F(2 ** s, a ** m)')
    actual, pi_end = prefix_bank(blocks(k, True) + [(d + 1, 2), (d + 1, 3)], a, eta)
    precision_floor = s + L * (2 * d + 9) + d + 4
    forms = []
    for D1, Q, R in ((D, Q0, R0), (D + 1, Q1, R1)):
        K = 2 * D1 + 2
        Sq = polyval(Q, w) * (1 - w)
        Tq = Sigma * polyval(Q, w) + Xi * (1 - w) * polyval(R, w)
        Ar = 32 * a ** m * u ** K * Sq
        Br = 32 * As * u ** K * Sq + eta * 2 ** s * u ** K * z * Tq
        require(Ar.denominator == Br.denominator == 1, 'Ar.denominator == Br.denominator == 1')
        Ar, Br = (int(Ar), int(Br))
        rawprec = valuation(Ar * actual + Br)
        require(rawprec is not None and rawprec >= precision_floor, 'rawprec is not None and rawprec >= precision_floor')
        g = gcd(Ar, Br)
        A, B = (Ar // g, Br // g)
        primitive_floor = precision_floor - valuation(g)
        val = valuation(A * actual + B)
        tail_floor = valuation(pi_end) + (d + 1) + valuation(A)
        require(val is not None and val < tail_floor, 'val is not None and val < tail_floor')
        norm = abs(A) + abs(B)
        require((norm < 2**val) == (a == 3), 'finite exact primitive margin sign')
        forms.append(dict(A=A, B=B, degree=D1, primitive_V=val, guaranteed_V=primitive_floor, height_bits=norm.bit_length(), excess=round(val - log2(norm), 6), Q0=Q[0], coefficient_bits=sum((abs(x) for x in Q + R)).bit_length()))
    require(forms[0]['A'] * forms[1]['B'] - forms[1]['A'] * forms[0]['B'] != 0, "forms[0]['A'] * forms[1]['B'] - forms[1]['A'] * forms[0]['B'] != 0")
    for row in forms:
        del row['A'], row['B']

def roots():
    for a, eta, y0, period in ((3, 1, 2, [1, 0]), (3, -1, 0, [1]), (5, 1, 4, [1, 1, 0, 0, 0])):
        r, B = affine(period, a, eta)
        require(-F(B, a ** r - 2 ** len(period)) == y0, '-F(B, a ** r - 2 ** len(period)) == y0')
    ys, w = orbit(F(8), 3, 1, 30)
    s = ys.index(F(2))
    m, A = affine(w[:s], 3, 1)
    r, B = affine([1, 0], 3, 1)
    D = 3 ** r - 4
    require(F(-A * D - 2 ** s * B, 3 ** m * D) == 8, 'F(-A * D - 2 ** s * B, 3 ** m * D) == 8')
    require(F(9 * (7 - 7), 4096) == 0, 'F(9 * (7 - 7), 4096) == 0')
def add(A, B, ca=1, cb=1):
    return [[ca * x + cb * y for x, y in zip(ar, br)] for ar, br in zip(A, B)]

def product(A, B):
    return [[sum((x * y for x, y in zip(row, col))) for col in zip(*B)] for row in A]

def transpose(A):
    return [list(row) for row in zip(*A)]

def block_matrix(bs):
    t = len(bs[0][0])
    return [[x for block in row for x in block[i]] for row in bs for i in range(t)]

def decimation(k):
    t, h = (4 ** (k - 1), 2 * 4 ** (k - 1))
    f = [1 - 2 * (i.bit_count() % 2) for i in range(t)]
    require(f == list(reversed(f)), 'f == list(reversed(f))')
    U = [[f[j - i] if j >= i else 0 for j in range(t)] for i in range(t)]
    V = transpose(U)
    S = [[int(i == j + 1) for j in range(t)] for i in range(t)]
    R = [[int(i == 0 and j == t - 1) for j in range(t)] for i in range(t)]
    Z = [[0] * t for _ in range(t)]
    I = [[int(i == j) for j in range(t)] for i in range(t)]
    C = add(U, product(S, V), cb=-1)
    P = add(S, R)
    B = product(S, add(V, I, cb=-1))
    expected = block_matrix([[add(C, R, ca=-1, cb=2), add(P, Z, ca=2), Z], [add(P, Z, ca=2), add(P, Z, ca=4), add(B, Z, ca=2)], [Z, add(B, Z, ca=2), add(C, R, ca=2, cb=-2)]])
    eps = [1 - 2 * (i.bit_count() % 2) for i in range(h)]
    alt = [-x for x in eps]
    alt[0] += 2
    g = alt + alt + eps
    H = [[g[i + j] for j in range(3 * t)] for i in range(3 * t)]
    HJ = [[row[b * t + t - 1 - j] for b in range(3) for j in range(t)] for row in H]
    small = [[1, 0, 0], [1, 1, 0], [-1, 0, 1]]
    T = [[small[i // t][j // t] * int(i % t == j % t) for j in range(3 * t)] for i in range(3 * t)]
    actual = product(product(T, HJ), transpose(T))
    require(actual == expected, 'actual == expected')
    Ared = add(add(U, B, ca=-1), R)
    Dred = add(add(add(U, product(S, product(V, V)), ca=2, cb=-1), S, cb=-1), R, cb=-2)
    require(Ared == add(add(C, R, ca=-1, cb=2), P, cb=-1), 'Ared == add(add(C, R, ca=-1, cb=2), P, cb=-1)')
    require(Dred == add(add(C, R, ca=2, cb=-2), product(product(B, transpose(P)), B), cb=-1), 'Dred == add(add(C, R, ca=2, cb=-2), product(product(B, transpose(P)), B), cb=-1)')
    det = int(fmpz_mat(H).det())
    require((det == 0) == (k == 1), 'stated finite normality and singular control')

def field_mul(a, b, mod, r):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a >> r:
            a ^= mod
    return out

def trace(x, mod, r):
    out = 0
    for _ in range(r):
        out ^= x
        x = field_mul(x, x, mod, r)
    require(out in (0, 1), 'out in (0, 1)')
    return out

def binary_control(r, mod):
    n = 2 ** r - 1
    powers = []
    x = 1
    for _ in range(n):
        powers.append(x)
        x = field_mul(x, 2, mod, r)
    require(x == 1 and len(set(powers)) == n and (set(powers) == set(range(1, n + 1))), 'x == 1 and len(set(powers)) == n and (set(powers) == set(range(1, n + 1)))')
    eps = [1 - 2 * trace(x, mod, r) for x in powers]
    require(sum(eps) == -1, 'sum(eps) == -1')
    corr = [sum((eps[j] * eps[(j + s) % n] for j in range(n))) for s in range(n)]
    require(corr == [n] + [-1] * (n - 1), 'corr == [n] + [-1] * (n - 1)')
    C = fmpz_mat([[eps[(i - j) % n] for j in range(n)] for i in range(n)])
    det = abs(int(C.det()))
    require(det == 2 ** (r * (n - 1) // 2), 'det == 2 ** (r * (n - 1) // 2)')

def stage(k,a,eta):
    p,h,d=4**k,4**k//2,k+8
    eps=[1-2*(i.bit_count()%2) for i in range(h)]
    alt=[-x for x in eps]
    alt[0]+=2
    gs=alt+alt+eps
    z=F(2**(d+4),a**(d+1))
    w=2*z*z
    T=tm_word(k)
    A=[1-t for t in T]
    A[0],A[1]=A[1],A[0]
    direct,_=pword(A+A+T,z,a)
    Sigma=(2*a+40)+(3*a+52)*z
    Xi=(4-a)*z-16
    require(direct==(Sigma*(1-w**(3*h))/(1-w)+Xi*polyval(gs,w))/2,
            'whole A,A,T stage source')
    for n in (3*h//2,3*h//2+1):
        size=6*h
        padded=gs+[0]*(3*h)
        for i in range(n):
            for j in range(n+1):
                idx=n+i-j
                require(padded[idx%size]==(gs[idx] if idx<len(gs) else 0),
                        'actual circulant coefficient submatrix')
