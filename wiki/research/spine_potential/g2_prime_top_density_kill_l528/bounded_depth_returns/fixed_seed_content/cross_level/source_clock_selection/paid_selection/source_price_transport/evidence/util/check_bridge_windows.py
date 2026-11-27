"""Exact ATTACK checks: the bridge, conditioned windows and repetition clocks.
All constructions are finite-cylinder controls, never infinite ordinary sources.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from itertools import product
from math import gcd
PAIRS = [('GE_9_8', ('110', '101'), (9, 8, 5, 7, 2), (0, 0)), ('GE_bin', ('1110110', '1101110'), (243, 128, 251, 287, 36), (17, 79)), ('GE_2187_2048', ('11110111000', '11110110100'), (2187, 2048, 2363, 2491, 128), (0, 15))]

def affine(word):
    a, c, D = (1, 0, 1)
    for b in word:
        if b == '1':
            a, c = (3 * a, 3 * c + D)
        D *= 2
    return (a, c, D)

def trajectory(n, word):
    out = [n]
    for b in word:
        need(n % 2 == int(b), 'check_bridge_windows: n % 2 == int(b)')
        n = (3 * n + 1) // 2 if n % 2 else n // 2
        out.append(n)
    return out

def bridges():
    checks = 0
    for name, blocks, (p, q, c0, c1, Delta), coset in PAIRS:
        need(affine(blocks[0]) == (p, c0, q), 'check_bridge_windows: affine(blocks[0]) == (p, c0, q)')
        need(affine(blocks[1]) == (p, c1, q), 'check_bridge_windows: affine(blocks[1]) == (p, c1, q)')
        residue = []
        for b in blocks:
            a, c, D = affine(b)
            r = -c * pow(a, -1, D) % D
            trajectory(r, b)
            residue.append(r)
        for es in product(range(2), repeat=7):
            word = ''.join((blocks[e] for e in es)) + blocks[0]
            a, c, D = affine(word)
            n = -c * pow(a, -1, D) % D + D
            orbit = trajectory(n, word)
            xs = orbit[::len(blocks[0])]
            ss = []
            start = 1 if name == 'GE_bin' else 0
            for i in range(start, len(es)):
                W = (p - q) * xs[i] + c0
                need(W % Delta == 0, 'check_bridge_windows: W % Delta == 0')
                V = W // Delta
                need((V + es[i]) % q == 0, 'check_bridge_windows: (V + es[i]) % q == 0')
                s = (V + es[i]) // q
                need(s % (p - q) == coset[es[i]], 'check_bridge_windows: s % (p - q) == coset[es[i]]')
                need((Delta * (q * s - es[i]) - c0) % (p - q) == 0, 'check_bridge_windows: (Delta * (q * s - es[i]) - c0) % (p - q) == 0')
                need((Delta * (q * s - es[i]) - c0) // (p - q) == xs[i], 'check_bridge_windows: (Delta * (q * s - es[i]) - c0) // (p - q) == xs[i]')
                ss.append(s)
            for i in range(len(ss) - 1):
                need(q * ss[i + 1] - p * ss[i] == es[start + i + 1] - es[start + i], 'check_bridge_windows: q * ss[i + 1] - p * ss[i] == es[start + i + 1] - es[start + i]')
                checks += 1
            phi = F(1 if es[-1] == 0 else -1, 2 * p)
            phis = [phi]
            for i in range(len(es) - 2, start - 1, -1):
                phi = (es[i + 1] - es[i] + q * phi) / p
                need(0 < phi < F(1, p) if es[i] == 0 else -F(1, p) < phi < 0, 'check_bridge_windows: 0 < phi < F(1, p) if es[i] == 0 else -F(1, p) < phi < 0')
                phis.append(phi)
            phis.reverse()
            xi = ss[0] + phis[0]
            for i, (s, phi) in enumerate(zip(ss, phis)):
                need(xi * F(p, q) ** i - s == phi, 'check_bridge_windows: xi * F(p, q) ** i - s == phi')
        print(name, 'residues', residue, 'cosets', coset, flush=True)
    print('bridge consecutive identities', checks, flush=True)

def past_data(p, q, d):
    P = p ** d
    out = set()
    for e in product(range(2), repeat=d + 1):
        K = sum(((e[j + 1] - e[j]) * p ** (d - 1 - j) * q ** j for j in range(d)))
        R = K * pow(q, -d, P) % P if d else 0
        out.add((R, e[-1]))
    return sorted(out)

def cover(data, p, d, m):
    D = p ** (d + 1)
    if m >= D:
        return F(1)
    segments = []
    for R, e in data:
        start = (p * m * R - e * m) % D
        end = start + m
        if end > D:
            segments.extend([(start, D), (0, end - D)])
        else:
            segments.append((start, end))
    segments.sort()
    merged = []
    for lo, hi in segments:
        if merged and lo <= merged[-1][1]:
            merged[-1][1] = max(hi, merged[-1][1])
        else:
            merged.append([lo, hi])
    gaps = [merged[0][0] + D - merged[-1][1]]
    gaps.extend((merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)))
    return F(D - max(gaps), D)

def covering_tests():
    for p, q, maxd in [(3, 2, 5), (9, 8, 4), (5, 4, 4), (15, 8, 3), (243, 128, 2)]:
        for d in range(1, maxd + 1):
            data = past_data(p, q, d)
            best = (F(1), 0)
            for m in range(1, p ** d):
                value = cover(data, p, d, m)
                need(value >= F(2, p), 'check_bridge_windows: value >= F(2, p)')
                best = min(best, (value, m))
            need(cover(data, p, d, q ** d) == F(2, p), 'check_bridge_windows: cover(data, p, d, q ** d) == F(2, p)')
            print('past cover', p, q, d, 'min', best, 'q^d', q ** d, flush=True)

def future_shift():
    count = 0
    for p, q in [(9, 8), (243, 128), (2187, 2048), (3, 2), (5, 4)]:
        for a in range(4):
            for b in range(4):
                if a + b == 0:
                    continue
                Pa, Qb = (p ** a, q ** b)
                for e in product(range(2), repeat=a + b + 1):
                    ks = [e[j + 1] - e[j] for j in range(a + b)]
                    Kp = sum((ks[j] * p ** (a - 1 - j) * q ** j for j in range(a)))
                    Kf = sum((ks[a + j] * p ** (b - 1 - j) * q ** j for j in range(b)))
                    rp = Kp * pow(q, -a, Pa) % Pa if a else 0
                    rf = -Kf * pow(p, -b, Qb) % Qb if b else 0
                    if a and b:
                        R = (rp * Qb * pow(Qb, -1, Pa) + rf * Pa * pow(Pa, -1, Qb)) % (Pa * Qb)
                    else:
                        R = rp if a else rf
                    Rend = (p ** b * R + Kf) // q ** b
                    need(q ** b * Rend == p ** b * R + Kf, 'check_bridge_windows: q ** b * Rend == p ** b * R + Kf')
                    Kall = sum((ks[j] * p ** (a + b - 1 - j) * q ** j for j in range(a + b)))
                    need(Rend % p ** (a + b) == Kall * pow(q, -(a + b), p ** (a + b)) % p ** (a + b), 'check_bridge_windows: Rend % p ** (a + b) == Kall * pow(q, -(a + b), p ** (a + b)) % p ** (a + b)')
                    for endpoint in (F(0), F(1 - 2 * e[-1], p)):
                        phin = F(Kf, p ** b) + F(q, p) ** b * endpoint
                        need(F(R + phin, Pa * Qb) == F(Rend + endpoint, p ** (a + b)), 'check_bridge_windows: F(R + phin, Pa * Qb) == F(Rend + endpoint, p ** (a + b))')
                    count += 1
    print('future shift checks', count, flush=True)

def repetitions():
    count = 0
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for a, b in [(0, 3), (1, 2), (2, 1), (3, 0), (3, 3)]:
            eblock = (0, 1, 1, 0, 1, 0, 0, 1)
            es = eblock * 4
            nsteps = len(es) - 1
            K = sum(((es[t + 1] - es[t]) * p ** (nsteps - 1 - t) * q ** t for t in range(nsteps)))
            s0 = -K * pow(p, -nsteps, q ** nsteps) % q ** nsteps + q ** nsteps
            ss = [s0]
            for t in range(nsteps):
                v = p * ss[-1] + es[t + 1] - es[t]
                need(v % q == 0, 'check_bridge_windows: v % q == 0')
                ss.append(v // q)
            i, j = (a, a + len(eblock))
            need(es[i - a:i + b + 1] == es[j - a:j + b + 1], 'check_bridge_windows: es[i - a:i + b + 1] == es[j - a:j + b + 1]')
            need((ss[j] - ss[i]) % (p ** a * q ** b) == 0, 'check_bridge_windows: (ss[j] - ss[i]) % (p ** a * q ** b) == 0')
            need(q ** a * (ss[j] - ss[i]) == p ** a * (ss[j - a] - ss[i - a]), 'check_bridge_windows: q ** a * (ss[j] - ss[i]) == p ** a * (ss[j - a] - ss[i - a])')
            need((ss[j - a] - ss[i - a]) % q ** (a + b) == 0, 'check_bridge_windows: (ss[j - a] - ss[i - a]) % q ** (a + b) == 0')
            count += 1
    print('two-sided repetition transport checks', count, flush=True)

def main():
    bridges()
    future_shift()
    covering_tests()
    repetitions()
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
