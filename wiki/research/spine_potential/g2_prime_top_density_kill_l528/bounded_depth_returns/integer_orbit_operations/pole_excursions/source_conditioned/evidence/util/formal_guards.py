"""Exact ordinary first test of the future guard, with one pair per history.

Sources vary between fixtures. Within a fixture both original sources are
fixed, every supplied word is literal, and the complete future depth at the
chosen cut is certified by the ordinary 13-bit-length cutoff.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .arithmetic import (
    U18, Z18, carry_path, closed_loop, data, envelope_profile,
    load_cover, need, residue, runs, step,
)

HERE = Path(__file__).resolve().parents[1] / 'output'


def ramp(u):
    p = low = F(1)
    for e in u:
        p *= F(3 if e == '1' else 1, 2)
        low = min(low, p)
    r = 0
    while low < 1:
        low *= F(3, 2)
        r += 1
    return r


def fixture(r2, cover):
    r1, R = 6, 12
    u1, z1, _, _ = closed_loop(r1, cover)
    u2, z2, _, _ = closed_loop(r2, cover)
    middle_u, middle_z = '1' * R + U18, '1' * R + Z18
    need(envelope_profile(u1 + middle_u + '111110')[6 * r1 + 1] == 12,
         'fixed prefix for the all-parameter proof')
    core_u, core_z = u1 + middle_u + u2, z1 + middle_z + z2
    R0 = ramp(core_u)
    u, z = '1' * R0 + core_u, '1' * R0 + core_z
    guarded = u + '111110'
    n = residue(guarded) + 37 * (1 << len(guarded))
    need((17 * n - 15) % 32 == 0, 'original pole integrality')
    m = (17 * n - 15) // 32
    need(0 < m < n, 'original paid companion')
    first = R0 + 1
    cut = R0 + 6 * r1 + 1
    start2 = R0 + len(u1) + len(middle_u)
    second = start2 + 1
    g = second - first - 6 * r1
    K = 18 * r2 - 2 * g
    x, y = n, m
    xcut = ycut = None
    values = {}
    for t, (e, f) in enumerate(zip(u, z)):
        need((x & 1) == int(e) and (y & 1) == int(f), 'literal pair')
        need(x >= n, 'original input prefix payment')
        if t == cut:
            xcut, ycut = x, y
        if t in (start2, start2 + 1, start2 + 6 * (r2 // 2) + 1,
                 start2 + 12 * (r2 // 2) + 1):
            values[t - start2] = (x, y)
        x, y = step(x), step(y)
    need(32 * (y + 1) == 17 * (x + 1), 'terminal pole')
    need(xcut is not None and ycut is not None, 'selected cut exists')
    x, y = xcut, ycut
    H = 13 * (max(x, y) + 1).bit_length()
    Dx = Dy = 0
    dx0 = ((x + 1) & -(x + 1)).bit_length() - 1
    dy0 = ((y + 1) & -(y + 1)).bit_length() - 1
    peakx = peaky = 0
    for s in range(H + 1):
        dx = ((x + 1) & -(x + 1)).bit_length() - 1
        dy = ((y + 1) & -(y + 1)).bit_length() - 1
        if 3 * dx - 2 * s > Dx:
            Dx, peakx = 3 * dx - 2 * s, s
        if 3 * dy - 2 * s > Dy:
            Dy, peaky = 3 * dy - 2 * s, s
        x, y = step(x), step(y)
    # Past H all scores are negative: 8 * 27^13 < 32^13.
    need(8 * 27**13 < 32**13, 'ordinary exact future cutoff')
    need(Dx == 3 * dx0 == 12, 'first post-burst cut is globally pd at depth four')
    need(Dy >= 18 * r2 - 2 * (second - cut), 'future burst charged at same cut')
    Dfinite = envelope_profile(z)
    interval_min = min(Dfinite[first:second + 1])
    need(5 * interval_min >= 3 * K, 'exact interval lower bound')
    h = r2 // 2
    U, V = F(729, 64)**h, F(9)**h
    ratio = U * V / (U + V + 1)
    need(ratio >= F(9**h, 3), 'uniform three-state ratio lower bound')
    return {
        'r1': r1, 'r2': r2, 'R': R, 'original_ramp': R0,
        'source': str(n), 'companion': str(m), 'source_bits': n.bit_length(),
        'cut': cut, 'cut_offset_in_first_excursion': 6 * r1 + 1,
        'input_cut': str(xcut), 'output_cut': str(ycut),
        'input_depth': dx0, 'input_envelope': Dx, 'input_peak_offset': peakx,
        'output_depth': dy0, 'output_envelope': Dy, 'output_peak_offset': peaky,
        'future_cutoff': H, 'second_burst_start': second,
        'interval_K': K, 'interval_min_output_envelope_lower': interval_min,
        'second_excursion_three_state_ratio_lower': str(ratio),
        'three_states': {str(k): [str(a), str(b)] for k, (a, b) in values.items()},
        'input_word': u, 'output_word': z,
    }


def block_checks(cover):
    rows = []
    for r in list(range(2, 101)) + [150, 250, 500]:
        u, z, _, _ = closed_loop(r, cover)
        need(u.endswith('01') and z.endswith('0'), 'escape boundary')
        need(runs(z, '1')[1] == 6 * r, 'exact output burst')
        need(envelope_profile(u + '111110')[0] == 15, 'guarded input envelope')
        need(envelope_profile(z)[0] == 18 * r - 2, 'output envelope')
        for R in [12, 20, 40]:
            gu, gz = '1' * R + U18, '1' * R + Z18
            need(carry_path((0, -15), gu, gz) == (0, -15), 'padding identity')
            # c is the final one of u; the next final one is a later cut.
            w = u + gu * 2 + u + gu * 2 + u + '111110'
            c = len(u) - 1
            need(runs(w, '1')[c] == R + 6, 'cut run including boundary')
            need(envelope_profile(w)[c] == 3 * (R + 6), 'cut pd bound')
        rows.append({'r': r, 'length': len(u), 'weight': data(u)[1]})
    return rows


def recursion_check(cover, count=64):
    R = 40
    gu, gz = '1' * R + U18, '1' * R + Z18
    mg = F(3**gu.count('1'), 2**len(gu))
    need(mg > 1, 'positive padding growth')
    r, p, t = 2, 1, 0
    us, zs, cuts, bursts, rows = [], [], [], [], []
    for k in range(1, count + 1):
        if k > 1:
            p = 1
            while mu * mg**p < 2:
                p += 1
            gap = len(u) - 6 * r + p * len(gu)
            r = (gap + k + 8) // 9
            K = 18 * r - 2 * gap
            need(2 * k <= K < 2 * k + 18, 'minimal next parameter')
            need(r >= 2, 'all parameters in domain')
            cuts.append(t - 1)
        else:
            gap = K = None
        u, z, _, _ = closed_loop(r, cover)
        mu = F(3**u.count('1'), 2**len(u))
        b = t + p * len(gu) + 1
        bursts.append(b)
        rows.append({'k': k, 'r': r, 'p': p, 'gap': gap, 'K': K,
                     'burst': b, 'absolute_burst_score': 18 * r - 2 * b})
        us.append(gu * p + u)
        zs.append(gz * p + z)
        t += p * len(gu) + len(u)
    w, v = ''.join(us) + '111110', ''.join(zs)
    dx, D = runs(w, '1'), envelope_profile(w)
    need(all(dx[c] == R + 6 and D[c] == 3 * (R + 6) for c in cuts),
         'minimal-recursion input pd cuts')
    E = envelope_profile(v)
    for j in range(1, len(rows)):
        a, b = bursts[j - 1], bursts[j]
        low = min(E[a:b + 1])
        rows[j]['interval_min_output_envelope_lower'] = low
        need(5 * low >= 3 * rows[j]['K'], 'minimal-recursion output H1 lower bound')
    return {'R': R, 'length': len(v), 'macros': rows, 'cut_input_envelope': 3 * (R + 6)}


def controls():
    rows = []
    for p in range(1, 32, 2):
        a, x, y = F(p, 32), 63, 2 * p - 1
        residuals = {}
        for q, c in [(3, 1), (3, -1), (5, 1)]:
            xp, yp = (q * x + c) // 2, (q * y + c) // 2
            delta = yp + 1 - a * (xp + 1)
            need(delta == (0 if (q, c) == (3, 1) else a - 1), 'cousin pole residual')
            residuals[f'{q}x{c:+d}'] = str(delta)
        rows.append({'numerator': p, 'residuals': residuals})
    return rows


def main():
    cover = load_cover()
    checked = block_checks(cover)
    recursion = recursion_check(cover)
    rows = []
    for r in [10, 20, 40, 80, 160]:
        row = fixture(r, cover)
        rows.append(row)
        print(json.dumps({k: row[k] for k in ('r2', 'source_bits', 'original_ramp',
              'input_depth', 'input_envelope', 'output_envelope',
              'interval_min_output_envelope_lower')}), flush=True)
    out = {'block_checks': checked, 'ordinary_guard_fixtures': rows,
           'finite_envelope_recursion': recursion, 'controls': controls(),
           'standing': 'author finite evidence; no fixed infinite integer realization'}
    (HERE / 'formal_guards.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
