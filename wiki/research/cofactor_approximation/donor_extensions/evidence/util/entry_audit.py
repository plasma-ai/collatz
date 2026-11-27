"""Independent literal-fraction replay, trap test, and sharper price first test."""

from common import require, OUTPUT
from fractions import Fraction as F
import json
from entries import entry

HERE = OUTPUT


def literal(A, D):
    x = F(A, 3**D) - 1
    a = b = 0
    while x.denominator != 1:
        if x == F(-2, 3):
            return dict(kind='trap', a=a, b=b)
        residue = x.numerator * pow(x.denominator, -1, 4) % 4
        if residue % 2:
            x = (3 * x + 1) / 2
            a += 1
            b += 1
        elif residue == 0:
            x = 3 * x / 4
            a += 1
            b += 2
        else:
            x = (x - 2) / 4
            b += 2
        require(x > -1, 'x > -1')
    return dict(kind='integer', m=x.numerator, a=a, b=b)


checked = 0
for A in range(1, 64, 2):
    if A % 3 == 0:
        continue
    for D in range(1, 21):
        exact = literal(A, D)
        fast = entry(A, D)
        for k in exact:
            require(exact[k] == fast[k], 'exact[k] == fast[k]')
        if A > 1:
            require(exact['kind'] == 'integer', "exact['kind'] == 'integer'")
            height = max(A, 3**D).bit_length()
            require(exact['b'] <= D * (height + 4), "exact['b'] <= D * (height + 4)")
        else:
            require(
                (exact['kind'] == 'trap') == (D in [1, 2]),
                "(exact['kind'] == 'trap') == (D in [1, 2])",
            )
        checked += 1
print(f'Independent Fraction replays: {checked}; exactly A=1,D=1,2 trap.', flush=True)
maximum = None
counter = []
for A in [5, 7, 11, 13, 17, 19, 23, 25, 31, 37, 41, 43, 47, 53, 55, 59, 61, 65, 205]:
    for D in range(1, 513):
        en = entry(A, D)
        require(en['kind'] == 'integer', "en['kind'] == 'integer'")
        m = en['m']
        if maximum is None or m > maximum['m']:
            maximum = dict(A=A, D=D, m=int(m), b=en['b'])
        if m > A:
            counter.append(dict(A=A, D=D, m=int(m), b=en['b']))
            print('Sharper-price counterexample ' + json.dumps(counter[-1]), flush=True)
            break
    if counter:
        break
print('largest entry seen ' + json.dumps(maximum), flush=True)
for row in counter:
    require(
        literal(row['A'], row['D'])['m'] == row['m'],
        "literal(row['A'], row['D'])['m'] == row['m']",
    )
    x = F(row['A'], 3 ** row['D']) - 1
    word = []
    while x.denominator != 1:
        residue = x.numerator * pow(x.denominator, -1, 4) % 4
        if residue % 2:
            word.append('o')
            x = (3 * x + 1) / 2
        elif residue == 0:
            word.append('u')
            x = 3 * x / 4
        else:
            word.append('p')
            x = (x - 2) / 4
    row['word'] = ''.join(word)
    print('Independent counterexample word ' + row['word'], flush=True)
for start, multiplier, sign, end in [
    (F(5, 3), 3, -1, 2),
    (F(11, 3), 3, -1, 5),
    (F(207, 5), 5, 1, 104),
    (F(107, 5), 5, 1, 54),
]:
    require(
        start.numerator % 2 == 1 and (multiplier * start + sign) / 2 == end,
        'start.numerator % 2 == 1 and (multiplier * start + sign) / 2 == end',
    )
print(
    'Native rational-entry controls: 5/3 -> 2, 11/3 -> 5; 207/5 -> 104, 107/5 -> 54.',
    flush=True,
)
(HERE / 'entry_audit.json').write_text(
    json.dumps(dict(replays=checked, maximum=maximum, counter=counter), indent=2) + '\n'
)

require(checked == 420, 'Fraction comparison domain')
require(
    len(counter) == 1
    and (counter[0]['A'], counter[0]['D'], counter[0]['m'], counter[0]['b'])
    == (5, 33, 10, 57),
    'sharper-height counterexample',
)
