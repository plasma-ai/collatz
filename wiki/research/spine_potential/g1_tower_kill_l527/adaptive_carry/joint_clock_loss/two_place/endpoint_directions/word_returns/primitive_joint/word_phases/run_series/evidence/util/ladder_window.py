"""Check the explicit finite ladder-window certificate and its paid bound."""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import math, json, sys
from hankel_pade import coeffs, schedules, v2int, v2frac
from tail_tests import primitive, prep, certificate, sparse_period_beta

def beta_ladder(d, kappa, m, n):
    A = d + kappa * (m + n + 1)
    C = A + 1
    q = F(2, 3) ** kappa
    z = 2 * F(2, 3) ** (d + kappa)
    P = [F(1)]
    for j in range(m + 1, m + n + 1):
        Q = [F(0)] * (len(P) + 1)
        for k, v in enumerate(P):
            Q[k] += v
            Q[k + 1] -= v * q ** (-j)
        P = Q
    raw = [(1 << C * n) * v * z ** (-k) * q ** (-k * (k - 1) // 2) for k, v in enumerate(P)]
    require(all((x.denominator == 1 for x in raw)), 'ladder_window: all((x.denominator == 1 for x in raw))')
    beta = [int(x) for x in raw]
    require(all((v2int(b) == C * (n - k) for k, b in enumerate(beta))), 'ladder_window: all((v2int(b) == C * (n - k) for k, b in enumerate(beta)))')
    require(math.gcd(*beta) == 1, 'ladder_window: math.gcd(*beta) == 1')
    require(abs(beta[-1]) == 3 ** (n * A), 'ladder_window: abs(beta[-1]) == 3 ** (n * A)')
    require(sum(map(abs, beta)) <= (1 << n) * 3 ** (n * A), 'ladder_window: sum(map(abs, beta)) <= (1 << n) * 3 ** (n * A)')
    return (beta, A, C)

def main():
    out = []
    for d, kappa, n in ((3, 1, 6), (3, 1, 12), (20, 1, 12), (3, 2, 12), (100, 1, 20)):
        m = 3 * n // 5
        u = m + n
        beta, A0, C = beta_ladder(d, kappa, m, n)
        last = m + 2 * n + 1
        runs = [d + kappa * l for l in range(last + 1)] + [0] * 24
        c, sig, S = prep(runs)
        A = sum((b * S[k + m] for k, b in enumerate(beta)))
        B = sum(beta)
        D = 3 ** sig[m]
        require((A * D).denominator == 1 and A.denominator == D, 'ladder_window: (A * D).denominator == 1 and A.denominator == D')
        vals = [sum((b * c[k + L] for k, b in enumerate(beta))) for L in range(m + 1, u + 2)]
        require(vals[:-1] == [0] * n and vals[-1] != 0, 'ladder_window: vals[:-1] == [0] * n and vals[-1] != 0')
        v = C * n + (u + 1) + sig[u + 1]
        require(v2frac(vals[-1]) == v, 'ladder_window: v2frac(vals[-1]) == v')
        tail_bd = min((v2int(b) + k + u + 2 + sig[k + u + 2] for k, b in enumerate(beta)))
        require(tail_bd > v, 'ladder_window: tail_bd > v')
        hupper = math.log2(3) * (sig[m] + n * A0) + n
        H = max(abs(int(D * A)), abs(D * B))
        require(H <= (1 << n) * 3 ** (sig[m] + n * (d + kappa * (m + n + 1))), 'ladder_window: H <= (1 << n) * 3 ** (sig[m] + n * (d + kappa * (m + n + 1)))')
        ans = certificate(c, sig, S, list(range(n + 1)), beta, m, range(m + 1, u + 1))
        require(ans['v2_form'] == v and max(abs(int(ans['A'])), abs(int(ans['B']))) <= H,
                'ladder_window: primitive reduction keeps the exact binary valuation and lowers height')
        out.append({'d': d, 'kappa': kappa, 'n': n, 'm': m, 'last_index': last, 'v2_form_raw': v, 'height_upper': round(hupper, 6), 'margin_lower': round(v - hupper, 6), 'actual_margin': ans['mu'], 'tail_bound': tail_bd, 'continued_with_zero_runs': True})
    for n in range(1, 200):
        for d in (3, 4, 20, 100):
            for kappa in (1, 2, 5):
                m = 3 * n // 5
                u = m + n
                v = n * (d + 1 + kappa * (u + 1)) + u + 1 + (u + 2) * d + kappa * (u + 1) * (u + 2) // 2
                h = F(8, 5) * ((m + 1) * d + kappa * m * (m + 1) // 2 + n * (d + kappa * (u + 1))) + n
                lower = F(4 * kappa, 125) * n * n + F(d, 25) * n + (F(32 * kappa, 25) + F(8, 5)) * n + F(2 * d, 5)
                require(F(v) - h >= lower, 'ladder_window: F(v) - h >= lower')
    print(json.dumps(out, indent=1))
    (OUT / 'ladder_window.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
