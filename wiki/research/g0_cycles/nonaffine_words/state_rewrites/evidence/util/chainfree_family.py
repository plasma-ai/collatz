"""Exact tests of chain-free period descent and same-period maximum descent."""
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
from .core import carry as C, det as D, native, period, phases
P = {'u': (1, 1, 1, 1, 2, 1, 2, 5), 'v': (1, 1, 1, 3, 1, 1, 3, 1), 'f': (2, 1, 2, 2, 1, 2, 2, 1)}
N = {'u': (1, 1, 1, 1, 1, 1, 1, 2, 4, 2, 3), 'v': (1, 1, 1, 1, 1, 1, 4, 1, 2, 2, 1), 'f': (2, 1, 2, 1, 2, 3, 1, 2, 1, 1, 1)}
START = (Q(1, 2), Q(5, 2), Q(1, 4), Q(3, 4))

def affine_prefixes(w):
    m, c = (Q(1), Q(0))
    out = [(m, c)]
    for e in w:
        m, c = (3 * m / 2 ** e, (3 * c + 1) / 2 ** e)
        out.append((m, c))
    return out

def constants():
    sigma_p = Q(3 ** 8, 2 ** 13)
    sigma_n = Q(3 ** 11, 2 ** 17)
    eta = Q(16, 27)
    kmin = Q(C(P['f']), 2 ** 13)
    gamma = min((m for b in [P, N] for key in ['u', 'v'] for m, c in affine_prefixes(b[key])))
    min_slope = gamma * kmin * eta ** 2 / (4 * sigma_n * (1 - eta))
    zp = Q(C(P['f']), D(P['f']))
    margin = min(((Q(512, 243) - m) * zp + Q(863, 243) - c for b in [P, N] for m, c in affine_prefixes(b['f'])))
    if not margin > 0:
        raise ValueError('margin > 0')
    if not all((m < Q(512, 243) for b in [P, N] for m, c in affine_prefixes(b['f']))):
        raise ValueError("all((m < Q(512, 243) for b in [P, N] for m, c in affine_prefixes(b['f'])))")
    if not all((m < Q(3, 2) and c < 8 for b in [P, N] for m, c in affine_prefixes(b['f']))):
        raise ValueError("all((m < Q(3, 2) and c < 8 for b in [P, N] for m, c in affine_prefixes(b['f'])))")
    return (sigma_p, sigma_n, eta, kmin, gamma, min_slope, zp, margin)

def build(seq):
    u, v, f = ((), (), ())
    state = START
    equal_slopes = []
    for i, ch in enumerate(seq):
        b = P if ch == 'P' else N
        up, vp = (b['u'], b['v']) if i % 2 == 0 else (b['v'], b['u'])
        for lab in zip(up, vp, b['f']):
            if state[0] == state[2]:
                equal_slopes.append(len(f))
            state = step(state, *lab)
        u += up
        v += vp
        f += b['f']
    if not state == (swap(START) if len(seq) % 2 else START):
        raise ValueError('state == (swap(START) if len(seq) % 2 else START)')
    if not not equal_slopes:
        raise ValueError('not equal_slopes')
    return (u, v, f)

def balanced(r):
    b = next((j for j in range(1, r) if 2 ** (17 * r - 4 * j) > 3 ** (11 * r - 3 * j)))
    left = {'N': r - b, 'P': b}
    seq = []
    t = R = 0
    while any(left.values()):
        ch = 'P' if 3 ** t >= 2 ** R else 'N'
        if not left[ch]:
            ch = 'N' if ch == 'P' else 'P'
        left[ch] -= 1
        seq.append(ch)
        t += 8 if ch == 'P' else 11
        R += 13 if ch == 'P' else 17
    return ''.join(seq)

def coprime_balanced(r):
    if not (r >= 8 and r & r - 1 == 0):
        raise ValueError('r >= 8 and r & r - 1 == 0')
    b = next((j for j in range(1, r, 2) if 2 ** (17 * r - 4 * j) > 3 ** (11 * r - 3 * j)))
    if (r + b) % 7 == 0:
        b += 2
    if not (b < r and gcd(b, r) == 1):
        raise ValueError('b < r and gcd(b, r) == 1')
    left = {'N': r - b, 'P': b}
    seq = []
    t = R = 0
    while any(left.values()):
        ch = 'P' if 3 ** t >= 2 ** R else 'N'
        if not left[ch]:
            ch = 'N' if ch == 'P' else 'P'
        left[ch] -= 1
        seq.append(ch)
        t += 8 if ch == 'P' else 11
        R += 13 if ch == 'P' else 17
    if not (gcd(t, R) == 1 and t % 2 == 1):
        raise ValueError('gcd(t, R) == 1 and t % 2 == 1')
    return ''.join(seq)

def run(seq):
    u, v, f = build(seq)
    t, R = (len(f), sum(f))
    a, b = (seq.count('N'), seq.count('P'))
    q = native(f)
    zs = phases(f)
    if not (D(f) > 0 and min(zs) > 0):
        raise ValueError('D(f) > 0 and min(zs) > 0')
    sigma_p, sigma_n, eta, kmin, gamma, min_slope, zp, margin = constants()
    boundaries = [zs[sum((8 if ch == 'P' else 11 for ch in seq[:j]))] for j in range(len(seq))]
    if not min(boundaries) > zp:
        raise ValueError('min(boundaries) > zp')
    rec = {'r': len(seq), 'N': a, 'P': b, 't': t, 'R': R, 'counts_gcd': gcd(t, R), 'target_period': period(f), 'q_digits': len(str(q)), 'q': str(q), 'target_min': str(min(zs)), 'target_max': str(max(zs)), 'sequence': seq}
    if len(seq) % 2:
        w = u + v
        if not (sum(u) == R + 1 and sum(v) == R - 1):
            raise ValueError('sum(u) == R + 1 and sum(v) == R - 1')
        if not C(u) == (C(f) + 3 * (1 << R) - 5 * 3 ** t) // 2:
            raise ValueError('C(u) == (C(f) + 3 * (1 << R) - 5 * 3 ** t) // 2')
        if not C(v) == (C(f) + 5 * (1 << R) - 3 * 3 ** t) // 4:
            raise ValueError('C(v) == (C(f) + 5 * (1 << R) - 3 * 3 ** t) // 4')
        xs = phases(w)
        if not (xs[0] == (zs[0] + 5) / 2 and xs[t] == (zs[0] + 3) / 4):
            raise ValueError('xs[0] == (zs[0] + 5) / 2 and xs[t] == (zs[0] + 3) / 4')
        if not native(w) == q:
            raise ValueError('native(w) == q')
        if not all(((q * x).denominator == 1 for x in xs + zs)):
            raise ValueError('all(((q * x).denominator == 1 for x in xs + zs))')
        if not min(xs) > 0:
            raise ValueError('min(xs) > 0')
        if gcd(a, b) == 1:
            if not gcd(w.count(5), w.count(3)) == 1:
                raise ValueError('gcd(w.count(5), w.count(3)) == 1')
            if not period(w) == 2 * t:
                raise ValueError('period(w) == 2 * t')
        if not period(f) < period(w):
            raise ValueError('period(f) < period(w)')
        if not not any((sum((w + w)[i:i + t]) == R for i in range(2 * t))):
            raise ValueError('not any((sum((w + w)[i:i + t]) == R for i in range(2 * t)))')
        prefixes = [Q(1)]
        for ch in seq:
            prefixes.append(prefixes[-1] * (sigma_p if ch == 'P' else sigma_n))
        if not eta < prefixes[-1] < 1:
            raise ValueError('eta < prefixes[-1] < 1')
        if not (min(prefixes) >= eta and max(prefixes) <= sigma_n):
            raise ValueError('min(prefixes) >= eta and max(prefixes) <= sigma_n')
        if not min(xs) > len(seq) * min_slope:
            raise ValueError('min(xs) > len(seq) * min_slope')
        rec.update(source_period=period(w), source_min=str(min(xs)), source_min_float=float(min(xs)), minimum_lower_bound=str(len(seq) * min_slope), minimum_lower_bound_float=float(len(seq) * min_slope), half_cuts=0)
    else:
        if not sum(u) == sum(v) == R:
            raise ValueError('sum(u) == sum(v) == R')
        if not 2 * C(u) == C(f) + 5 * D(f):
            raise ValueError('2 * C(u) == C(f) + 5 * D(f)')
        if not 4 * C(v) == C(f) + 3 * D(f):
            raise ValueError('4 * C(v) == C(f) + 3 * D(f)')
        us, vs = (phases(u), phases(v))
        if not (us[0] == (zs[0] + 5) / 2 and vs[0] == (zs[0] + 3) / 4):
            raise ValueError('us[0] == (zs[0] + 5) / 2 and vs[0] == (zs[0] + 3) / 4')
        if not native(u) == native(v) == q:
            raise ValueError('native(u) == native(v) == q')
        if not all(((q * x).denominator == 1 for x in us + vs + zs)):
            raise ValueError('all(((q * x).denominator == 1 for x in us + vs + zs))')
        if not (max(us) > max(zs) and max(vs) > max(zs)):
            raise ValueError('max(us) > max(zs) and max(vs) > max(zs)')
        Z = max(boundaries)
        lower = (512 * Z + 863) / 243
        if not (max(us) >= lower and max(vs) >= lower):
            raise ValueError('max(us) >= lower and max(vs) >= lower')
        if not max(zs) < lower:
            raise ValueError('max(zs) < lower')
        if gcd(t, R) == 1:
            if not period(u) == period(v) == period(f) == t:
                raise ValueError('period(u) == period(v) == period(f) == t')
        rec.update(source_periods=[period(u), period(v)], source_mins=[str(min(us)), str(min(vs))], source_maxs=[str(max(us)), str(max(vs))], max_ratios=[float(max(us) / max(zs)), float(max(vs) / max(zs))])
        if len(seq) >= 8 and len(seq) & len(seq) - 1 == 0 and (gcd(t, R) == 1):
            prefixes = [Q(1)]
            for ch in seq:
                prefixes.append(prefixes[-1] * (sigma_p if ch == 'P' else sigma_n))
            if not eta ** 4 < prefixes[-1] < 1:
                raise ValueError('eta ** 4 < prefixes[-1] < 1')
            if not (min(prefixes) >= eta ** 4 and max(prefixes) <= sigma_n):
                raise ValueError('min(prefixes) >= eta ** 4 and max(prefixes) <= sigma_n')
            lower = len(seq) * gamma * kmin * eta ** 8 / (4 * sigma_n * (1 - eta ** 4))
            if not min(us + vs) > lower:
                raise ValueError('min(us + vs) > lower')
            rec['source_min_float'] = float(min(us + vs))
            rec['minimum_lower_bound_float'] = float(lower)
    return rec

def step(state, e, g, f):
    a, b, c, d = state
    return (a * Q(2) ** (f-e), (3*b+1-a)/2**e, c * Q(2) ** (f-g), (3*d+1-c)/2**g)

def swap(state):
    a, b, c, d = state
    return c, d, a, b
