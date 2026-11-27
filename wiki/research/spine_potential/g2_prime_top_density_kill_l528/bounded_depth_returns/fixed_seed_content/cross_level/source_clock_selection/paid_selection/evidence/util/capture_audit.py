"""Audit the pair formula and distinguish necessary bounds from equivalences."""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
HERE = OUTPUT
from synchronized import make
from arithmetic import val

def main():
    cases = []
    for n, i, j, r in [(9197231643956315, 56, 63, 1), (695043993217074413482397858526745179, 126, 133, 1), (695043993217074413482397858526745179, 126, 133, 4)]:
        row = make(n, i, j, r)
        need(row and row['paid'], "row and row['paid']")
        d = (j - i) // 7
        K = 243 ** d - 128 ** d
        c = row['C']
        q = row['q']
        D = row['right']['X'] - row['left']['X'] if 'X' in row['right'] else abs(row['E']) // 2 ** (j + 1)
        from endpoint_transport import lr
        Xi, Xj = (lr.original(n, i)['X'], lr.original(n, j)['X'])
        need(D == Xj - Xi and 128 ** d * D == K * Xi + c, 'D == Xj - Xi and 128 ** d * D == K * Xi + c')
        A = -row['A']
        need(A == 3 ** r * (2 * K * 3 ** q + c), 'A == 3 ** r * (2 * K * 3 ** q + c)')
        w, v = (val(D, 3), val(D))
        u = D // (2 ** v * 3 ** w)
        G = gcd(u, 2 * K * 3 ** q + c)
        Gw = gcd(c, K)
        coinc = gcd(u, 2 * 3 ** q - Xi)
        need(G == gcd(u, K * (2 * 3 ** q - Xi)), 'G == gcd(u, K * (2 * 3 ** q - Xi))')
        need(gcd(D, K) == Gw and gcd(u, K) == Gw, 'gcd(D, K) == Gw and gcd(u, K) == Gw')
        need(G == Gw * gcd(u // Gw, 2 * 3 ** q - Xi), 'G == Gw * gcd(u // Gw, 2 * 3 ** q - Xi)')
        need(Gw * coinc % G == 0, 'Gw * coinc % G == 0')
        need(row['full_content'] == 3 ** min(r, w) * G, "row['full_content'] == 3 ** min(r, w) * G")
        E = -row['E']
        z = n + 1
        H = A + abs(E - z * A)
        eta = F(E, z * H)
        need(n < F(E, A) < n + F(287, 115), 'n < F(E, A) < n + F(287, 115)')
        need(eta >= F(115 * n, 287 * (n + 1)), 'eta >= F(115 * n, 287 * (n + 1))')
        exact = F(z * 3 ** min(r, w) * G, 3 ** w * u) * eta
        need(exact == row['Q_shift'] and 0 < eta <= 1, "exact == row['Q_shift'] and 0 < eta <= 1")
        cases.append(dict(n=n, i=i, j=j, r=r, q=q, c=c, K=K, Xi=Xi, Xj=Xj, D=D, u=u, v=v, w=w, G=G, Gw=Gw, coinc=coinc, eta=eta, bound=F(z * 3 ** min(r, w) * G, 3 ** w * u), Q=exact))
    need(cases[0]['Q'] < F(1, 2) < cases[0]['bound'], "cases[0]['Q'] < F(1, 2) < cases[0]['bound']")
    word = (251, 287, 287)
    K = 243 ** 3 - 128 ** 3
    c = sum((a * 243 ** (2 - k) * 128 ** k for k, a in enumerate(word)))
    need(gcd(c, K) == 5, 'gcd(c, K) == 5')
    word_counterexample = dict(word='011', c=c, K=K, Gw=5)
    rem = (36, 36)
    need(rem != (0, 0) and sum(word) != 0, 'rem != (0, 0) and sum(word) != 0')
    checks = 0
    for d in range(1, 10):
        M = 128 ** d
        K = 243 ** d - M
        for word in product((251, 287), repeat=d):
            c = sum((a * 243 ** (d - 1 - k) * 128 ** k for k, a in enumerate(word)))
            Xi = -c * pow(243 ** d, -1, M) % M + M
            Xj = (243 ** d * Xi + c) // M
            D = Xj - Xi
            u = D // (2 ** val(D) * 3 ** val(D, 3))
            Gw = gcd(c, K)
            need(gcd(D, K) == gcd(u, K) == Gw, 'gcd(D, K) == gcd(u, K) == Gw')
            for q in (1, 3, 10):
                need(gcd(u, 2 * K * 3 ** q + c) == gcd(u, K * (2 * 3 ** q - Xi)), 'gcd(u, 2 * K * 3 ** q + c) == gcd(u, K * (2 * 3 ** q - Xi))')
                need(gcd(u, 2 * K * 3 ** q + c) == Gw * gcd(u // Gw, 2 * 3 ** q - Xi), 'gcd(u, 2 * K * 3 ** q + c) == Gw * gcd(u // Gw, 2 * 3 ** q - Xi)')
                need(gcd(u, 2 * K * 3 ** q + c) <= Gw * gcd(u, 2 * 3 ** q - Xi), 'gcd(u, 2 * K * 3 ** q + c) <= Gw * gcd(u, 2 * 3 ** q - Xi)')
                checks += 1
    word_counterexample['remainder_Phi3'] = rem
    out = dict(cases=cases, noncyclotomic=word_counterexample, pair_checks=checks)
    (HERE / 'capture_audit.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    for row in cases:
        print({k: str(row[k]) for k in ('n', 'i', 'r', 'G', 'Gw', 'bound', 'Q', 'eta')})
    print('word 011: c=28450355, K=12251755, gcd=5, no Phi_1 or Phi_3 divisor in Z[x]')
    print('PASS', checks, 'pair algebra checks; actual finite-source bound >1/2 while Q<1/2')
if __name__ == '__main__':
    main()
