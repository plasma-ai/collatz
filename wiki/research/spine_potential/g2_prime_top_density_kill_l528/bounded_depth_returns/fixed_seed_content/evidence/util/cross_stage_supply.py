"""Exact checks for the cofinal equal-tail supplier on the least-offset grammar.

The uniform rotation/height argument is written in the owning proof page. This program
checks its rational interval certificate and full primitive forms; it is not
an occurrence theorem for arbitrary positive integer H2 histories.
"""
from .checks import require
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
from .phase_biased_excursions import choose

def phase_certificate():
    lo, hi = (Q(1054, 665), Q(485, 306))
    require(3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485, 'cross_stage_supply.py:18: 3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485')
    rows = []
    for shift, last in ((0, 8), (1, 4)):
        for c in range(3, last + 1):
            left = Q(9, 100) + (c + 6 * shift) * (lo - 1) - 3 * shift
            right = Q(3, 25) + (c + 6 * shift) * (hi - 1) - 3 * shift
            quotient = left // 2
            require(right // 2 == quotient, 'cross_stage_supply.py:25: right // 2 == quotient')
            left -= 2 * quotient
            right -= 2 * quotient
            if c == last:
                require(Q(3, 4) < left < right < 1, 'cross_stage_supply.py:29: Q(3, 4) < left < right < 1')
            else:
                require(right < Q(3, 4) or left > 1, 'cross_stage_supply.py:31: right < Q(3, 4) or left > 1')
            rows.append(dict(shift=shift, offset=c, left=str(left), right=str(right)))
    require(3 * lo - 2 > 0, 'cross_stage_supply.py:35: 3 * lo - 2 > 0')
    return rows

def avoidance_phase_certificate():
    """A synchronizing interval, independent of the earlier selector state."""
    lo, hi = (Q(389, 665), Q(179, 306))
    expected = [(5, 4), (4, 6), (10, 12), (16, 18), (5, 14), (4, 16), (3, 18)]
    possible_previous = None
    rows = []
    for h in range(-1, 7):
        candidates = []
        last_c = 66 if h == -1 else expected[h][0]
        for c in range(3, last_c + 1):
            coefficient = 6 * h + c
            left = Q(969, 500) + coefficient * (lo if coefficient >= 0 else hi) - 3 * h
            right = Q(1939, 1000) + coefficient * (hi if coefficient >= 0 else lo) - 3 * h
            quotient = left // 2
            require(right // 2 == quotient, 'cross_stage_supply.py:53: right // 2 == quotient')
            left -= 2 * quotient
            right -= 2 * quotient
            if Q(3, 4) < left and right < 1:
                candidates.append((c, 2 * h + 2 * quotient))
            else:
                require(right < Q(3, 4) or left > 1, 'cross_stage_supply.py:59: right < Q(3, 4) or left > 1')
        if h == -1:
            possible_previous = {e for _, e in candidates}
        else:
            chosen = {next(((c, e) for c, e in candidates if e != prev)) for prev in possible_previous}
            require(chosen == {expected[h]}, 'cross_stage_supply.py:64: chosen == {expected[h]}')
            possible_previous = {expected[h][1]}
        rows.append(dict(relative_stage=h, checked_candidates=candidates))
    require(expected[3][1] == expected[6][1], 'cross_stage_supply.py:67: expected[3][1] == expected[6][1]')
    return dict(phase_interval=['969/500', '1939/1000'], forced_offsets=expected, rows=rows)

def append_stage(t, o, ev, j, base=3, previous_even=None):
    d, c, so, pre, e = choose(j, previous_even)
    for depth in (d, d + 1, d + 2, d + c):
        ev = base ** depth * ev + 2 ** (t + depth)
        t += depth + 1
        o += depth
    r = d + 1
    ev = base ** (2 * r) * ev + 2 ** t * 4 * (base ** (2 * r) - 8 ** r) // (base ** 2 - 8)
    t += 3 * r
    o += 2 * r
    ev += 2 ** t * (2 ** e - 1)
    t += e
    return ((t, o, ev), (d, c, so, pre, e))

def run(stages, base, avoid_duplicate=False):
    p = (0, 0, 0)
    previous_e = None
    witnesses = []
    phase_hits = []
    boundaries = [p]
    parameters = []
    for j in range(stages):
        next_p, params = append_stage(*p, j, base, previous_e if avoid_duplicate else None)
        t, o, ev = p
        s, oo, ee = next_p
        d, c, so, pre, e = params
        if base == 3:
            require(ev < 6 * 3 ** o, 'cross_stage_supply.py:99: ev < 6 * 3 ** o')
            require(3 * 3 ** so < 8 * 2 ** (s - t), 'cross_stage_supply.py:100: 3 * 3 ** so < 8 * 2 ** (s - t)')
        if e == previous_e:
            a = 3 ** oo - 2 ** (s - t) * 3 ** o if base == 3 else base ** oo - 2 ** (s - t) * base ** o
            b = ee - 2 ** (s - t) * ev
            g = gcd(a, b)
            require(a > 0 and b > 0 and g % 2, 'cross_stage_supply.py:105: a > 0 and b > 0 and g % 2')
            require(g % base ** (2 * d) == 0, 'cross_stage_supply.py:106: g % base ** (2 * d) == 0')
            a, b = (a // g, b // g)
            h = a + b
            precision = s + d
            if base == 3:
                require(g % 3 ** (2 * d + 2) == 0, 'cross_stage_supply.py:111: g % 3 ** (2 * d + 2) == 0')
                require(h * 3 ** (2 * d) * 2 ** t < 14 * 2 ** s * 3 ** o, 'cross_stage_supply.py:113: h * 3 ** (2 * d) * 2 ** t < 14 * 2 ** s * 3 ** o')
                modulus = 2 ** (precision + 1)
                residue = -ee * pow(3 ** oo, -1, modulus) % modulus
                value = a * residue + b
                require(value and (value & -value).bit_length() - 1 == precision, 'cross_stage_supply.py:118: value and (value & -value).bit_length() - 1 == precision')
            rowscore = precision - h.bit_length()
            witnesses.append(dict(stage=j, depth=d, offset=c, even_run=e, surplus_interval=[rowscore, rowscore + 1], content_bits=g.bit_length()))
        scale = 10000
        beta_floor = (3 ** scale).bit_length() - 1
        low = Q((6 * d + 6) * beta_floor, scale) - d
        high = Q((6 * d + 6) * (beta_floor + 1), scale) - d
        quotient = low // 2
        if high // 2 == quotient and Q(9, 100) < low - 2 * quotient and (high - 2 * quotient < Q(3, 25)):
            if not avoid_duplicate:
                require(c == 8, 'cross_stage_supply.py:133: c == 8')
                require(choose(j + 1)[1] == 4 and choose(j + 1)[4] == e, 'cross_stage_supply.py:134: choose(j + 1)[1] == 4 and choose(j + 1)[4] == e')
            phase_hits.append(j)
        previous_e = e
        p = next_p
        boundaries.append(p)
        parameters.append(params)
    if avoid_duplicate:
        require(not witnesses, 'cross_stage_supply.py:141: not witnesses')
        for j in range(1, stages - 2):
            if parameters[j - 1][4] != parameters[j + 2][4]:
                continue
            t, o, ev = boundaries[j]
            s, oo, ee = boundaries[j + 3]
            d, c, _, _, e = parameters[j]
            a = base ** oo - 2 ** (s - t) * base ** o
            b = ee - 2 ** (s - t) * ev
            g = gcd(a, b)
            require(a > 0 and b > 0 and g % 2, 'cross_stage_supply.py:151: a > 0 and b > 0 and g % 2')
            require(g % base ** (2 * d) == 0, 'cross_stage_supply.py:152: g % base ** (2 * d) == 0')
            a, b = (a // g, b // g)
            h = a + b
            precision = s + d
            if base == 3:
                require(h * 3 ** (2 * d) * 2 ** t < 148 * 2 ** s * 3 ** o, 'cross_stage_supply.py:157: h * 3 ** (2 * d) * 2 ** t < 148 * 2 ** s * 3 ** o')
                modulus = 2 ** (precision + 1)
                residue = -ee * pow(3 ** oo, -1, modulus) % modulus
                value = a * residue + b
                require(value and (value & -value).bit_length() - 1 == precision, 'cross_stage_supply.py:161: value and (value & -value).bit_length() - 1 == precision')
            lower = precision - h.bit_length()
            witnesses.append(dict(stage=j, depth=d, offset=c, even_run=parameters[j - 1][4], surplus_interval=[lower, lower + 1], content_bits=g.bit_length()))
    return dict(base=base, stages=stages, avoid_adjacent_equal_runs=avoid_duplicate, witnesses=witnesses, phase_hits=phase_hits, last=witnesses[-1] if witnesses else None)
