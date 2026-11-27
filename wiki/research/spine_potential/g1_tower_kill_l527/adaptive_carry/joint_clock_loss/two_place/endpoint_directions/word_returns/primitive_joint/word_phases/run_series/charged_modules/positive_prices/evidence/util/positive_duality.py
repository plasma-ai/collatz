"""First test of positive-polynomial certificates against a rational witness.

q=2^K, rho odd. h minimizes a+b for a,b>0, a*rho+b=0 mod q.
t minimizes max(p,s) for p,s>0 odd, p=rho*s mod q.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
import json
from fractions import Fraction
HERE = Path(__file__).resolve().parent

def minima(q, rho):
    h, ab = (q, (1, q - rho))
    for a in range(1, h):
        b = -a * rho % q
        if b and a + b < h:
            h, ab = (a + b, (a, b))
    t, ps = (q - 1, (rho, 1))
    t = max(ps)
    for s in range(1, t + 1, 2):
        p = rho * s % q
        if max(p, s) < t:
            t, ps = (max(p, s), (p, s))
    require(0 < ab[0] and 0 < ab[1] and ((ab[0] * rho + ab[1]) % q == 0), 'positive_duality: 0 < ab[0] and 0 < ab[1] and ((ab[0] * rho + ab[1]) % q == 0)')
    require(ps[1] % 2 and ps[0] > 0 and ((ps[0] - rho * ps[1]) % q == 0), 'positive_duality: ps[1] % 2 and ps[0] > 0 and ((ps[0] - rho * ps[1]) % q == 0)')
    require(t * h >= q, 'positive_duality: t * h >= q')
    return (h, ab, t, ps)

def main():
    out = []
    for K in range(1, 12):
        q = 1 << K
        best = (Fraction(0), None)
        extra = (Fraction(0), None)
        for rho in range(1, q, 2):
            h, ab, t, ps = minima(q, rho)
            ratio = Fraction(h * t, q)
            if ratio > best[0]:
                best = (ratio, dict(rho=rho, h=h, ab=ab, t=t, ps=ps))
            additive = Fraction(t) - Fraction(q, h)
            if additive > extra[0]:
                extra = (additive, dict(rho=rho, h=h, ab=ab, t=t, ps=ps))
        row = dict(K=K, worst_ratio=str(best[0]), ratio_witness=best[1], worst_additive=str(extra[0]), additive_witness=extra[1])
        print(row, flush=True)
        out.append(row)
    (OUT / 'positive_duality.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
