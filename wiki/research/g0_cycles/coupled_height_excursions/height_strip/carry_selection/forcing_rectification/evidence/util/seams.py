"""Exact finite-path witnesses and the arithmetic test for an exchanged seam.

The proposed universal non-reversal statement is NOT an assertion here.
Finite observations and failed weaker replacements are checked separately.
"""

from fractions import Fraction as F
from .joint_sources import need, profile, rho, val, half_cycles


def pair_path(P, Q, t, d=1):
    rows = [dict(P=P, Q=Q, h=val(Q)-val(P), alpha=None)]
    for _ in range(t):
        p = 3 * P + d * (P & -P)
        q = 3 * Q + d * (Q & -Q)
        a = min(val(p), val(q))
        P, Q = p >> a, q >> a
        need(P > 0 and Q > 0 and min(val(P), val(Q)) == 0, 'normalized ordinary pair')
        rows.append(dict(P=P, Q=Q, h=val(Q)-val(P), alpha=a))
    return rows


def orbit(x, w, d=1):
    values = [x]
    for e in w:
        n = 3 * x + d
        need(val(n) == e, 'prescribed finite exponent word')
        x = n >> e
        values.append(x)
    return values


def residue_points(S, residue, modulus):
    need(S.denominator == 1, 'integer sum required before a lattice test')
    return range(residue, int(S), modulus)


def seam(w, d=1):
    """Rotate to h_0>0: P=x, Q=2^H y, endpoint valuations are exchanged."""
    p = profile(w)
    t, a = p['t'], p['a']
    rotation = next(i for i in range(2 * t) if p['h'][i] > 0)
    w = tuple(w[rotation:] + w[:rotation])
    p = profile(w, d)
    H, c, D, M = p['h'][0], 3**t, p['D'], p['M']
    u, v, L = w[:t], w[t:], 1 << H
    need(sum(u) == a + H and sum(v) == a - H, 'exchanged exponents')
    Su = F(d * (rho(u) + L * rho(v)), D)
    g = d * (L * rho(v) - rho(u))
    need(Su == p['S'][0] and F(g, M) == p['U'][0], 'two exact traces')
    modulus = 1 << (a + H + 1)
    residue = (((1 << (a + H)) - d * rho(u)) * pow(c, -1, modulus)) % modulus
    endpoints = sorted((Su / 2, Su / 2 + F(g, 2 * c)))
    need(endpoints[1] - endpoints[0] < F(d * modulus, 1 << (t + 2)),
         'strict width bound for the reversal interval')
    out = dict(d=d, rotation=rotation, t=t, a=a, H=H, D=D, M=M,
               S=str(Su), g=g, source_x=str(p['P'][0]),
               modulus=modulus, residue=residue,
               reversal_interval=[str(z) for z in endpoints])
    if Su.denominator != 1:
        out['integral_sum'] = False
        return out
    out['integral_sum'] = True
    paths, reversals = [], []
    for x in residue_points(Su, residue, modulus):
        need(x > 0 and x % 2, 'positive odd first row')
        y = (int(Su) - x) // L
        need(L * y == int(Su)-x and y > 0 and y % 2, 'companion row from integer S')
        xs, ys = orbit(x, u, d), orbit(y, v, d)
        P, Q, PP, QQ = x, L * y, L * xs[-1], ys[-1]
        need(P + Q == PP + QQ == Su, 'complete finite sum closure')
        need((PP - QQ) * (1 << a) == c * (P - Q) - g, 'exact difference transport')
        inside = endpoints[0] < x < endpoints[1]
        need(inside == ((P - Q) * (PP - QQ) < 0), 'open interval is exactly reversal')
        rec = dict(x=x, endpoints=[P, Q, PP, QQ], exchange=PP == Q and QQ == P)
        paths.append(rec)
        if inside:
            reversals.append(rec)
    out['paths'], out['reversals'] = paths, reversals
    return out


def check_seam_witnesses(data):
    out = {}

    local = pair_path(7, 24, 1)
    need(local[-1]['P'] == 11 and local[-1]['Q'] == 40, 'local unit paired edge')
    need(local[-1]['alpha'] == 1, 'local normalization')
    floor_values, ceil_values = (15, 25), (16, 26)
    need(2 * floor_values[1] - 3 * floor_values[0] == 5 != 1,
         'floor midpoint misses literal low bit')
    need(2 * ceil_values[1] - 3 * ceil_values[0] == 4 != 16,
         'ceiling midpoint misses literal low bit')
    out['midpoint_edge'] = local

    al = (2, 1, 2)
    for start, expected in [(13, [13, 10, 16, 16]), (14, [14, 11, 17, 13])]:
        x, values = start, [start]
        for a in al:
            n = 3 * x + (x & -x)
            need(n % (1 << a) == 0, 'ordinary bracketing path')
            x = n >> a
            values.append(x)
        need(values == expected, 'bracketing witness')
    need(half_cycles(3, 5, 1)['hits'] == [], 'bracket has no literal unit fixed point')
    out['bracket'] = [[13, 10, 16, 16], [14, 11, 17, 13]]

    loose = pair_path(260, 263, 5)
    need([r['P'] for r in loose] == [260, 392, 592, 448, 176, 272], 'loose P trace')
    need([r['Q'] for r in loose] == [263, 395, 593, 445, 167, 251], 'loose Q trace')
    need(sum(r['alpha'] or 0 for r in loose) == 8, 'loose exponent total')
    need(260 + 263 == 272 + 251 and (260-263)*(272-251) < 0, 'sum closes and order reverses')
    need(loose[-1]['h'] != -loose[0]['h'], 'exchanged height seam is missing')
    need(min(r[k] >> val(r[k]) for r in loose for k in ('P', 'Q')) > 1,
         'every loose-trace odd core avoids 1')
    out['sum_without_seam'] = loose

    held = pair_path(124, 65, 5)
    need(held[-1]['P'] == 121 and held[-1]['Q'] == 68, 'seam-preserving finite unit pair')
    need(held[0]['h'] == -2 and held[-1]['h'] == 2, 'height is exchanged')
    need(124 + 65 == 121 + 68, 'held sum closes')
    need((124-65)*(121-68) > 0, 'held order is preserved')
    need(min(r[k] >> val(r[k]) for r in held for k in ('P', 'Q')) > 1,
         'held finite pair avoids 1')
    out['seam_without_exchange'] = held

    out['controls'] = []
    for rec in data['controls']:
        unit = seam(rec['word'])
        actual = seam(rec['word'], rec['forcing'])
        need(unit['integral_sum'] and not unit['reversals'], 'unit-control seam has no ordinary reversal')
        need(any(z['exchange'] for z in actual['reversals']), 'changed-forcing source gives exact exchange')
        out['controls'].append(dict(forcing=rec['forcing'], unit=unit, actual=actual))
    out['mirror_controls'] = []
    for rec in data['mirror_controls']:
        unit = seam(rec['word'])
        need(not unit['integral_sum'], 'ordinary U alone fails the sum input')
        out['mirror_controls'].append(dict(forcing=rec['forcing'], unit=unit))

    out['scope_controls'] = []
    for m, d, values in [
        (3, 1, [-1]), (3, 1, [-5, -7]),
        (3, 1, [-17, -25, -37, -55, -41, -61, -91]),
        (3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]),
    ]:
        word = []
        for i, x in enumerate(values):
            n = m * x + d
            e = val(n)
            need(n // (1 << e) == values[(i + 1) % len(values)], 'control cycle edge')
            word.append(e)
        eligible = len(values) % 2 == 0 and sum(word) % 2 == 0
        need(not eligible, 'primitive control lacks an even-even source antecedent')
        out['scope_controls'].append(dict(multiplier=m, forcing=d, values=values,
                                         word=word, scoped_antecedent=False))

    return out
