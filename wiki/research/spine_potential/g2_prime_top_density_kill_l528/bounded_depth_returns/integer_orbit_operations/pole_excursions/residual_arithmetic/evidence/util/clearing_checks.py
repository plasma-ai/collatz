"""Countercontrols and exact ternary identities at the residual poles."""
from fractions import Fraction as F
from pathlib import Path
import json
from .negative_tree import step, p3
from .arithmetic import need, OUT

def val(n, p):
    if not n:
        return None
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def main():
    examples = []
    for jj in range(12, 61):
        for e, cs in ((1, -5), (2, -7), (3, -10)):
            j, c = (jj, F(cs) - F(103, 3 ** jj))
            ins = ''
            for z in range(1, 8 * jj + 1):
                oldj, oldc = (j, c)
                j, c, bit = step(j, c, 0)
                ins += str(bit)
                if c.denominator == 1 and oldc.denominator > 1 and (j > 0):
                    modulus = 2 ** (z + 2)
                    w = pow(3 ** (jj + e - 1), -1, modulus)
                    x0 = 103 * 3 ** (e - 1) * w + cs
                    y0 = (3 ** (jj + e - 1) * w - 1) // 2
                    x, y = (x0, y0)
                    states = []
                    jx, cx = (jj, F(cs) - F(103, 3 ** jj))
                    for i, b in enumerate(ins):
                        need(x % 2 == int(b) and y % 2 == 0, 'x % 2 == int(b) and y % 2 == 0')
                        need(y + 1 == p3(jx) * (x - cx) / 206, 'y + 1 == p3(jx) * (x - cx) / 206')
                        need(val(cx.denominator, 3) == max(0, jx - val(y + 1, 3)), 'val(cx.denominator, 3) == max(0, jx - val(y + 1, 3))')
                        jx, cx, _ = step(jx, cx, 0)
                        x, y = (T(x), T(y))
                    need(y % 2 == 0 and y + 1 == p3(j) * (x - c) / 206, 'y % 2 == 0 and y + 1 == p3(j) * (x - c) / 206')
                    need(val(y + 1, 3) >= j, 'val(y + 1, 3) >= j')
                    examples.append(dict(J=jj, e=e, zeros=z, input=ins, terminal_J=j, prior_pole=str(oldc), prior_J=oldj, pole=str(c), w=str(w), x=str(x0), y=str(y0), end_x=str(x), end_y=str(y), end_depth=val(y + 1, 2), end_ternary=val(y + 1, 3)))
                    break
                if j <= 0:
                    break
    j = 12
    c = F(-5) - F(103, 3 ** j)
    j1, c1, e = step(j, c, 0)
    need(e == 0 and j1 == 12 and (c1.denominator == 3 ** 11), 'e == 0 and j1 == 12 and (c1.denominator == 3 ** 11)')
    u = '110'
    v = '11110111000'
    J = 12
    x = -5
    y = -17
    a = p3(J) / 206
    c = x - (y + 1) / a
    c0 = c
    for i in range(33):
        e, f = (int(u[i % 3]), int(v[i % 11]))
        need(x % 2 == e and y % 2 == f, 'x % 2 == e and y % 2 == f')
        x, y = (T(x), T(y))
        J, c, _ = step(J, c, f)
        a = p3(J) / 206
        need(c == x - (y + 1) / a, 'c == x - (y + 1) / a')
    need(x == -5 and y == -17 and (J == 11), 'x == -5 and y == -17 and (J == 11)')
    need(c == -5 + F(3296, 3 ** 11), 'c == -5 + F(3296, 3 ** 11)')
    result = dict(denominator_cancellation={'J': 12, 'pole': str(c0), 'separate_local_pole': str(F(-5) - F(103, 3 ** 12)), 'next_pole': str(c1), 'next_denominator': c1.denominator}, return_count=len(examples), even_clearings=examples, cost_matched_formal={'input_period': u, 'output_period': v, 'initial_J': 12, 'initial_pole': str(c0), 'J_after_33': 11, 'pole_after_33': str(c), 'pole_at_33k': '-5+3296*3^k/3^12', 'scope': 'formal branch histories and arbitrary finite ordinary lifts; no divergent integer pair'})
    (OUT / 'clearing_checks.json').write_text(json.dumps(result, indent=2))
    print('even-step integer clearings with J>0:', len(examples), 'of', 49 * 3)
    print('first cases:', examples[:3])
    print('formal matching:', result['cost_matched_formal'])
if __name__ == '__main__':
    main()
