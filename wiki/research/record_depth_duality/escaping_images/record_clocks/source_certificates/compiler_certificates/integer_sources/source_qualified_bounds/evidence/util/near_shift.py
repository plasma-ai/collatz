"""Exact first tests of the finite near-shift carry exclusion."""
from .check_support import need, output_path
from fractions import Fraction as F
import json
from .carry_intervals import orbit, simplest

def main():
    checked = 0
    cases = {}
    sources = [7, 8, 55, 56, 63, 64, 71, 152, 1927, 3640, 9664, 63608, 198535]
    for G in sources:
        g, e = orbit(G)
        for A in sources:
            if A >= G:
                continue
            h, eta = orbit(A)
            for s in range(len(g)):
                for N in range(1, min(len(h), len(g) - s)):
                    low = F(h[N], g[s + N] + 1)
                    high = F(h[N] + 1, g[s + N])
                    if high >= 1 or low > high:
                        continue
                    theta0, _ = simplest(low, high)
                    for theta in {low, high, theta0, F(h[N], g[s + N])}:
                        need(all((-1 <= h[t] - theta * g[s + t] <= theta for t in range(N + 1))), 'all((-1 <= h[t] - theta * g[s + t] <= theta for t in range(N + 1)))')
                        for k in range(N):
                            lam = theta * F(9, 8) ** (s + k)
                            eps = abs(lam - 1)
                            if not 0 < eps * F(G + 1) < 1:
                                continue
                            M = N - k
                            b = h[k]
                            checked += 1
                            need(b in ((G, G + 1) if lam > 1 else (G - 1, G)), 'b in ((G, G + 1) if lam > 1 else (G - 1, G))')
                            if b == G:
                                need(all((h[k + t] == g[t] for t in range(M + 1))), 'all((h[k + t] == g[t] for t in range(M + 1)))')
                                if lam > 1:
                                    need((lam - 1) * F(9, 8) ** M * G <= 1, '(lam - 1) * F(9, 8) ** M * G <= 1')
                                else:
                                    need((1 - lam) * F(9, 8) ** M * G <= lam, '(1 - lam) * F(9, 8) ** M * G <= lam')
                                case = ('equal', lam > 1)
                            else:
                                upper = max(b, G)
                                need(upper % 8 ** M == 0, 'upper % 8 ** M == 0')
                                need(all((abs(h[k + t] - g[t]) == 1 for t in range(M + 1))), 'all((abs(h[k + t] - g[t]) == 1 for t in range(M + 1)))')
                                case = ('adjacent', lam > 1)
                            cases.setdefault(case, dict(G=G, A=A, s=s, N=N, k=k, theta=str(theta), lam=str(lam), aligned_source=b))
    need(checked > 0, 'checked > 0')
    need(set(cases) == {('equal', False), ('equal', True), ('adjacent', False), ('adjacent', True)}, "set(cases) == {('equal', False), ('equal', True), ('adjacent', False), ('adjacent', True)}")
    with open(output_path(__file__), 'w') as stream:
        json.dump(dict(checked=checked, cases=[dict(case=list(k), **v) for k, v in cases.items()]), stream, indent=2)
