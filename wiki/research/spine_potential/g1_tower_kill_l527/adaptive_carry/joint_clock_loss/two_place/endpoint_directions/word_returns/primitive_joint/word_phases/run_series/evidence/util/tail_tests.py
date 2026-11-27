"""Exact two-tail and period-decimated Padé tests; no unproved tail stability."""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import json, math, sys, time
from hankel_pade import coeffs, nullvec, schedules, v2int, v2frac

def primitive(vec):
    D = math.lcm(*(x.denominator for x in vec))
    b = [int(D * x) for x in vec]
    g = math.gcd(*b)
    return [x // g for x in b]

def certificate(c, sig, S, K, beta, m, known_cancel=()):
    if beta is None:
        return {'singular': True}
    for L in known_cancel:
        require(sum((b * c[k + L] for k, b in zip(K, beta))) == 0, 'tail_tests: sum((b * c[k + L] for k, b in zip(K, beta))) == 0')
    B = sum(beta)
    A = sum((b * S[k + m] for k, b in zip(K, beta)))
    D = A.denominator
    Ai = int(A * D)
    Bi = B * D
    g = math.gcd(Ai, Bi)
    if g == 0:
        return {'zero_form': True}
    A1 = Ai // g
    B1 = Bi // g
    H = max(abs(A1), abs(B1))
    partial = F(0)
    for L in range(m + 1, len(c) - max(K) - 1):
        partial += sum((b * c[k + L] for k, b in zip(K, beta)))
        tail_bound = min((v2int(b) + k + L + 1 + sig[k + L + 1] for k, b in zip(K, beta) if b))
        if partial and v2frac(partial) < tail_bound:
            v = v2frac(partial) - v2int(g)
            floor_mu = v - H.bit_length()
            require(H << max(0, floor_mu) < 1 << v if floor_mu >= 0 else True, 'tail_tests: H << max(0, floor_mu) < 1 << v if floor_mu >= 0 else True')
            return {'mu': round(v - math.log2(H), 3), 'floor_mu': floor_mu, 'v2_form': v, 'height_bits': H.bit_length(), 'beta_bits': max((abs(b) for b in beta)).bit_length(), 'certified_through_index': max(K) + L + 1, 'tail_bound': tail_bound - v2int(g), 'A': str(A1), 'B': str(B1)}
    return {'uncertified': True}

def prep(runs):
    c, sig = coeffs(runs)
    S = []
    t = F(0)
    for x in c:
        t += x
        S.append(t)
    return (c, sig, S)

def null_from_rows(c, K, rows):
    return nullvec([[c[k + L] for k in K] for L in rows])

def sparse_period_beta(c, period, Ddepth, m, n):
    q = F(2, 3) ** (period * Ddepth)
    roots = [c[period + L] / c[L] for L in range(m + 1, m + n + 1)]
    P = [F(1)]
    for z in roots:
        Q = [F(0)] * (len(P) + 1)
        for k, v in enumerate(P):
            Q[k] -= z * v
            Q[k + 1] += v
        P = Q
    return primitive([v * q ** (-k * (k - 1) // 2) for k, v in enumerate(P)])

def main():
    out = {'shifted': [], 'periodic': []}
    sch = {k: v[:200] for k, v in schedules(T=600).items()}
    for name in ('AP slope 1', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        c, sig, S = prep(sch[name])
        for n in (4, 6, 8, 10, 12):
            m = 3 * n // 5
            K = list(range(n + 1))
            r = n // 2
            for gap in (0, 1, 3):
                rows = list(range(m + 1, m + r + 1)) + list(range(m + r + gap + 1, m + n + gap + 1))
                beta = null_from_rows(c, K, rows)
                for at in sorted(set((m, m + r + gap))):
                    ans = certificate(c, sig, S, K, beta, at, rows)
                    out['shifted'].append({'schedule': name, 'n': n, 'm': m, 'gap': gap, 'at': at, **ans})
            vals = [(x['gap'], x['at'], x.get('mu')) for x in out['shifted'] if x['schedule'] == name and x['n'] == n]
            print('shifted', name, n, vals, flush=True)
    for period, Ddepth, name in ((1, 1, 'AP slope 1'), (2, 3, 'Sturmian slope 3/2')):
        c, sig, S = prep(sch[name])
        for n in (4, 6, 8, 10, 12, 16, 20, 24):
            for rat in (F(0), F(3, 5), F(1), F(3, 2), F(2)):
                m = int(rat * n)
                K = [period * k for k in range(n + 1)]
                beta = sparse_period_beta(c, period, Ddepth, m, n)
                ans = certificate(c, sig, S, K, beta, m, range(m + 1, m + n + 1))
                out['periodic'].append({'schedule': name, 'n': n, 'm': m, 'ratio': str(rat), **ans})
            vals = [(x['m'], x.get('mu')) for x in out['periodic'] if x['schedule'] == name and x['n'] == n]
            print('periodic', name, n, vals, flush=True)
    (OUT / 'tail_tests.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
