"""Rational local shadows, native zero returns, and whole reset endpoints."""
from checks import require as evidence_check

def main():
    import sys, json, itertools, math, contextlib
    from fractions import Fraction as F
    from pathlib import Path
    BASE = Path(__file__).resolve().parent
    import fixtures as f
    p, q, R = (243, 128, 115)
    mu = F(q, p)

    def crt(a, m, b, n):
        evidence_check(math.gcd(m, n) == 1, 'math.gcd(m, n) == 1')
        return (a + m * ((b - a) * pow(m, -1, n) % n)) % (m * n)

    def native_past(past):
        v = len(past)
        mod = p ** v
        dep = sum((e * p ** (v - 1 - i) * q ** i for i, e in enumerate(past)))
        res = R * dep * pow(q ** v, -1, mod) % mod
        return crt(106, R, res, mod)

    def circle_width(points):
        points = sorted(set((x % 1 for x in points)))
        gaps = [b - a for a, b in zip(points, points[1:])] + [1 + points[0] - points[-1]]
        return 1 - max(gaps)
    out = {}
    rows = []
    for v in range(1, 7):
        after = [i % 2 for i in range(v - 1)]
        a0 = native_past([0] + after)
        a1 = native_past([1] + after)
        D = R * p ** v
        diff = F((a1 - a0) % D, D)
        evidence_check((diff * p).denominator == 1 and diff % 1 != 0, '(diff * p).denominator == 1 and diff % 1 != 0')
        for a in (1, 2, 17, 127, 242, 244, 1001):
            if math.gcd(a, D) != 1:
                continue
            delta = F(1, 8 * p * (a + 1))
            pts = [F(a * x, D) + a * t / D for x in (a0, a1) for t in (F(0), delta)]
            width = circle_width(pts)
            evidence_check(width > F(1, p), 'width > F(1, p)')
            rows.append(dict(v=v, numerator=a, source_residues=[a0, a1], width=str(width)))
    out['rational_pair_tests'] = len(rows)
    out['rational_examples'] = rows[:3] + rows[-2:]
    extra = []
    for m in (7, 11, 13, 17, 19, 29, 31):
        D = R * m
        pts = [F(106 + R * j, D) for j in range(m)]
        evidence_check(circle_width(pts) == F(m - 1, m) > F(1, p), 'circle_width(pts) == F(m - 1, m) > F(1, p)')
        extra.append(m)
    out['extra_denominators'] = extra
    evidence_check(F(1, R) > F(1, p), 'F(1, R) > F(1, p)')
    out['scope'] = 'whole p,q powers with reduced numerator prime to p; general prime powers require the valuation argument in shadow_repairs.md'
    count = 0
    steps = 0
    sample = []
    for m in range(1, 7):
        for gaps in itertools.product((1, 2, 3), repeat=m):
            if any((a == b == 1 for a, b in zip(gaps, gaps[1:]))):
                continue
            word = []
            for g in gaps:
                word.extend([0] + [1] * (g - 1))
            word.append(0)
            evidence_check(not any((word[i:i + 3] in ([0, 0, 0], [1, 1, 1]) for i in range(len(word) - 2))), 'not any((word[i:i + 3] in ([0, 0, 0], [1, 1, 1]) for i in range(len(word) - 2)))')
            ds = [9 - e for e in word]
            t0 = f.least_t0(ds)
            ts, got = f.chain(t0, len(word))
            evidence_check(got == ds and f.native_ok(t0, ds), 'got == ds and f.native_ok(t0, ds)')
            ys = [R * t - 9 for t in ts]
            where = [0]
            for g in gaps:
                where.append(where[-1] + g)
            ns = [ys[j] // q for j in where]
            evidence_check(all((ys[j] % q == 0 for j in where)), 'all((ys[j] % q == 0 for j in where))')
            for j, g in enumerate(gaps):
                dep = p ** (g - 1) - q ** (g - 1)
                evidence_check(q ** g * ns[j + 1] == p ** g * ns[j] + dep, 'q ** g * ns[j + 1] == p ** g * ns[j] + dep')
                steps += 1
            tau = [F(0)] * (len(word) + 1)
            for j in reversed(range(len(word))):
                tau[j] = F(R, p) * word[j] + mu * tau[j + 1]
            zz = [F(p, q) * tau[j] for j in where]
            evidence_check(all((0 <= z <= 1 for z in zz)), 'all((0 <= z <= 1 for z in zz))')
            for j, g in enumerate(gaps):
                evidence_check(zz[j] == 1 - mu ** (g - 1) + mu ** g * zz[j + 1], 'zz[j] == 1 - mu ** (g - 1) + mu ** g * zz[j + 1]')
            if gaps in ((1, 2), (2, 3), (3, 2, 3)):
                sample.append(dict(gaps=gaps, t0=t0, N=ns, z=list(map(str, zz))))
            count += 1
    out['return_words'] = count
    out['return_edges'] = steps
    out['return_examples'] = sample
    intervals = [(1 - mu ** (g - 1), 1 - mu ** (g - 1) + mu ** g) for g in (1, 2, 3)]
    evidence_check(intervals[0][1] > intervals[1][0] and intervals[1][1] > intervals[2][0], 'intervals[0][1] > intervals[1][0] and intervals[1][1] > intervals[2][0]')
    out['return_intervals'] = [list(map(str, x)) for x in intervals]
    general = []
    for s3 in range(1, 11):
        k = (s3 + 4) // 5
        after = [(k - i) % 2 for i in range(1, k)]
        for m0 in (1, 5, 23, 115):
            den = m0 * 3 ** s3
            for aa in (1, 2, 17):
                if math.gcd(aa, den) != 1:
                    continue
                L = 2
                while F(aa, den) * (1 - mu) ** 2 * mu ** L >= F(1, 10 * p):
                    L += 2
                NN = L + 4
                pts = []
                witnesses = []
                for first in (0, 1):
                    past = [first] + after
                    pr = native_past(past)
                    pm = R * p ** k
                    for pulse in (0, 1):
                        future = [j % 2 for j in range(NN)]
                        if pulse:
                            future[L:L + 2] = [1, 0]
                        whole = past + future
                        evidence_check(not any((whole[j:j + 3] in ([0, 0, 0], [1, 1, 1]) for j in range(len(whole) - 2))), 'not any((whole[j:j + 3] in ([0, 0, 0], [1, 1, 1]) for j in range(len(whole) - 2)))')
                        qm = q ** NN
                        dep = sum((e * p ** (NN - 1 - i) * q ** i for i, e in enumerate(future)))
                        fr = -R * dep * pow(p ** NN, -1, qm) % qm
                        center = crt(pr, pm, fr, qm) + pm * qm
                        initial = center
                        for e in reversed(past):
                            evidence_check((q * initial - R * e) % p == 0, '(q * initial - R * e) % p == 0')
                            initial = (q * initial - R * e) // p
                        evidence_check(initial > 0 and initial % R == 106, 'initial > 0 and initial % R == 106')
                        t0 = (initial + 9) // R
                        ds = [9 - e for e in past + future]
                        ts, got = f.chain(t0, len(ds))
                        evidence_check(got == ds and f.native_ok(t0, ds), 'got == ds and f.native_ok(t0, ds)')
                        evidence_check(R * ts[k] - 9 == center, 'R * ts[k] - 9 == center')
                        tau = mu / (1 + mu) + pulse * (1 - mu) ** 2 * mu ** L
                        pts.append(F(aa, den) * (center + tau))
                        witnesses.append(t0)
                width = circle_width(pts)
                evidence_check(width > F(1, p), 'width > F(1, p)')
                general.append(dict(s=s3, m=m0, a=aa, L=L, width=str(width), sources=witnesses))
    out['rational_finite_native_tests'] = len(general)
    out['rational_finite_native_run_cap'] = 2
    out['rational_finite_native_examples'] = general[:3] + general[-2:]
    out['scope'] = 'local shadow sets, with exact positive native finite realizers; no infinite ordinary source is constructed'
    I = 40
    d = [6 + j + j.bit_count() % 2 for j in range(I + 1)]
    S = [0]
    for dd in d:
        S.append(S[-1] + dd)
    T = [S[j] + j + d[j] - 6 for j in range(I + 1)]
    E = [0]
    for j in range(I):
        E.append(3 ** d[j] * E[-1] + 2 ** T[j])
    MM = -E[I] * pow(3 ** S[I], -1, 2 ** T[I]) % 2 ** T[I]
    evidence_check(MM > 0, 'MM > 0')
    rr = []
    for j in range(1, I + 1):
        terms = [2 ** T[k] * 3 ** (S[j] - S[k + 1]) for k in range(j)]
        evidence_check(sum(terms) == E[j], 'sum(terms) == E[j]')
        numerator = 3 ** S[j] * MM + E[j]
        evidence_check(numerator % 2 ** T[j] == 0, 'numerator % 2 ** T[j] == 0')
        Mi = numerator // 2 ** T[j]
        evidence_check(Mi > 0 and math.gcd(Mi, 6) == 1, 'Mi > 0 and math.gcd(Mi, 6) == 1')
        rr.append(dict(i=j, Mi=Mi, units=j))
    out['reset_full'] = dict(M=MM, S40=S[I], T40=T[I], M40_bits=rr[-1]['Mi'].bit_length(), endpoints=rr)
    evidence_check(2 * mu * mu - 3 * mu + 1 == -F(1495, 59049), '2 * mu * mu - 3 * mu + 1 == -F(1495, 59049)')
    evidence_check(F(1495, 59049) / (1 - mu) == F(13, 243), 'F(1495, 59049) / (1 - mu) == F(13, 243)')
    out['LR_noninterval_example'] = dict(C=[-2, 1], h0=2, h1=str(-F(473, 243)), tail_mass=str(F(13, 243)))
    return out
