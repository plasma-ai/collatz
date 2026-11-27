"""Exact native arithmetic; all obligations raise under python -O.

Coefficients and carries use integers and Fraction. Floating values in returned
diagnostics are never used to decide a mathematical check.
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
sys.set_int_max_str_digits(0)

POW3 = [1]


def pow3(k):
    while len(POW3) <= k:
        POW3.append(3 * POW3[-1])
    return POW3[k]

def less(t, k, u, h):
    """3^k/2^t < 3^h/2^u for t<=u, k<=h."""
    return pow3(h - k) > 1 << u - t

def primitives(m, cap):
    x, h, nr, last = (m, 0, 0, 0)
    stack = [(0, 0, m, 0, 0)]
    for u in range(1, cap + 1):
        bit = x & 1
        nr += bool(bit and (not last))
        if bit:
            x = (3 * x + 1) // 2
            h += 1
        else:
            x //= 2
        if pow3(h) < 1 << u:
            return (u, x)
        while stack and (not less(stack[-1][0], stack[-1][1], u, h)):
            stack.pop()
        if not stack:
            raise AssertionError('live coefficient lost root')
        t, k, y, rt, previous_bit = stack[-1]
        R = nr - rt + bool(previous_bit)
        K, L = (h - k, u - t)
        if not (1 <= R <= K <= L and pow3(K) << 1 <= 3 * (1 << L)):
            raise RuntimeError('Exact obligation failed: 1 <= R <= K <= L and pow3(K) << 1 <= 3 * (1 << L)')
        yield dict(m=m, u=u, t=t, y=y, z=x, R=R, K=K, L=L)
        stack.append((u, h, x, nr, bit))
        last = bit
    return None

def check_source(m, cap):
    out = {'n': 0, 'max_K_logz': None, 'max_K_R_logz': None, 'max_unit_excess': None, 'counter_K_logz_R': None, 'counter_K_R_logz': None}
    it = primitives(m, cap)
    try:
        while True:
            row = next(it)
            K, R, z = (row['K'], row['R'], row['z'])
            lz = math.log2(z + 1)
            for key, value in (('max_K_logz', K / lz), ('max_K_R_logz', K / (R * lz)), ('max_unit_excess', (K - lz) / R)):
                if out[key] is None or value > out[key]['value']:
                    out[key] = dict(row, value=value)
            if 1 << K > z + 1 << R:
                if out['counter_K_logz_R'] is None:
                    out['counter_K_logz_R'] = row
            if K > R * ((z + 1).bit_length() - 1) and 1 << K > (z + 1) ** R:
                if out['counter_K_R_logz'] is None:
                    out['counter_K_R_logz'] = row
            out['n'] += 1
    except StopIteration as done:
        out['stop'] = done.value
    return out

def merge(out, row):
    out['n'] += row['n']
    for key in ('max_K_logz', 'max_K_R_logz', 'max_unit_excess'):
        if row[key] is not None and (out[key] is None or row[key]['value'] > out[key]['value']):
            out[key] = row[key]
    if out['counter_K_logz_R'] is None:
        out['counter_K_logz_R'] = row['counter_K_logz_R']
    if out['counter_K_R_logz'] is None:
        out['counter_K_R_logz'] = row['counter_K_R_logz']

def census(limit):
    out = dict(n=0, sources=0, max_K_logz=None, max_K_R_logz=None, max_unit_excess=None, counter_K_logz_R=None, counter_K_R_logz=None, nondrops=[], capped=[])
    for m in range(1, limit, 2):
        row = check_source(m, 10000)
        merge(out, row)
        out['sources'] += 1
        if row['stop'] is None:
            out['capped'].append(m)
        elif row['stop'][1] >= m:
            out['nondrops'].append((m, row['stop']))
    return out

def fixtures():
    cases = json.loads((ROOT / 'wiki/research/spine_potential/paid_excursion/evidence/assets/inputs.json').read_text())['finite_optima']
    tests = [('optimum', int(c['m']), int(c['H'])) for c in cases]
    for e in (1, 2, 3, 4, 8, 16, 32, 64):
        r = 1
        while 9 ** r <= 2 ** (3 * r + e):
            r += 1
        A = 5 * pow(9 ** r, -1, 2 ** e) % 2 ** e
        tests.append(('many_run', 8 ** r * A - 5, 3 * r + e))
    for J in range(2, 9):
        t = 2 * 3 ** (J - 1)
        tests.append(('two_run', 2 ** J * ((2 ** t - 1) // 3 ** J) - 1, J + t + 1))
        tests.append(('two_run_full', 2 ** J * ((2 ** t - 1) // 3 ** J) - 1, 70000))
    retained = json.loads((ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/assets/counterexamples.json').read_text())
    tests += [('long', int(retained['three_block']['source']), 40000), ('long', 2 ** 3988 * 407 - 1, 40000)]
    return [dict(name=name, bits=m.bit_length(), cap=cap, result=check_source(m, cap)) for name, m, cap in tests]
