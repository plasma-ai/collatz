"""Separate cyclotomic content from partial numerical content at one slow level.

This tests the exact resultant divisor, not just a numerical size fit.
"""
from .checks import require
from math import gcd, isqrt
from pathlib import Path
import json
import sympy as sp
from .growing_span_probe import de_bruijn, local_stage

def check(row, selector):
    j = row['start_stage']
    k = row['span']
    m = isqrt(j)
    d = m + 8
    require(isqrt(j + k - 1) == m, 'stage_resultant_probe.py:20: isqrt(j + k - 1) == m')
    if selector == 'thue_morse':
        bits = [i.bit_count() % 2 for i in range(j, j + k)]
    else:
        order = max(1, (2 * m).bit_length())
        bits = de_bruijn(order)[j - m * m:j - m * m + k]
    so = 6 * d + 8
    pre = 7 * d + 13
    maximum = (3 ** (so + 1)).bit_length() - 1 - pre - 2
    even = maximum - (maximum - 2) % 6
    length, odds, e0, _ = local_stage([d, d + 1, d + 2, d + 3], even)
    ll, oo, e1, _ = local_stage([d, d + 2, d + 1, d + 3], even)
    require((ll, oo) == (length, odds), 'stage_resultant_probe.py:32: (ll, oo) == (length, odds)')
    delta_e = e1 - e0
    require(delta_e == -2 ** (2 * d + 2) * 3 ** (4 * d + 6), 'stage_resultant_probe.py:34: delta_e == -2 ** (2 * d + 2) * 3 ** (4 * d + 6)')
    q = 3 ** odds
    p = 2 ** length
    x = sp.Symbol('x')
    s = sp.Poly(sum((x ** i for i in range(k))), x, domain=sp.ZZ)
    b = sp.Poly(sum((bit * x ** (k - 1 - i) for i, bit in enumerate(bits))), x, domain=sp.ZZ)
    g = sp.gcd(s, b).monic()
    quotient = s.exquo(g)
    reduced = b.exquo(g)
    degree = int(g.degree())
    n = k - 1 - degree

    def homogeneous(poly, fixed_degree):
        return sum((int(poly.nth(i)) * q ** i * p ** (fixed_degree - i) for i in range(fixed_degree + 1)))
    eval_g = homogeneous(g, degree)
    eval_q = homogeneous(quotient, n)
    eval_r = homogeneous(reduced, n)
    period_a = q ** k - p ** k
    period_e = eval_g * (e0 * eval_q + delta_e * eval_r)
    actual = gcd(period_a, period_e)
    require(actual == row['coprime_three_content'], "stage_resultant_probe.py:55: actual == row['coprime_three_content']")
    require(actual % eval_g == 0, 'stage_resultant_probe.py:56: actual % eval_g == 0')
    residual = actual // eval_g
    at_one = gcd(q - p, e0 * int(quotient.eval(1)) + delta_e * int(reduced.eval(1)))
    resultant = 1 if n == 0 else abs(int(sp.resultant(quotient, reduced)))
    require(1 <= resultant <= k ** n, 'stage_resultant_probe.py:60: 1 <= resultant <= k ** n')
    require(at_one * resultant % residual == 0, 'stage_resultant_probe.py:61: at_one * resultant % residual == 0')
    require(residual <= (q - p) * k ** n, 'stage_resultant_probe.py:62: residual <= (q - p) * k ** n')
    return dict(start_stage=j, span=k, selector=selector, bits=bits, cyclotomic_degree=degree, formal_factor_bits=eval_g.bit_length(), residual_content=residual, at_one_divisor=at_one, resultant=resultant, quotient_degree=n, full_content_bits=actual.bit_length())
