"""Keep the entire original prefix in the residual arithmetic.

Reconstruct the four existing nested fixtures, and embed the even-clearing
countercontrol into one complete original A/G history. All outputs stay here.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from .arithmetic import data, residue, step, A, B, U, EI, GAMMA, full_trace, min_product, val, need, OUT
I = '1011010110110110110110110110110110110110110110110110111111001111100110110110100'
PRE = B + U * 65 + EI + U * 12
WHOLE = PRE + I

def make_source(word):
    b, unit = (residue(word), 2 ** len(word))
    lift = (6 - b) * pow(unit, -1, 103) % 103
    return b + (lift or 103) * unit

def price(xs, os, t):
    return F((xs[t] + 1) * 2 ** t, 3 ** os[t])

def main():
    L, O, C = data(WHOLE)
    Q = C + 10 * 2 ** L
    need((L, O) == (1032, 654) and val(Q, 3) == 1, '(L, O) == (1032, 654) and val(Q, 3) == 1')
    rows = []
    for q in (32, 64, 128, 256):
        n = make_source(WHOLE + '011' * q + '11111')
        xs, xo, xd = full_trace(n)
        m = A(xs[36])
        ys, yo, yd = full_trace(m)
        X0 = xs[L]
        need((X0 + 10) * 2 ** L == 3 ** O * n + Q, '(X0 + 10) * 2 ** L == 3 ** O * n + Q')
        need((X0 + 10) % 206 == 0 and val(X0 + 10, 3) == 1, '(X0 + 10) % 206 == 0 and val(X0 + 10, 3) == 1')
        u0 = (X0 + 10) // 206
        need(val(u0, 2) == 3 * q - 1, 'val(u0, 2) == 3 * q - 1')
        h, e = (q - 1, 3)
        v = u0 // (3 * 2 ** (3 * h + e - 1))
        need(v % 2 and v % 3, 'v % 2 and v % 3')
        ti, si = (L + 3 * h + e, L - 36 + 3 * h + e)
        J = 12 + h
        need(xs[ti] == 103 * 3 ** (2 * h + e) * v - 10, 'xs[ti] == 103 * 3 ** (2 * h + e) * v - 10')
        need(2 * (ys[si] + 1) == 3 ** (12 + 3 * h + e) * v + 1, '2 * (ys[si] + 1) == 3 ** (12 + 3 * h + e) * v + 1')
        modulus = 3 ** 653
        vr = Q // 3 * pow(206 * 2 ** (1031 + 3 * h + e), -1, modulus) % modulus
        need(v % modulus == vr, 'v % modulus == vr')
        rows.append(dict(q=q, h=h, e=e, J=J, ternary_v_w=2 * h + 1, v_mod3=v % 3, next_depth=val(ys[si] + 1, 2), same_pair=True, original_bits=n.bit_length()))
    w = 95505
    xx, yy = (206 * w - 10, 3 ** 12 * w - 1)
    tail, output = ('', '')
    for _ in range(23):
        tail += str(xx % 2)
        output += str(yy % 2)
        xx, yy = (step(xx), step(yy))
    n = make_source(WHOLE + tail)
    xs, xo, xd = full_trace(n)
    m = A(xs[36])
    ys, yo, yd = full_trace(m)
    need(0 < m < n and n % 103 == 6, '0 < m < n and n % 103 == 6')
    for i in range(22):
        need(str(xs[L + i] % 2) == tail[i], 'str(xs[L + i] % 2) == tail[i]')
        need(str(ys[L - 36 + i] % 2) == output[i], 'str(ys[L - 36 + i] % 2) == output[i]')
    need(output.startswith('0' * 18), "output.startswith('0' * 18)")
    ti, si = (L + 18, L - 36 + 18)
    need(206 * (ys[si] + 1) == 27 * (xs[ti] + 7), '206 * (ys[si] + 1) == 27 * (xs[ti] + 7)')
    need(val(ys[si] + 1, 2) == 0 and val(ys[si] + 1, 3) == 3, 'val(ys[si] + 1, 2) == 0 and val(ys[si] + 1, 3) == 3')
    need(min_product(WHOLE + tail[:18]) >= 1, 'min_product(WHOLE + tail[:18]) >= 1')
    Kx = price(xs, xo, len(PRE))
    Ky = price(ys, yo, si)
    need(Ky / Kx < F(1, 10), 'Ky / Kx < F(1, 10)')
    need(yd[si] == 0 and xd[len(PRE)] == 3, 'complete original full depths')
    need((len(xs)-1, len(ys)-1, n.bit_length()) == (6376,5998,1062), 'specified original trajectories')
    fixture = dict(source=str(n), companion=str(m), source_word=WHOLE + tail, tail_input=tail, tail_output=output[:22], terminal_input_time=ti, terminal_output_time=si, pole=-7, J=3, current_depth=0, full_D=yd[si], input_G_D=xd[len(PRE)], price_ratio=str(Ky / Kx), prefix_multiplier_min=str(min_product(WHOLE + tail[:18])), input_steps=len(xs) - 1, output_steps=len(ys) - 1, original_bits=n.bit_length(), scope='one complete convergent positive pair')
    result = dict(L=L, O=O, Q=str(Q), v3_Q=1, guard_modulus_power=653, nested_fixtures=rows, even_clearing_original=fixture)
    (OUT / 'original_guards.json').write_text(json.dumps(result, indent=2))
    print('full original guard checked:', rows)
    print('embedded even-clearing control:', {k: v for k, v in fixture.items() if k not in ('source', 'companion', 'source_word', 'price_ratio')})
    print('price_ratio', float(Ky / Kx))
if __name__ == '__main__':
    main()
