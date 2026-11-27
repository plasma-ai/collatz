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

from native import factor, source_for, trace


def many_run(r):
    P = 9 ** r
    e = P.bit_length() - 3 * r
    c = F(P, 1 << 3 * r + e)
    if not F(2, 3) < c < 1:
        raise RuntimeError('Exact obligation failed: F(2, 3) < c < 1')
    Q = 1 << 1 + 3 * r + e
    B = 11 * P - 10 * 8 ** r
    y = -B * pow(3 * P, -1, Q) % Q
    if not y > 0:
        raise RuntimeError('Exact obligation failed: y > 0')
    word = '1' + '110' * r + '0' * e
    x, cs, bs, stop = trace(y, len(word), stop=False)
    if not (''.join(map(str, bs)) == word and stop is None):
        raise RuntimeError("Exact obligation failed: ''.join(map(str, bs)) == word and stop is None")
    row = factor(x, cs, bs, 0, len(word))
    if not (row['R'] == r and row['n'] == 1):
        raise RuntimeError("Exact obligation failed: row['R'] == r and row['n'] == 1")
    w, z = (x[1], x[-1])
    g = 4 + 1 / c - 5 * F(8, 9) ** r
    if not F(row['exc'][0]['g']) == g:
        raise RuntimeError("Exact obligation failed: F(row['exc'][0]['g']) == g")
    if not 0 < g < F(11, 2):
        raise RuntimeError('Exact obligation failed: 0 < g < F(11, 2)')
    if not w + 1 < 6 * P:
        raise RuntimeError('Exact obligation failed: w + 1 < 6 * P')
    if not 1 << 1 + 2 * r <= (z + 1) ** r:
        raise RuntimeError('Exact obligation failed: 1 << 1 + 2 * r <= (z + 1) ** r')
    delta = -math.log(float(c))
    return dict(r=r, e=e, L=len(word), R=row['R'], new_lows=row['n'], source_bits=y.bit_length(), endpoint_bits=z.bit_length(), c=float(c), g=float(g), delta=delta, R_logw_delta=r / (math.log(w + 1) * delta), endpoint_trial=True)

def relaxed():
    word = '1' * 10 + '0' + '1' * 14 + '0' + '1' * 21 + '0' * 24
    x, c, h = (F(1023), F(1), 0)
    xs, cs, first_failure, run_inputs = ([x], [c], None, [])
    for j, b in enumerate(word):
        bit = int(b)
        if first_failure is None and (x.denominator != 1 or x.numerator % 2 != bit):
            first_failure = j
        if bit and (j == 0 or word[j - 1] == '0'):
            k = len(word[j:]) - len(word[j:].lstrip('1'))
            if not x + 1 >= 1 << k:
                raise RuntimeError('Exact obligation failed: x + 1 >= 1 << k')
            run_inputs.append((j, str(x), k))
        if bit:
            x = (3 * x + 1) / 2
            c *= F(3, 2)
            h += 1
        else:
            x /= 2
            c /= 2
        xs.append(x)
        cs.append(c)
    if not (1 < c < F(3, 2) and all((v > c for v in cs[1:-1]))):
        raise RuntimeError('Exact obligation failed: 1 < c < F(3, 2) and all((v > c for v in cs[1:-1]))')
    for xx, cc in zip(xs, cs):
        if not xx + 1 <= cc * (x + 1) / c:
            raise RuntimeError('Exact obligation failed: xx + 1 <= cc * (x + 1) / c')
    Z = -(-x.numerator // x.denominator)
    if not 1 << h > (Z + 1) ** 3:
        raise RuntimeError('Exact obligation failed: 1 << h > (Z + 1) ** 3')
    native = source_for(word)
    actual, ac, ab, _ = trace(native, len(word), stop=False)
    if not 1 << h <= (actual[-1] + 1) ** 3:
        raise RuntimeError('Exact obligation failed: 1 << h <= (actual[-1] + 1) ** 3')
    if not ''.join(map(str, ab)) == word:
        raise RuntimeError("Exact obligation failed: ''.join(map(str, ab)) == word")
    return dict(word=word, m=1023, rational_endpoint=str(x), endpoint_ceiling=Z, K=h, R=3, L=len(word), c=str(c), first_non_native_input=first_failure, run_inputs=run_inputs, native_source=native, native_endpoint=actual[-1], native_trial=True)
