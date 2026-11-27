"""Two-sided valuations, sided real shadows and integer-linear convex-hull widths."""
from checks import require as evidence_check

def main():
    import random, json, sys
    from fractions import Fraction as F
    p, q, R = (243, 128, 115)

    def v(n, b):
        n = abs(n)
        c = 0
        while n % b == 0:
            n //= b
            c += 1
        return c

    def least_source(word):
        N = len(word)
        r = 0
        for k, e in enumerate(word):
            pass
        M = 2 ** (7 * N)
        inv = pow(p, -1, M)
        u = q * inv % M
        s = 0
        uj = 1
        for e in word:
            if e:
                s = (s + uj) % M
            uj = uj * u % M
        y = -R * inv * s % M
        while y % 115 != 106:
            y += M
        return y

    def orbit(y0, N):
        ys = [y0]
        ws = []
        for n in range(N):
            y = ys[-1]
            e = -y % q
            evidence_check(e in (0, 1), 'e in (0, 1)')
            ws.append(e)
            ys.append((p * y + R * e) // q)
            evidence_check((p * y + R * e) % q == 0, '(p * y + R * e) % q == 0')
        return (ys, ws)
    out = {}
    random.seed(20261028)
    checks = 0
    for trial in range(6):
        N = random.choice([180, 240, 300])
        word = [random.randint(0, 1) for _ in range(N)]
        y0 = least_source(word)
        ys, ws = orbit(y0, N)
        evidence_check(ws == word, 'ws == word')
        for i in range(N):
            for j in range(i + 1, N):
                L = 0
                while j + L < N and ws[i + L] == ws[j + L]:
                    L += 1
                if j + L < N:
                    evidence_check(v(ys[j] - ys[i], 2) == 7 * L, 'v(ys[j] - ys[i], 2) == 7 * L')
                    checks += 1
                S = 0
                while S < i and ws[i - 1 - S] == ws[j - 1 - S]:
                    S += 1
                if S < i:
                    evidence_check(v(ys[j] - ys[i], 3) == 5 * S, 'v(ys[j] - ys[i], 3) == 5 * S')
                    checks += 1
                evidence_check(ys[j] - ys[i] >= 2 ** (7 * min(L, N - j)) * 3 ** (5 * S), 'ys[j] - ys[i] >= 2 ** (7 * min(L, N - j)) * 3 ** (5 * S)')
        out.setdefault('tsv', []).append({'N': N, 'bits_y0': y0.bit_length()})
    out['tsv_checks'] = checks
    mu = F(q, p)
    c2 = 0
    for trial in range(2000):
        n = random.randint(1, 14)
        w = [random.randint(0, 1) for _ in range(n)]
        for tail in (0, 1):
            s = sum((F(w[j]) * mu ** j for j in range(1, n)), F(0))
            s += F(tail) * mu ** n / (1 - mu)
            e = (-w[0] * mu + (1 - mu) * s) / q
            if w[0] == 0:
                evidence_check(0 <= e <= F(1, p), '0 <= e <= F(1, p)')
            else:
                evidence_check(-F(1, p) <= e <= 0, '-F(1, p) <= e <= 0')
            c2 += 1
    out['window_checks'] = c2
    import itertools
    best = None
    c3 = 0
    for d in range(0, 4):
        for coeffs in itertools.product(range(-2, 3), repeat=d + 1):
            if coeffs[-1] == 0 or all((c == 0 for c in coeffs)):
                continue
            g = [0] * (d + 2)
            for i, c in enumerate(coeffs):
                g[i + 1] += c
                g[i] -= c
            h = []
            acc = F(0)
            for k in range(d + 2):
                acc = acc * mu + g[k]
                h.append(acc)
            l1 = sum((abs(x) for x in h[:-1])) + abs(h[-1]) / (1 - mu)
            c3 += 1
            if best is None or l1 < best[0]:
                best = (l1, coeffs)
    out['renorm_min_l1'] = [float(best[0]), best[1]]
    out['renorm_cases'] = c3
    evidence_check(best[0] == 2, 'minimum convex-hull norm is exactly two')
    y0 = 173654016
    out['fixture_y0_mod115'] = y0 % 115
    ys, ws = orbit(y0, 3)
    out['fixture_word'] = ws
    out['fixture_y'] = ys
    evidence_check(ws == [0, 0, 1], 'ws == [0, 0, 1]')
    y3 = ys[3]
    out['fixture_next_residue128'] = -y3 % q
    evidence_check(out['fixture_next_residue128'] not in (0, 1), "out['fixture_next_residue128'] not in (0, 1)")
    return out
