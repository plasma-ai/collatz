"""Exact redistribution first tests on the resonant five-block controls."""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(50000)

OUT = Path(__file__).resolve().parents[1] / 'output'


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def compositions(total, count):
    if count == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, count - 1):
                yield (first,) + tail


def carry(word):
    n, scale = 0, 1
    for e in word:
        n = 3*n + scale
        scale <<= e
    return n


def orbit(word, d):
    D = (1 << sum(word)) - 3**len(word)
    n = d*carry(word)
    if n % D:
        return None
    x = n//D
    if x <= 0:
        return None
    X = []
    for e in word:
        X.append(x)
        q, r = divmod(3*x + d, 1 << e)
        need(not r and q % 2, 'literal target edge')
        x = q
    need(x == X[0], 'closure')
    return X


def source(h, B):
    E = B-h+1
    a, b, c = 3**h, 1 << B, 3**h - (1 << h)
    C = c*sum(a**(4-i)*b**i for i in range(5))
    D = (1 << (5*B+4)) - 3**(5*h)
    G = gcd(D, C)
    d = D//G
    w = ((1,)*(h-1)+(E,))*4+(1,)*(h-1)+(E+4,)
    need(carry(w) == C, 'source carry')
    X = orbit(w, d)
    need(X is not None, 'source admission')
    return w, d, X, G


def test(h, B):
    w, d, X, G = source(h, B)
    K, M = len(w), max(X)
    c = 3**h - (1 << h)
    D = (1 << sum(w)) - 3**K
    need(G == 5*gcd(D, c), 'full source conductor formula')
    accepted = []
    for offsets in compositions(4, 5):
        tw = tuple(e for s in offsets for e in ((1,)*(h-1)+(B-h+1+s,)))
        Y = orbit(tw, d)
        if Y is None:
            continue
        period = len(set(Y))
        need(K % period == 0, 'primitive target period')
        accepted.append(dict(offsets=offsets, period=period,
                             max_ratio=str(Fraction(max(Y), M)),
                             useful=(period, max(Y)) < (K, M),
                             min_over_forcing=str(Fraction(min(Y), d))))
    return dict(h=h, B=B, K=K, A=sum(w), G=str(G),
                source_min_floor=min(X)//d, admitted=accepted,
                count=len(accepted), useful=sum(x['useful'] for x in accepted))


def main():
    samples = [(3, 5), (11, 17), (25, 39), (73, 115), (121, 191), (1769, 2803)]
    data = [test(h, B) for h, B in samples]
    (OUT/'block_redistribution.json').write_text(json.dumps(data, indent=2)+'\n')
    for row in data:
        print({key: row[key] for key in ('h', 'B', 'K', 'A', 'G', 'count', 'useful')})
        print([(x['offsets'], x['period'], float(Fraction(x['max_ratio'])))
               for x in row['admitted'] if x['useful']][:5])


if __name__ == '__main__':
    main()
