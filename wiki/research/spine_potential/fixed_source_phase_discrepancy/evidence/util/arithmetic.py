"""Exact shifted identities, least residues and incoming-coefficient witnesses. The bounded collision search has only its declared finite scope."""

from .checks import need
from fractions import Fraction as F
import json
import math


def run():

    def step(x, a=3, c=1):
        return (a * x + c) // 2 if x & 1 else x // 2

    def state(m, h, a=3, c=1):
        x, p, b = (m, 1, 0)
        alive = True
        xs = [x]
        for u in range(h):
            if x & 1:
                p *= a
                b = a * b + c * 2**u
            x = step(x, a, c)
            xs.append(x)
            alive &= p >= 2 ** (u + 1)
            need(2 ** (u + 1) * x == p * m + b, '2 ** (u + 1) * x == p * m + b')
        return (x, p, b, alive, xs)

    def suffix_dip(x, p, u):
        for j in range(1, 1001):
            if x & 1:
                p *= 3
            x = step(x)
            if p < 2 ** (u + j):
                return u + j
        return None

    out = {}
    collision = None
    for k in range(2, 13):
        n = 2**k
        rows = [(m, m, 1, 0) for m in range(n + 1, 2 * n + 1)]
        for u in range(1, 150):
            nxt = []
            by_x = {}
            for m, x, p, b in rows:
                if x & 1:
                    p *= 3
                    b = 3 * b + 2 ** (u - 1)
                x = step(x)
                if p >= 2**u:
                    nxt.append((m, x, p, b))
                    if x in by_x and by_x[x][2] != p:
                        other = by_x[x]
                        s1 = suffix_dip(x, p, u)
                        s2 = suffix_dip(x, other[2], u)
                        if s1 != s2 and s1 is not None and (s2 is not None):
                            collision = {
                                'N': n,
                                'u': u,
                                'x': x,
                                'rows': [other, (m, x, p, b)],
                                'sigma': [s2, s1],
                            }
                            break
                    by_x[x] = (m, x, p, b)
            if collision:
                break
            rows = nxt
            if not rows:
                break
        if collision:
            break
    out['same_dyadic_interval_collision_search'] = collision
    pair = []
    for m in [47, 143]:
        x, p, b, alive, xs = state(m, 6)
        need(x == 182 and alive, 'x == 182 and alive')
        pair.append(
            {'m': m, 'x': x, 'p': p, 'B': b, 'sigma': suffix_dip(x, p, 6), 'path': xs}
        )
    need(pair[0]['sigma'] != pair[1]['sigma'], "pair[0]['sigma'] != pair[1]['sigma']")
    out['lost_incoming_coefficient_on_union'] = pair
    shift_checks = 0
    for a, c, m in [(3, 1, 27), (3, -1, 5), (5, 1, 7), (5, 1, 13)]:
        h = F(c, a - 2)
        x, lam, gamma = (m, F(1), F(m) + h)
        for u in range(250):
            need(F(x) + h == lam * gamma, 'F(x) + h == lam * gamma')
            shift_checks += 1
            if x & 1:
                lam *= F(a, 2)
            else:
                gamma += h / lam
                lam /= 2
            x = step(x, a, c)
    out['general_shift_checks'] = shift_checks
    out['false_5x_shift'] = {
        'm': 7,
        'x1': step(7, 5),
        'lambda1': '5/2',
        'x1_plus_1': 19,
        'old_rhs': 20,
    }
    ratio_cases = []
    for q in [10, 20, 40, 60, 120]:
        m = 2**q - 1
        ratio = F(step(m), m)
        need(ratio.denominator == m, 'ratio.denominator == m')
        need(F(3, 2) < ratio < 2, 'F(3, 2) < ratio < 2')
        ratio_cases.append({'q': q, 'denominator': m, 'numerator': ratio.numerator})
    out['bounded_ratio_unbounded_height'] = ratio_cases
    residue_checks = 0
    for m in [1, 27, 31, 703, 10087, 63728127, 12345678901]:
        x, p, b, r = (m, 1, 0, 0)
        for u in range(400):
            need(
                F(x, p) <= F(m + 1, 2**r) - F(1, 3**r),
                'F(x, p) <= F(m + 1, 2 ** r) - F(1, 3 ** r)',
            )
            if 2**r > m + 1:
                need(x < p, 'x < p')
                need(x == pow(2, -u, p) * b % p, 'x == pow(2, -u, p) * b % p')
                residue_checks += 1
            if x & 1:
                b = 3 * b + 2**u
                p *= 3
                r += 1
            x = step(x)
    out['least_residue_checks'] = residue_checks
    for m in [27, 31, 703]:
        for h in [1, 3, 22, 55, 100]:
            x, p, b, alive, _ = state(m, h)
            recovered = F(2**h * x - b, p)
            need(recovered == m, 'recovered == m')
    out['recovered_source_checks'] = 15
    print(json.dumps(out, indent=2))
