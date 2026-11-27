"""Exact free-endpoint norm and sharp guarded saturation at a fixed integer.

The controls use actual orbit prefixes; no formal extension supplies M.
"""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
from math import gcd, lcm
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from slack import DB, J, cs
from prefix_audit import orbit

def lift(S, z):
    D = S['N'] - 1
    alpha = 1 + F(S['f'].get(0, 0))
    beta = 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in S['f'].items() if j <= D))
    a, b = z
    x0 = (F(b) - alpha * a) / (beta - alpha)
    xD = (beta * a - b) / (beta - alpha)
    p0 = x0 / 3 ** D
    pD = xD / 2 ** D
    require(x0 + xD == a and beta * x0 + alpha * xD == b, 'x0 + xD == a and beta * x0 + alpha * xD == b')
    L = lcm(p0.denominator, pD.denominator)
    require(gcd(L * a, L * b) == L, 'gcd(L * a, L * b) == L')
    return dict(coeff0=str(p0), coeffD=str(pD), full_content=str(L), degree=D, cost=str(abs(x0) + abs(xD)))

def run(M, N):
    prefix = orbit(M)
    w = prefix + [1, 0] * 1000
    S = DB.setup(w, N)
    require(S and S['H'] <= len(prefix), "S and S['H'] <= len(prefix)")
    H = S['H']
    Q = 1 << H
    require(S['rho'] == M < Q, "S['rho'] == M < Q")
    D = N - 1
    alpha = 1 + F(S['f'].get(0, 0))
    beta = 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in S['f'].items() if j <= D))
    lo, hi = (F(Q, M + beta), F(Q, M + alpha))
    require(hi - lo >= 12, 'hi - lo >= 12')
    a0 = -(-lo.numerator // lo.denominator)
    a0 += (3 - a0) % 6
    pairs = [(a, Q - M * a) for a in (a0, a0 + 6)]
    require(cs.combine.det(*pairs) != 0, 'cs.combine.det(*pairs) != 0')
    rec = []
    for a, b in pairs:
        require(lo <= a <= hi and a > 0 and (b > 0), 'lo <= a <= hi and a > 0 and (b > 0)')
        require(a % 6 == 3 and b % 3 and (gcd(a, b) == 1), 'a % 6 == 3 and b % 3 and (gcd(a, b) == 1)')
        require(a * M + b == Q, 'a * M + b == Q')
        r = lift(S, (a, b))
        require(F(r['cost']) == a, "F(r['cost']) == a")
        rec.append(dict(image=[str(a), str(b)], **r))
    gain = F(Q, max((a for a, b in pairs)))
    ceiling = M + beta
    lower = F(Q, lo + 12)
    require(lower <= gain <= ceiling, 'lower <= gain <= ceiling')
    print('M', M, 'N', N, 'H', H, 'gain', float(gain), 'ceiling', float(ceiling), 'relative deficit', float(1 - gain / ceiling), flush=True)
    return dict(M=M, N=N, H=H, alpha=str(alpha), beta=str(beta), gain=str(gain), exact_ceiling=str(ceiling), certified_lower=str(lower), pairs=rec)

def root_and_multiplier_controls():
    data = []
    r = [1, 4, 6, 4, 1]
    den = sum(r)
    s = len(r) - 1
    for a, eta, M in ((3, 1, 7), (3, -1, 5), (5, 1, 1)):
        theta = F(2, a)
        p = [F(1, a)]
        b = [F(-eta * (a - 2) * M - 1, a)]
        D0 = 1
        q = [F(r[j] * a ** j, den * a ** s * 2 ** j) for j in range(s + 1)]
        require(sum((q[j] * theta ** j for j in range(s + 1))) == F(1, a ** s), 'sum((q[j] * theta ** j for j in range(s + 1))) == F(1, a ** s)')
        image = (F(a) * p[0], F(a) * (p[0] + b[0]))
        original = (eta * (a - 2) * image[0], image[1])
        require(original[0] * M + original[1] == 0, 'original[0] * M + original[1] == 0')
        newP = [p[0] * t for t in q]
        newB = [b[0] * t for t in q]
        newimage = (a ** (D0 + s) * sum((newP[j] * theta ** j for j in range(s + 1))), a ** (D0 + s) * sum(((newP[j] + newB[j]) * theta ** j for j in range(s + 1))))
        require(newimage == image, 'newimage == image')
        L = lcm(*(v.denominator for v in newP + newB))
        physical = (L * original[0], L * original[1])
        require(all((v.denominator == 1 for v in physical)), 'all((v.denominator == 1 for v in physical))')
        g = gcd(*(int(v) for v in physical))
        primitive = tuple((int(v) // g for v in physical))
        require(primitive[0] * M + primitive[1] == 0, 'primitive[0] * M + primitive[1] == 0')
        if (a, eta, M) == (3, 1, 7):
            require(tuple((F(9, 4096) * v for v in original)) == (F(9, 4096), F(-63, 4096)), 'tuple((F(9, 4096) * v for v in original)) == (F(9, 4096), F(-63, 4096))')
        data.append(dict(multiplier=a, eta=eta, M=M, image=[str(t) for t in original], primitive=list(primitive), root_preserved=True))
    return data
if __name__ == '__main__':
    out = dict(saturation=[run(27, 40), run(16063, 80)], controls=root_and_multiplier_controls())
    (HERE / 'endpoint.json').write_text(json.dumps(out, indent=2) + '\n')
