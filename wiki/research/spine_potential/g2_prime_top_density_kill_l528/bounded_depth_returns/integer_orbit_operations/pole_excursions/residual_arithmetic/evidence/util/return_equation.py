"""Exact endpoint equation, zero-run valuation law, and a paid expanding return.

Finite checks support the derivations in attack.md; no exit supplier is asserted.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from .negative_tree import step, p3
from .arithmetic import need, OUT
from .arithmetic import val
from .original_guards import WHOLE, PRE, make_source, data, A, min_product, GAMMA

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def trace(n, L):
    xs, os = ([n], [0])
    for _ in range(L):
        os.append(os[-1] + xs[-1] % 2)
        xs.append(T(xs[-1]))
    return (xs, os)

def affine(w, q, r):
    a, b = (F(1), F(0))
    for bit in w:
        if bit == '1':
            a, b = (q * a / 2, (q * b + r) / 2)
        else:
            a, b = (a / 2, b / 2)
    return (a, b)

def main():
    v = '110' + '1' * 8 + '0' + '1' * 24
    j, c = (12, F(-10))
    u = ''
    poles = [str(c)]
    for f in v:
        j, c, e = step(j, c, int(f))
        u += str(e)
        need(c <= -1, 'c <= -1')
        poles.append(str(c))
    need(u == '011111110101100110010110010111110111', 'stated input return word')
    need(v == '110111111110111111111111111111111111', 'stated output return word')
    need((j, c) == (22, F(-10)), '(j, c) == (22, F(-10))')
    L, O, C = data(u)
    ll, Fodd, Cout = data(v)
    need((L, O, Fodd) == (36, 24, 34), '(L, O, Fodd) == (36, 24, 34)')
    E = Cout + 2 ** L - 3 ** Fodd
    lhs = -10 * 3 ** O + C + 10 * 2 ** L
    need(lhs * 3 ** j == 206 * E, 'lhs * 3 ** j == 206 * E')
    need(val(E, 3) == 24, 'val(E, 3) == 24')
    need(3 ** O > 2 ** L, '3 ** O > 2 ** L')
    n = make_source(WHOLE + u + '0111')
    xs, xo = trace(n, len(WHOLE) + L + 4)
    m = A(xs[36])
    ys, yo = trace(m, len(WHOLE) + L + 4 - 36)
    need(0 < m < n, '0 < m < n')
    for i, (e, f) in enumerate(zip(u, v)):
        need(xs[len(WHOLE) + i] % 2 == int(e), 'xs[len(WHOLE) + i] % 2 == int(e)')
        need(ys[len(WHOLE) - 36 + i] % 2 == int(f), 'ys[len(WHOLE) - 36 + i] % 2 == int(f)')
    ti, si = (len(WHOLE) + L, len(WHOLE) + L - 36)
    need(206 * (ys[si] + 1) == 3 ** 22 * (xs[ti] + 10), '206 * (ys[si] + 1) == 3 ** 22 * (xs[ti] + 10)')
    need(min_product(WHOLE + u) >= 1, 'min_product(WHOLE + u) >= 1')
    Kx = F((xs[len(PRE)] + 1) * 2 ** len(PRE), 3 ** xo[len(PRE)])
    Ky = F((ys[si] + 1) * 2 ** si, 3 ** yo[si])
    need(Ky / Kx < F(1, 10), 'Ky / Kx < F(1, 10)')
    even = []
    for J in (5, 12, 40, 120):
        c = F(-20) + F(206, 3 ** J)
        j1, c1, e = step(J, c, 0)
        need((j1, c1, e) == (J, F(-10), 0), '(j1, c1, e) == (J, F(-10), 0)')
        x, y = (412 * 3 - 20, 2 * 3 ** J * 3 - 2)
        need(y + 1 == p3(J) * (x - c) / 206, 'y + 1 == p3(J) * (x - c) / 206')
        need(x % 2 == y % 2 == 0 and T(y) % 2 == 0, 'x % 2 == y % 2 == 0 and T(y) % 2 == 0')
        need(T(y) + 1 == p3(J) * (T(x) + 10) / 206, 'T(y) + 1 == p3(J) * (T(x) + 10) / 206')
        even.append(dict(J=J, old_pole=str(c), new_pole=str(c1), input=x, output=str(y)))
    tests = 0
    for z in range(1, 301):
        hz = val(2 ** z - 1, 3)
        expected = 0 if z % 2 else 1 + val(z, 3)
        need(hz == expected, 'hz == expected')
        for b in range(0, 15):
            for unit in (1, 2, 4, 5, 7, 8):
                zv = 3 ** b * unit
                got = val(zv + 2 ** z - 1, 3)
                if b != hz:
                    need(got == min(b, hz), 'got == min(b, hz)')
                tests += 1
    controls = {}
    for q, r in ((3, 1), (3, -1), (5, 1)):
        au, bu = affine(u, q, r)
        av, bv = affine(v, q, r)
        aj, ak = (p3(12) / 206, p3(22) / 206)
        linear = av * aj - ak * au
        constant = av * (10 * aj - 1) + bv - ak * bu - (10 * ak - 1)
        controls[f'{q}x{r:+d}'] = dict(linear=str(linear), constant=str(constant))
    need(controls['3x+1'] == dict(linear='0', constant='0'), "controls['3x+1'] == dict(linear='0', constant='0')")
    need(controls['3x-1']['constant'] != '0', "controls['3x-1']['constant'] != '0'")
    need(controls['5x+1']['linear'] != '0', "controls['5x+1']['linear'] != '0'")
    need(controls['3x-1']['constant'] == '16765261438433511072863/1769526525952', 'exact signed residual')
    need(controls['5x+1']['linear'] == '19216807395279407501220703125/884763262976', 'exact five multiplier residual')
    result = dict(return_word={'input': u, 'output': v, 'length': L, 'input_weight': O, 'output_weight': Fodd, 'start_J': 12, 'end_J': j, 'pole': -10, 'input_multiplier': str(F(3 ** O, 2 ** L)), 'all_poles_negative': True, 'E_output_v3': val(E, 3), 'last_output_burst': 24, 'original_source': str(n), 'original_companion': str(m), 'original_price_ratio': str(Ky / Kx), 'full_prefix_min': str(min_product(WHOLE + u))}, arbitrary_even_clearing=even, zero_run_checks=tests, controls=controls, scope='finite ordinary histories; no cofinal return or infinite source')
    (OUT / 'return_equation.json').write_text(json.dumps(result, indent=2))
    print('expanding return:', {k: v for k, v in result['return_word'].items() if k not in ('original_source', 'original_companion', 'original_price_ratio')})
    print('zero-run checks:', tests, 'and four arbitrary-J even-clearing controls')
    print('controls:', controls)
if __name__ == '__main__':
    main()
