"""Signed unit-carry evolution after a binary source deletion separates words."""

import json
from pathlib import Path
from util.source_cells import step


def run(m, d=3, b=1, steps=80):
    low = m - (1 << m.bit_length() - 1)
    X, Y = (m, low)
    A = B = 0
    C = D = 0
    E = m - low
    p = q = 0
    e = E
    first_negative = None
    first_zero = None
    rows = []
    for s in range(steps):
        XX, a = step(X, d, b)
        YY, c = step(Y, d, b)
        h = min(p + a, q + c)
        numerator = d * e + b * ((1 << p) - (1 << q))
        if not numerator % (1 << h) == 0:
            raise AssertionError('numerator % (1 << h) == 0')
        ee = numerator >> h
        pp, qq = (p + a - h, q + c - h)
        EE = d * E + b * ((1 << A) - (1 << B))
        C = d * C + b * (1 << A)
        D = d * D + b * (1 << B)
        A += a
        B += c
        if not EE == d ** (s + 1) * (m - low) + C - D:
            raise AssertionError('EE == d ** (s + 1) * (m - low) + C - D')
        if not EE == (XX << A) - (YY << B):
            raise AssertionError('EE == (XX << A) - (YY << B)')
        if not ee == (XX << pp) - (YY << qq):
            raise AssertionError('ee == (XX << pp) - (YY << qq)')
        if not ee << min(A, B) == EE:
            raise AssertionError('ee << min(A, B) == EE')
        if not min(pp, qq) == 0:
            raise AssertionError('min(pp, qq) == 0')
        row = dict(t=s + 1, X=XX, Y=YY, A=A, B=B, p=pp, q=qq, e=ee)
        if ee < 0 and first_negative is None:
            first_negative = row
        if ee == 0 and first_zero is None:
            if not (pp == qq == 0 and XX == YY):
                raise AssertionError('pp == qq == 0 and XX == YY')
            first_zero = row
        if s < 5:
            rows.append(row)
        X, Y, p, q, e, E = (XX, YY, pp, qq, ee, EE)
    return dict(
        m=m,
        lower=low,
        mult=d,
        add=b,
        first_negative=first_negative,
        first_zero=first_zero,
        initial=rows,
        steps_checked=steps,
    )


out = {
    'literal': [run(m) for m in [27, 1723519, 6649279, 8400511, 10383226991]],
    'native_controls': [
        run(m, d, b) for d, b, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]
    ],
}
if out['literal'][0]['first_negative'] != dict(
    t=7, X=121, Y=1, A=9, B=16, p=0, q=7, e=-7
):
    raise AssertionError('stated signed-carry counterexample')
pass
for r in out['literal']:
    pass
pass
