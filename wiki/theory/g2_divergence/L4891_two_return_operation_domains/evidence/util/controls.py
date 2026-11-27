"""Sign and multiplier controls for the actual return operations."""

from fractions import Fraction as F
from pathlib import Path
import json
from util.operations import T, history, operation, verify_operation

HERE = Path(__file__).resolve().parent


def cycle(source, multiplier, sign, length):
    x, C, r, word, values = (source, 0, 0, '', [source])
    for t in range(length):
        e = x % 2
        word += str(e)
        if e:
            C = multiplier * C + sign * 2**t
            r += 1
        x = (multiplier * x + sign) // 2 if e else x // 2
        values.append(x)
    if not x == source:
        raise AssertionError('failed: x == source')
    D = 2**length - multiplier**r
    if not (F(C, D) == source and D * source - C == 0):
        raise AssertionError('failed: F(C, D) == source and D * source - C == 0')
    return dict(
        multiplier=multiplier,
        sign=sign,
        values=values,
        word=word,
        L=length,
        r=r,
        C=C,
        D=D,
        M=0,
    )


minus = cycle(5, 3, -1, 3)
quinary = cycle(1, 5, 1, 5)
h, rows, loops = history(267)
loop = next((w for w in loops if (w['t'], w['L']) == (5, 5)))
if not loop['kappa'] == F(13, 23):
    raise AssertionError("failed: loop['kappa'] == F(13, 23)")
new_h = operation(h, loop, 'delete')
if not (new_h == 37 and 2 * new_h + 1 == 75):
    raise AssertionError('failed: new_h == 37 and 2 * new_h + 1 == 75')
verify_operation(F(h), new_h, loop, 'delete')
if not T(75) == rows[5]['x'] == 113:
    raise AssertionError("failed: T(75) == rows[5]['x'] == 113")
x = 267
for _ in range(5):
    x = T(x)
if not x == 226 < 267:
    raise AssertionError('failed: x == 226 < 267')
result = dict(
    minus_cycle=minus,
    quinary_cycle=quinary,
    positive_return=dict(
        n=267,
        h=133,
        t=5,
        L=5,
        r=2,
        kappa='13/23',
        new_h=37,
        new_n=75,
        first_known_lower_iterate=226,
    ),
)
print(json.dumps(result))
