"""Exact first tests for negative-cycle shadows and general-anchor failure."""
from fractions import Fraction as F
from pathlib import Path
from random import Random
from math import lcm
import json
import sys
HERE = Path(__file__).resolve().parent
from words import source, rho, v2q
MOTIFS = {1: (1,), 5: (1, 2), 17: (1, 1, 1, 2, 1, 1, 4)}

def rho_m(w, m):
    R = 0
    Q = 1
    for a in w:
        R = m * R + Q
        Q *= 2 ** a
    return R

def controls():
    for m, d, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17)]:
        x = start
        seen = []
        word = []
        while not seen or x != start:
            if not (x not in seen and len(seen) < 100):
                raise AssertionError('x not in seen and len(seen) < 100')
            seen.append(x)
            z = m * x + d
            a = 0
            while z % 2 == 0:
                z //= 2
                a += 1
            if not a >= 1:
                raise AssertionError('a >= 1')
            word.append(a)
            x = z
        R = rho_m(word, m)
        Delta = 2 ** sum(word) - m ** len(word)
        if not F(d * R, Delta) == start:
            raise AssertionError('F(d * R, Delta) == start')
        print(json.dumps(dict(control=[m, d, start], states=seen, word=word, numerator=R, conductor=Delta)))

def test_word(H, kinds, reps, rhos):
    alpha = []
    J = set()
    starts = []
    for q, r, rh in zip(kinds, reps, rhos):
        starts.append(len(alpha))
        alpha.extend(MOTIFS[q] * r)
        J.add(len(alpha))
        alpha.append(rh)
    src = source(alpha, J, H)
    if src is None:
        return False
    xs, XY, e = src
    B = 2 ** H
    c = B - 1
    d = lcm(*(x.denominator for x in xs))
    V = []
    for q, r, p in zip(kinds, reps, starts):
        X, Y = XY[p]
        v = d * (q * c - X + B * Y)
        if not (v.denominator == 1 and v2q(v) == sum(MOTIFS[q]) * r + 1):
            raise AssertionError('v.denominator == 1 and v2q(v) == sum(MOTIFS[q]) * r + 1')
        V.append(v)
    k = len(kinds)
    pp = 0
    for i, (q, r, rh) in enumerate(zip(kinds, reps, rhos)):
        qi = kinds[(i + 1) % k]
        lam = F(-3 ** (len(MOTIFS[q]) * r + 1), 2 ** (sum(MOTIFS[q]) * r + rh))
        mu = d * c * (qi + F(3 * q - 1, 2 ** rh))
        if not (V[(i + 1) % k] == mu + lam * V[i] and mu > 0):
            raise AssertionError('V[(i + 1) % k] == mu + lam * V[i] and mu > 0')
        if V[i] < 0:
            if not V[(i + 1) % k] > 0:
                raise AssertionError('V[(i + 1) % k] > 0')
        if V[i] > 0 and V[(i + 1) % k] > 0:
            pp += 1
            if not V[(i + 1) % k] < mu:
                raise AssertionError('V[(i + 1) % k] < mu')
    if not (pp > 0 and d > 1):
        raise AssertionError('pp > 0 and d > 1')
    return True

def mixed_motifs():
    rng = Random(2058)
    count = 0
    for H in [2, 3, 4, 5, 7, 11, 21, 37]:
        for k in [1, 3, 5, 7]:
            for _ in range(6):
                qs = [rng.choice(list(MOTIFS)) for _ in range(k)]
                rs = [rng.randrange(0, 5) for _ in range(k)]
                rhos = [H + rng.randrange(1, 4) for _ in range(k)]
                count += test_word(H, qs, rs, rhos)
    H = 5
    B = 2 ** H
    bounds = [F(3, 4) ** H * (1 + F(25, B)), F(3, 2 * B) * F(9, 8) ** ((H + 1) // 3) * (5 + F(25, B)), F(3, 2 * B) * F(2187, 2048) ** ((H + 3) // 11) * (17 + F(25, B))]
    if not bounds == [F(13851, 32768), F(44955, 131072), F(1707, 2048)]:
        raise AssertionError('bounds == [F(13851, 32768), F(44955, 131072), F(1707, 2048)]')
    if not all((b < 1 for b in bounds)):
        raise AssertionError('all((b < 1 for b in bounds))')
    print(json.dumps(dict(mixed_words=count, base_propagation_bounds=list(map(str, bounds)))))

def noninteger_motif():
    motif = (1, 1, 2)
    p = 19
    d = 11
    if not F(rho(motif), 3 ** 3 - 2 ** 4) == F(p, d):
        raise AssertionError('F(rho(motif), 3 ** 3 - 2 ** 4) == F(p, d)')
    tested = 0
    for H in [3, 5, 11, 21]:
        for r in [0, 1, 2, 4, 8]:
            alpha = list(motif * r) + [H + 2]
            src = source(alpha, {len(alpha) - 1}, H)
            if src is None:
                continue
            xs, XY, e = src
            c = 2 ** H - 1
            U = XY[0][0] - 2 ** H * XY[0][1]
            V = p * c - d * U
            if not v2q(V) == 4 * r + 1:
                raise AssertionError('v2q(V) == 4 * r + 1')
            lam = F(-3 ** (3 * r + 1), 2 ** (4 * r + H + 2))
            mu = c * (p + F(3 * p - d, 2 ** (H + 2)))
            if not V == mu + lam * V:
                raise AssertionError('V == mu + lam * V')
            tested += 1
    rows = []
    for r in range(1, 13):
        modulus = 2 ** (4 * r + 1)
        q = 19 * pow(11, -1, modulus) % modulus
        if not (11 * q - 19) % modulus == 0:
            raise AssertionError('(11 * q - 19) % modulus == 0')
        if not q >= F(modulus + 19, 11):
            raise AssertionError('q >= F(modulus + 19, 11)')
        z = q
        for a in motif * r:
            nz = 3 * z - 1
            if not v2q(F(nz)) == a:
                raise AssertionError('v2q(F(nz)) == a')
            z = nz // 2 ** a
        rows.append((r, q))
    print(json.dumps(dict(rational_shadow_tests=tested, least_integer_shadow_residues=rows)))

def negative_mu():
    H = 3
    c = 7
    block = [1, 2] + [1] * 8 + [4]
    mu = F(0)
    lam = F(1)
    for j, a in enumerate(block):
        rev = j == len(block) - 1
        mu = (c * (2 ** a + 2) - 3 * mu) / 2 ** a if rev else (3 * mu + c * (2 ** a - 2)) / 2 ** a
        lam = lam * (-3 if rev else 3) / 2 ** a
    if not (mu == F(-73269, 8192) and lam == F(-177147, 32768)):
        raise AssertionError('mu == F(-73269, 8192) and lam == F(-177147, 32768)')
    alpha = block + [4, 4]
    J = {10, 11, 12}
    xs, XY, e = source(alpha, J, H)
    if not min(xs) > 0:
        raise AssertionError('min(xs) > 0')
    W0 = c - XY[0][0] + 8 * XY[0][1]
    W1 = c - XY[11][0] + 8 * XY[11][1]
    if not W1 == mu + lam * W0:
        raise AssertionError('W1 == mu + lam * W0')
    print(json.dumps(dict(negative_mu_word=alpha, reverse_indices=sorted(J), mu=str(mu), lam=str(lam), W0=str(W0), W1=str(W1))))

def one_run_blocks():
    rng = Random(2056)
    tested = 0
    for H in [1, 2, 3, 4, 5, 11, 21, 37]:
        for k in [1, 3, 5, 7]:
            for _ in range(8):
                alpha = []
                J = set()
                anchors = []
                ms = []
                for i in range(k):
                    P = [rng.randrange(2, 6) for _ in range(rng.randrange(4))]
                    Q = [rng.randrange(2, 6) for _ in range(rng.randrange(4))]
                    m = rng.randrange(9)
                    alpha.extend(P)
                    anchors.append(len(alpha))
                    ms.append(m)
                    alpha.extend([1] * m + Q)
                    J.add(len(alpha))
                    alpha.append(H + rng.randrange(1, 5))
                src = source(alpha, J, H)
                if src is None:
                    continue
                xs, XY, e = src
                c = 2 ** H - 1
                t = len(alpha)
                d = lcm(*(x.denominator for x in xs))
                Ws = [d * (c - XY[p][0] + 2 ** H * XY[p][1]) for p in anchors]
                if not all((v2q(w) == m + 1 for w, m in zip(Ws, ms))):
                    raise AssertionError('all((v2q(w) == m + 1 for w, m in zip(Ws, ms)))')
                pp = 0
                for i, p in enumerate(anchors):
                    q = anchors[(i + 1) % k]
                    mu = F(0)
                    lam = F(1)
                    for j in range((q - p) % t or t):
                        phase = (p + j) % t
                        a = alpha[phase]
                        rev = phase in J
                        mu = (d * c * (2 ** a + 2) - 3 * mu) / 2 ** a if rev else (3 * mu + d * c * (2 ** a - 2)) / 2 ** a
                        lam = lam * (-3 if rev else 3) / 2 ** a
                    if not (0 < mu < 2 * d * c and lam < 0):
                        raise AssertionError('0 < mu < 2 * d * c and lam < 0')
                    if not Ws[(i + 1) % k] == mu + lam * Ws[i]:
                        raise AssertionError('Ws[(i + 1) % k] == mu + lam * Ws[i]')
                    if Ws[i] > 0 and Ws[(i + 1) % k] > 0:
                        pp += 1
                        if not Ws[(i + 1) % k] < mu:
                            raise AssertionError('Ws[(i + 1) % k] < mu')
                if not (pp and d > 1):
                    raise AssertionError('pp and d > 1')
                tested += 1
    if not 6 * F(3, 2) < 2 ** 3 + 2:
        raise AssertionError('6 * F(3, 2) < 2 ** 3 + 2')
    if not 2 * F(3, 4) ** 3 < 1:
        raise AssertionError('2 * F(3, 4) ** 3 < 1')
    print(json.dumps(dict(one_run_words=tested)))
if __name__ == '__main__':
    controls()
    mixed_motifs()
    noninteger_motif()
    negative_mu()
    one_run_blocks()
