"""Exact checks of the general H-word identities on actual BOD sources."""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
from fractions import Fraction as Q
import json, math, random, sys
from pathlib import Path
ASSET = Path(__file__).resolve().parents[4] / 'evidence/assets/mixed_identity_input.json'

def need(c, m):
    if not c:
        raise SystemExit('FAIL ' + m)

class Src:

    def __init__(s, word):
        s.w = word
        K = len(word)
        E = sum(word)
        s.K = K
        s.D = 2 ** E - 3 ** K
        need(s.D > 0, 'D>0')
        S = [0]
        for e in word:
            S.append(S[-1] + e)
        s.S = S
        x0 = Q(sum((3 ** (K - 1 - j) * 2 ** S[j] for j in range(K))), s.D)
        xs = [x0]
        for e in word[:-1]:
            xs.append((3 * xs[-1] + 1) / Q(2) ** e)
        need((3 * xs[-1] + 1) / Q(2) ** word[-1] == x0, 'closure')
        s.x = xs

    def h(s, i):
        x = s.x[i]
        n, d = (x.numerator, x.denominator)
        k = n.bit_length() - d.bit_length()
        if Q(2) ** k > x:
            k -= 1
        if Q(2) ** (k + 1) <= x:
            k += 1
        return k

    def mu(s, i, j):
        return Q(3 ** (j - i), 2 ** (s.S[j] - s.S[i]))

    def z(s, i):
        y = Q(0)
        for e in s.w[:i]:
            y = (3 * y + 1) / Q(2) ** e
        return y

    def Tw(s, i, j, y):
        for e in s.w[i:j]:
            y = (3 * y + 1) / Q(2) ** e
        return y

def v(q, p):
    n, d = (q.numerator, q.denominator)
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    while d % p == 0:
        d //= p
        a -= 1
    return a

def canon(src, labs):
    H = max((src.h(i) for i in labs))
    l = {i: 2 ** (H - src.h(i)) for i in labs}
    o = sorted(labs, key=lambda i: (l[i] * src.x[i], i))
    i, j, k = o
    raw = {i: l[j] - l[k], j: l[k] - l[i], k: l[i] - l[j]}
    g = math.gcd(*[abs(c) for c in raw.values()])
    if g == 0:
        return None
    c = {t: raw[t] // g for t in raw}
    T = sum((c[t] * src.x[t] for t in c))
    if T == 0:
        return None
    s = v(src.D * T, 2)
    t = v(src.D * T, 3)
    u = (1 if T > 0 else -1) * Q(1, 2 ** s) / Q(3) ** t
    return dict(c=c, T=T, u=u, s=s, t=t, g=g, N=u * T)

def phi(w):
    r = len(w)
    F = sum(w)
    n = sum((3 ** (r - 1 - j) * 2 ** sum(w[:j]) for j in range(r)))
    return Q(n, 2 ** F) / (1 - Q(3 ** r, 2 ** F))

def check_H(src, a, b, c):
    """T_H raw = q(x_c-x_b) - (p-1)(Y-x_a) [up] or q(x_c-x_b)-(p-1)(x_a-Y) [down], Y-phi=lam(x_b-phi)."""
    hb, hc, ha = (src.h(b), src.h(c), src.h(a))
    if not (ha < min(hb, hc) and hb != hc):
        return None
    w = src.w[b:c]
    r = len(w)
    F = sum(w)
    Pw = Q(3 ** r, 2 ** F)
    ph = phi(w)
    up = hc > hb
    m = abs(hc - hb)
    p = 2 ** m
    q = 2 ** (max(hb, hc) - ha)
    x = src.x
    if up:
        Y = (p * x[c] - x[b]) / (p - 1)
        lam = (p * Pw - 1) / (p - 1)
        raw = q * (x[c] - x[b]) - (p - 1) * (Y - x[a])
    else:
        Y = (p * x[b] - x[c]) / (p - 1)
        lam = (p - Pw) / (p - 1)
        raw = q * (x[c] - x[b]) - (p - 1) * (x[a] - Y)
    need(Y - ph == lam * (x[b] - ph), 'homothety about the H-word fixed point')
    f = canon(src, [a, b, c])
    eH = math.gcd(m, abs(max(hb, hc) - ha - m) if up else abs(hb - ha))
    gH = 2 ** math.gcd(m, min(hb, hc) - ha) - 1
    need(f['T'] * f['g'] == raw or f['T'] * f['g'] == -raw, 'raw H form matches canonical primitive form times divisor')
    need(f['g'] == gH, 'primitive H divisor 2^gcd-1')
    sq = v(q * (x[c] - x[b]), 2)
    sy = v(x[a] - Y, 2)
    if sy < sq:
        need(f['s'] == sy, 'binary content equals virtual agreement')
    return dict(up=up, m=m, r=r, F=F, s=f['s'], sY=sy, sq=sq)

def main():
    row = json.load(open(ASSET))
    src = Src(row['word'])
    a, b, c = (20, 86, 87)
    A, B, C = (3, 1, 89)
    fH = canon(src, [a, b, c])
    fL = canon(src, [A, B, C])
    x = src.x
    hA, hB, hC = (src.h(A), src.h(B), src.h(C))
    d = hB - hA
    D0 = 2 ** d
    qL = 2 ** (hC - hB)
    gL = fL['g']
    w = src.w[b:c]
    r = len(w)
    F = sum(w)
    Pw = Q(3 ** r, 2 ** F)
    ph = phi(w)
    p = 2 ** (src.h(c) - src.h(b))
    qH = 2 ** (src.h(c) - src.h(a))
    M = (D0 * src.mu(0, B) - src.mu(0, A)) / (D0 - 1)
    B0 = (D0 * src.z(B) - src.z(A)) / (D0 - 1)
    rawL = qL * (D0 - 1) * (x[C] - M * x[0] - B0) + (x[B] - x[A])
    rawH = qH * (x[c] - x[b]) - (p - 1) * ((p * x[c] - x[b]) / (p - 1) - x[a])
    UL = fL['N'] / rawL
    UH = fH['N'] / rawH
    need(abs(UL) == abs(fL['u']) / gL and abs(UH) == abs(fH['u']) / fH['g'], 'units are actual normalizers over primitive divisors')
    PC = src.mu(b, C)
    need(UH * qH * (Pw - 1) == UL * qL * (D0 - 1) * PC, 'AMP')
    need(B0 == src.Tw(b, C, ph), 'K1 as fixed-point transport B0=T_bC(phi_w)')
    Y = (p * x[c] - x[b]) / (p - 1)
    Z = fH['N'] - fL['N']
    need(Z == UL * (qL * (D0 - 1) * M * x[0] - (x[B] - x[A])) - UH * (p - 1) * (Y - x[a]), 'general residual identity G1')
    lhs = abs(3 ** r - 2 ** F) * gL
    rhs = fH['g'] * (D0 - 1)
    q_ = Q(rhs, lhs)
    need(q_.denominator == 1 and True, '')
    n = q_.numerator
    while n % 3 == 0:
        n //= 3
    need(n == 1, 'AMP rigidity |3^r-2^F| g_L 3^j = g_H (2^d-1)')
    nu = -v(B0, 2)
    FbC = src.S[C] - src.S[b]
    R = C - b
    need(v(x[b] - ph, 2) == FbC - nu, 'K1 binary depth v2(x_b-phi)=F_bC-nu')
    cbC = src.Tw(b, C, Q(0))
    diff = B0 - cbC
    need(v(diff, 3) >= R, 'K1 ternary congruence B0==c_bC mod 3^R')
    out = dict(witness=dict(d=d, eL=round(math.log2(gL + 1)), gH=fH['g'], nu=nu, FbC=FbC, R=R, v3diff=v(diff, 3), Z=str(Z)[:40]))
    random.seed(20261028)
    cnt = 0
    words = set()
    for trial in range(30):
        K = 4 * random.randint(20, 40) + 1
        E = math.ceil(K * math.log2(3)) + 1
        blocks = []
        for _ in range((K - 1) // 4):
            blocks += random.choice([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [3, 1, 1, 1], [1, 3, 1, 1], [1, 1, 3, 1], [1, 1, 1, 3]])
        k = E - sum(blocks)
        if k < 1:
            continue
        word = blocks + [k]
        s = Src(word)
        for _ in range(60):
            a = random.randrange(0, 8)
            b = random.randrange(20, len(word) - 12)
            c = b + random.randint(1, 9)
            res = check_H(s, a, b, c)
            if res:
                cnt += 1
                words.add(tuple(word[b:c]))
    out['random_H_checks'] = cnt
    out['distinct_H_words'] = len(words)
    print(json.dumps(out, indent=1))
main()
