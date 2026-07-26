#!/usr/bin/env python3
"""V14 original attack legs for L164 (level-4 barrier bracket).

Fully independent re-verification of all four pinned certificates,
implemented fresh from the PROOF's stated semantics (not from
evidence/main.py), plus tightness probes the evidence skips:

F1: floor certificates both signs -- own window-flow DP, band
    geometry, T_a >= r c_a, r <= Bhi, r^500 >= Bhi^321, and gamma
    321/500 in lowest terms on the 1/10000 grid.
F2: raw floor slack: the exact minimum of T_a/c_a over the support
    (how much better than r the flow actually returns).
C1: ceiling certificates both signs -- own S^T v <= lam v entrywise
    check, sigma well-formed on exactly the 27 available classes,
    acyclicity of the available-to-available odd edges by DFS,
    lam < 1 < 3/2, cap root_size >= C0/(1-lam)^2 >= C0 with exact
    Fractions, decimal bound tight at 8405/8406.
C2: raw Perron tightness: exact max_a (S^T v)[a]/v[a] vs lam.
M:  mirror relation between the signs, checked independently.
B:  the two bracket one-shots as raw bigint comparisons.

Exit 0 iff no attack lands.
"""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
LAM = Fraction(44769, 50000)
GAMMA = Fraction(321, 500)


def frac(v):
    if isinstance(v, list):
        return Fraction(v[0], v[1])
    if isinstance(v, str) and '/' in v:
        n, d = v.split('/')
        return Fraction(int(n), int(d))
    return Fraction(v)


def lifts(a, eps):
    return [b for b in range(81) if (3 * b - 2 * a + eps) % 81 == 0]


def check(ok, flag, msg):
    print(f'[{"ok" if flag else "ATTACK LANDS"}] {msg}')
    return ok and flag


def verify_floor(cert, eps, ok):
    D = cert['D']
    blo, bhi = frac(cert['blo']), frac(cert['bhi'])
    retire = {tuple(cell) for cell in cert['retire']}
    c = cert['c']
    r = frac(cert['r'])
    ok = check(ok, blo == Fraction(2 ** 65, 3 ** 18)
               and bhi == Fraction(2 ** 66, 3 ** 18) and D == 78
               and len(retire) == 28
               and all(1 <= e + o <= D
                       and blo <= Fraction(2 ** (e + o), 3 ** o) <= bhi
                       for (e, o) in retire),
               f'floor eps={eps:+d}: band/geometry as stated')
    ok = check(ok, all(w >= 0 for w in c) and len(c) == 81
               and all(c[a] > 0 for a in range(81) if a % 3),
               f'floor eps={eps:+d}: weights shape')
    L = [lifts(a, eps) for a in range(81)]
    phi = {(0, 0): list(c)}
    T = [0] * 81
    for depth in range(1, D + 1):
        for e in range(depth + 1):
            o = depth - e
            cur = []
            for a in range(81):
                v = phi[(e - 1, o)][(2 * a) % 81] if e > 0 else 0
                if o > 0 and L[a]:
                    v += min(phi[(e, o - 1)][b] for b in L[a])
                cur.append(v)
            if (e, o) in retire:
                for a in range(81):
                    T[a] += cur[a]
                phi[(e, o)] = [0] * 81
            else:
                phi[(e, o)] = cur
    ok = check(ok, all(T[a] >= r * c[a] for a in range(81) if c[a] > 0)
               and r > 1 and r <= bhi,
               f'floor eps={eps:+d}: own flow DP returns T >= r c, 1 < r <= Bhi')
    slack = min(Fraction(T[a], c[a]) for a in range(81) if c[a] > 0)
    ok = check(ok, slack >= r,
               f'floor eps={eps:+d}: raw min T/c = r*(1+{float(slack / r - 1):.2e}) '
               f'(slack over pinned r)')
    ok = check(ok, r ** 500 >= bhi ** 321
               and gcd(321, 500) == 1 and 10000 % 500 == 0,
               f'floor eps={eps:+d}: r^500 >= Bhi^321; gamma lowest terms on grid')
    return ok


def verify_ceiling(cert, eps, ok):
    sigma = {int(k): w for k, w in cert['schedule'].items()}
    assert cert['v_den'] == 1
    v = cert['v_num']
    lam = frac(cert['lam_clean'])
    lam_raw = frac(cert['lam_raw'])
    root_class, root_size = cert['root_class'], cert['root_size']
    L = [lifts(a, eps) for a in range(81)]
    avail = [a for a in range(81) if L[a]]
    ok = check(ok, sorted(sigma) == avail
               and all(sigma[a] in L[a] for a in avail),
               f'ceil eps={eps:+d}: sigma on exactly the 27 available classes, '
               f'each a lift')
    ok = check(ok, lam == LAM and lam < 1 and all(w > 0 for w in v)
               and len(v) == 81,
               f'ceil eps={eps:+d}: lam = 44769/50000 < 1, v > 0')
    half = [(41 * a) % 81 for a in range(81)]
    preds = {a: [ap for ap in avail if sigma[ap] == a] for a in range(81)}
    stv = [Fraction(1, 2) * v[half[a]]
           + Fraction(3, 2) * sum(v[ap] for ap in preds[a])
           for a in range(81)]
    ok = check(ok, all(stv[a] <= lam * v[a] for a in range(81)),
               f'ceil eps={eps:+d}: own S^T v <= lam v entrywise')
    raw = max(stv[a] / v[a] for a in range(81))
    ok = check(ok, raw <= lam and raw == lam_raw,
               f'ceil eps={eps:+d}: own raw Perron ratio == pinned lam_raw, '
               f'= lam*(1-{float(1 - raw / lam):.2e})')
    # acyclicity of available->available odd edges by DFS
    color = {}

    def acyclic(a):
        color[a] = 1
        b = sigma[a]
        good = True
        if b in sigma:              # edge into another available class
            if color.get(b) == 1:
                good = False
            elif b not in color:
                good = acyclic(b)
        color[a] = 2
        return good

    ok = check(ok, all(acyclic(a) for a in avail if a not in color),
               f'ceil eps={eps:+d}: available-to-available steering acyclic')
    C0 = Fraction(sum(v), v[root_class])
    ok = check(ok, root_size >= C0 / (1 - lam) ** 2 and root_size >= C0,
               f'ceil eps={eps:+d}: cap root_size={root_size} >= C0/(1-lam)^2 '
               f'= {float(C0 / (1 - lam) ** 2):.1f}')
    return ok


def main():
    ok = True
    fm = json.load(open(ASSETS / 'k4_window_floor_m1.json'))
    fp = json.load(open(ASSETS / 'k4_window_floor_p1.json'))
    cm = json.load(open(ASSETS / 'k4_m1_steer.json'))
    cp = json.load(open(ASSETS / 'k4_p1_steer.json'))
    ok = verify_floor(fm, -1, ok)
    ok = verify_floor(fp, +1, ok)
    ok = verify_ceiling(cm, -1, ok)
    ok = verify_ceiling(cp, +1, ok)

    # M: mirror relation, independent
    sm = {int(k): w for k, w in cm['schedule'].items()}
    sp = {int(k): w for k, w in cp['schedule'].items()}
    ok = check(ok, all(sp[a] == (-sm[(-a) % 81]) % 81 for a in sp)
               and all(cp['v_num'][a] == cm['v_num'][(-a) % 81]
                       for a in range(81)),
               'mirror: sigma_+1(a) = -sigma_-1(-a), v_+1(a) = v_-1(-a)')
    # B: bracket one-shots, raw bigints
    ok = check(ok, 2 ** 321 * 125 ** 500 > 191 ** 500,
               'strict rise: 2^321 * 125^500 > 191^500')
    ok = check(ok, 50000 ** 500 < 44769 ** 500 * 2 ** 179,
               'bracket order: 50000^500 < 44769^500 * 2^179')
    ok = check(ok, (2 * 44769) ** 10000 < 50000 ** 10000 * 2 ** 8406
               and (2 * 44769) ** 10000 >= 50000 ** 10000 * 2 ** 8405,
               'decimal bound tight: 1 + log2(lam) in [0.8405, 0.8406)')

    print('NO ATTACK LANDED' if ok else 'ATTACK LANDED -- SEE ABOVE')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
