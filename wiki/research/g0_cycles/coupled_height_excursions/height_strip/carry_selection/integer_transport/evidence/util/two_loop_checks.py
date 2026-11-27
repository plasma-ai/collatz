"""Elementary identities and finite remainder for L2693.

The infinite tail consumes Rhin's published all-height inequality. This
checker verifies its elementary application, not the source proof.
"""

import json
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path

from .model import profile, rho


def affine(word):
    return Q(3**len(word), 2**sum(word)), Q(rho(word), 2**sum(word))


def word(data, n, m, component):
    blocks = (data['prefix'] + data['expand'] * n + data['mid']
              + data['contract'] * m + data['suffix'])
    return [z[component] for z in blocks]


def check_two_loops(need):
    path = Path(__file__).resolve().parents[1] / 'assets/two_loop_returns.json'
    data = json.loads(path.read_text())
    starts = dict(prefix=(3, 1), expand=(-3, -35), mid=(-3, -35),
                  contract=(3, -5), suffix=(3, -5))
    ends = dict(prefix=(-3, -35), expand=(-3, -35), mid=(3, -5),
                contract=(3, -5), suffix=(-3, -1))
    for name, start in starts.items():
        h, u = start
        for (hn, un), alpha, e, v in data[name]:
            need(hn == h + v - e and alpha == e - max(-hn, 0) + max(-h, 0),
                 'family physical and normalized edge exponents')
            need(2**alpha * un == 3 * u + 2**max(-h, 0) - 2**max(h, 0),
                 'family signed integer U edge')
            need(max(abs(h), abs(hn)) <= 3 and min(alpha, e, v) >= 1,
                 'family legal height-three edge')
            need(un < 0, 'only the first edge crosses the U sign')
            h, u = hn, un
        need((h, u) == ends[name], 'family block endpoint')
    need([z[2] for z in data['expand']] == [z[3] for z in data['expand']] == [1, 2],
         'expanding common physical loop')
    need([z[2] for z in data['contract']] == [z[3] for z in data['contract']] == [1, 3],
         'contracting common physical loop')
    need(affine([1, 2]) == (Q(9, 8), Q(5, 8)), 'expanding loop centered at minus five')
    need(affine([1, 3]) == (Q(9, 16), Q(5, 16)), 'contracting loop centered at five sevenths')

    pre, mid, post = ([z[3] for z in data[key]] for key in ('prefix', 'mid', 'suffix'))
    a, b = affine(pre)
    c, d = affine(mid)
    e, f = affine(post)
    L = e * c * (b + 5) * 2**37
    K = e * (d - 5 * c - Q(5, 7)) * 2**37
    J = (Q(5, 7) * e + f - 1) * 2**37
    need(e * c * a == Q(3**23, 2**37), 'base half slope')
    need([7 * z for z in (L, K, J)] == [1044006455709, -647202078720, 188978561024],
         'three exact return coefficients')
    lam = L / 3**23
    V, W = 2**40 * lam + J, K
    T = lcm(lam.denominator, V.denominator, W.denominator)
    A, B, shift = 1568876376064, 82004003505, 5893447
    need(T == 3720087 and T * lam == shift and T * V == 2**22 * A
         and T * W == -2**22 * B, 'symbolic elimination coefficients')

    for row in data['examples']:
        n, m = row['n'], row['m']
        first, second = word(data, n, m, 2), word(data, n, m, 3)
        p = profile(first + second)
        t, a = 23 + 2 * n + 2 * m, 40 + 3 * n + 4 * m
        need((p['t'], p['a']) == (t, a) and a < 2 * t, 'family totals')
        need(m == 0 or 2**(a - 4) <= 3**(t - 2), 'least contraction count for retained n')
        if n == 64:
            need(m == 9 and min(p['x']) > 9, 'large one-crossing size control')
        need(sum(first) == a + 3 and sum(second) == a - 3, 'twisted physical totals')
        need(all(u.denominator == 1 for u in p['U']) and p['U'][0] == 1
             and p['U'][t] == -1, 'entire ordinary U and antiperiodic seam')
        need(max(p['H']) == 3 and len(set(p['H'])) > 1, 'changing height-three strip')
        need(sum(p['U'][i] * p['U'][i + 1] < 0 for i in range(t)) == 1,
             'one U sign crossing per half')
        w = first + second
        need(all(w != w[j:] + w[:j] for j in range(1, 2 * t) if 2 * t % j == 0),
             'primitive family witness')
        circuits = sum(z > 1 and w[i - 1] == 1 for i, z in enumerate(w))
        need(circuits == 11 + 2 * n + 2 * m, 'exact circuit count')
        Y, D = p['x'][t], p['D']
        E = A * 16**m - B * 9**m
        need(D * (T * Y + shift) == 2**(3 * n + 22) * E, 'closed return elimination')
        need(gcd(D, T) == 1 and Y.denominator > 1 and E % D != 0, 'ordinary closure fails')
        X, Y = 8 * row['ordinary_local_seed'] + 1, row['ordinary_local_seed']
        blocks = data['prefix'] + data['expand'] * n + data['mid'] + data['contract'] * m + data['suffix']
        for (h, u), _, e, v in blocks:
            need((3 * X + 1) % 2**e == 0 and (3 * Y + 1) % 2**v == 0,
                 'ordinary paired local transition')
            X, Y = (3 * X + 1) // 2**e, (3 * Y + 1) // 2**v
            need(X > 0 and Y > 0 and X % 2 == Y % 2 == 1, 'positive ordinary local phases')
            need(2**max(-h, 0) * X - 2**max(h, 0) * Y == u, 'ordinary local U matches grammar')
        need(X != row['ordinary_local_seed'], 'ordinary local cylinder does not close')

    # All n=0: D<E<2D, using 0<(9/16)^m<=1.
    need(A - 2**40 > 0 and 3**23 - B > 0, 'E minus D positive')
    need(2**41 - A > 2 * 3**23 - B > 0, 'two D minus E positive')
    # n>=1, divisibility would force Lambda<3/8^n and a<4n+29.
    need(A < 3 * 2**39 and 3**5 < 2**8, 'elementary logarithm bounds')
    need(3**10 * 189**133 < 8**400, 'Rhin tail base at n=40')
    need(193**133 < 8**10 * 189**133, 'Rhin tail ratio induction')
    need(all((2 - 5 * 2**n) % 7 for n in range(3)), 'D coprime to seven for all n')
    count = 0
    for n in range(1, 40):
        for m in range(7):
            t, a = 23 + 2 * n + 2 * m, 40 + 3 * n + 4 * m
            D, M = 2**a - 3**t, 2**a + 3**t
            E = A * 16**m - B * 9**m
            first, second = word(data, n, m, 2), word(data, n, m, 3)
            K0 = rho(second) - 2**(a - 3)
            need(rho(second + first) == M * K0, 'direct two-half affine composition')
            need(T * K0 + shift * D == 2**(3 * n + 22) * E,
                 'independent direct-word elimination in finite remainder')
            if D > 0:
                need(D > E, 'finite positive-conductor remainder excluded')
                count += 1
    need(count == 227, 'entire 273-pair remainder, 227 positive conductors')
