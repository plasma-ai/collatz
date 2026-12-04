"""Exact phase-separation controls; rational spacing is explicitly distinguished."""
from fractions import Fraction as F
import json
from pathlib import Path

from checks import require
from signed_tests import rational, val

BASE = Path(__file__).resolve().parents[1]


def fixture(name, q, m, c):
    require(all(Q & (Q-1) == 0 for Q in q), 'dyadic fixture alphabet')
    word = [Q.bit_length()-1 for Q in q]
    x = rational(q, m, c)
    r = len(q)
    integer = all(t.denominator == 1 for t in x)
    require(len(set(x)) == r, 'distinct actual phase values')
    failures = 0
    for i in range(r):
        for j in range(i):
            length = E = 0
            while length < r and word[(i+length)%r] == word[(j+length)%r]:
                E += word[(i+length)%r]
                length += 1
            require(length < r, 'primitive cyclic factor labels')
            start = x[i]-x[j]
            end = x[(i+length)%r]-x[(j+length)%r]
            require(2**E*end == m**length*start, 'exact affine prefix difference')
            require(val(start, 2) >= E+1, 'dyadic prefix precision')
            require(val(end, 2) == min(word[(i+length)%r], word[(j+length)%r]),
                    'first different letter gives exact valuation')
            if integer:
                require((end/(2*m**length)).denominator == 1, 'ordinary integer endpoint divisibility')
                require(abs(end) >= 2*m**length, 'ordinary integer spacing')
            elif abs(end) < 2*m**length:
                failures += 1
    length = 0
    while 2*m**length <= max(x)-min(x):
        length += 1
    distinct = len({tuple(word[(i+j)%r] for j in range(length)) for i in range(r)})
    if integer:
        require(distinct == r, 'integer factors distinct at separation length')
    if c == 1:
        for i in range(r):
            walk = [F(1)]
            for j in range(length):
                walk.append(walk[-1]*m/q[(i+j)%r])
            require(max(walk)/min(walk) <= max(x)/min(x)*(1+F(1,m)/min(x))**length,
                    'exact multiplicative form of the walk range bound')
    return dict(name=name, integral=integer, phases=list(map(str,x)),
                length=length, distinct_factors=distinct, rational_spacing_failures=failures)


def main():
    data = [fixture(*f) for f in [
        ('terminal', [4], 3, 1), ('rat_19_5', [2,2,8], 3, 1),
        ('rat_5_7', [2,8], 3, 1), ('plus5_13', [2,2,32], 5, 1),
        ('plus5_17', [2,8,8], 5, 1), ('minus3_1', [2], 3, -1),
        ('minus3_5', [2,4], 3, -1), ('minus3_17', [2,2,2,4,2,2,16], 3, -1)]]
    require(data[2]['rational_spacing_failures'] > 0, '5/7 refutes rational integer-spacing substitution')
    (BASE/'output'/'phase_separation.json').write_text(json.dumps(data, indent=2)+'\n')
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
