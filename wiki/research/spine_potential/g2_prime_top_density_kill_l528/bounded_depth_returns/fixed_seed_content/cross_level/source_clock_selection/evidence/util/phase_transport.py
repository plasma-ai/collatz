"""Exact finite checks for phase transport; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
from fractions import Fraction as F
import json
import sys
from arithmetic import clear

def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def phase(D):
    M, word = clear(D)
    mm = M
    length = odds = 0
    while mm != 1 and length < 10000:
        odds += mm % 2
        mm = step(mm)
        length += 1
    need(mm == 1, 'mm == 1')
    return (len(word) + length - 2 * odds, M, len(word))

def replay(n, N):
    need(n % 2, 'n % 2')
    X, Y, a = ((3 * n + 1) // 2, (n - 1) // 2, 1)
    rows = []
    for t in range(N):
        D = F(Y) - F(X, 3 ** a) if a >= 0 else F(Y - 3 ** (-a) * X)
        ex, ey = (X % 2, Y % 2)
        ap = a + ex - ey
        Xp, Yp = (step(X), step(Y))
        Dp = F(Yp) - F(Xp, 3 ** ap) if ap >= 0 else F(Yp - 3 ** (-ap) * Xp)
        predicted = {(0, 0): D / 2, (0, 1): (3 * D + 1) / 2, (1, 0): D / 2 - F(1, 2 * 3 ** (a + 1)) if a >= -1 else D / 2 - F(3 ** (-a - 1), 2), (1, 1): (3 * D + 1 - (F(1, 3 ** a) if a >= 0 else F(3 ** (-a)))) / 2}[ex, ey]
        need(Dp == predicted, 'Dp == predicted')
        if a > 0 and D > 0 and (ap >= 0):
            need(D.denominator == 3 ** a and Dp > 0, 'D.denominator == 3 ** a and Dp > 0')
            kap, M, k = phase(D)
            kapp, Mp, kp = phase(Dp)
            if ex == 0:
                need(kapp == kap - 1 and M == Mp and (kp == k - 1), 'kapp == kap - 1 and M == Mp and (kp == k - 1)')
            rows.append(dict(t=t, X=X, Y=Y, a=a, D=str(D), ex=ex, ey=ey, ap=ap, Dp=str(Dp), k=k, M=M, kappa=kap, next_kappa=kapp, phase_increment=1 + kapp - kap))
        X, Y, a = (Xp, Yp, ap)
    return dict(n=n, N=N, rows=rows)

def main():
    G = json.loads((TMP / 'gebin.json').read_text())
    sources = [(61355, 30), (69025, 30)] + [(r['z'] - 1, 7 * r['k'] - 1) for r in G['rows']]
    result = [replay(n, N) for n, N in sources]
    allrows = [row for r in result for row in r['rows']]
    need(allrows, 'allrows')
    summary = dict(sources=len(sources), transitions=len(allrows), even_X=sum((r['ex'] == 0 for r in allrows)), min_increment=min((r['phase_increment'] for r in allrows)), max_increment=max((r['phase_increment'] for r in allrows)), negative_witness=next((r for r in allrows if r['phase_increment'] < 0)), large_witness=max(allrows, key=lambda r: r['phase_increment']))
    (TMP / 'phase_transport.json').write_text(json.dumps(dict(summary=summary, data=result), indent=2) + '\n')
    print(json.dumps(summary, indent=2))
    print('PASS: adjacent identities, literal clearings and unchanged phases on even X')
