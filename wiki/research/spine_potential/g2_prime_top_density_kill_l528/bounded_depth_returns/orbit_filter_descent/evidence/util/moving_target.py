"""Complete dyadic tests for each specified later transformed target."""
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from .exact import carry, residue, bits
from .exact import T
HERE = Path(__file__).resolve().parents[1] / 'assets'

def dyadic(z):
    q = z.denominator
    return q & q - 1 == 0

def test(depths, e):
    incoming = tuple((b for d in depths for b in [1] * d + [0]))
    K, A = (len(incoming), sum(incoming))
    Z = K - A
    constant = F(17 * carry(incoming), 2 ** (K + 5)) - F(75 if e == 2 else 55, 32)
    lead = F(17 * 3 ** A, 2 ** (K + 5))
    ref = constant - lead
    tail = tuple([1] * e + [0, 1, 1, 0])
    full = incoming + tail
    rr = residue(full)
    mod = 1 << len(full)
    todo = [(ref, 0, 0, ())]
    examined = 0
    best = None
    while todo:
        val, B, G, rev = todo.pop()
        examined += 1
        L = B + G
        slope = lead * F(2 ** L, 3 ** B)
        if slope < 1:
            beta = val + slope
            if not (dyadic(slope) and dyadic(beta)):
                raise RuntimeError('dyadic(slope) and dyadic(beta)')
            if (slope * mod).denominator == 1 and (slope * rr + beta).denominator == 1:
                n = rr + 256 * mod
                y = slope * n + beta
                if not 0 < y < n:
                    raise RuntimeError('0 < y < n')
                if 0 < y < n:
                    if not y.denominator == 1:
                        raise RuntimeError('y.denominator == 1')
                    x = n
                    for _ in incoming:
                        x = T(x)
                    target = F(17 * x - (75 if e == 2 else 55), 32)
                    if not target.denominator == 1:
                        raise RuntimeError('target.denominator == 1')
                    word = tuple(reversed(rev))
                    z = int(y)
                    for b in word:
                        if not z & 1 == b:
                            raise RuntimeError('z & 1 == b')
                        z = T(z)
                    if not z == target:
                        raise RuntimeError('z == target')
                    best = dict(slope=str(slope), beta=str(beta), word=bits(word), source=n, output_source=int(y), target=int(target))
                    break
        if G < Z:
            todo.append((2 * val, B, G + 1, rev + (0,)))
        odd = (2 * val - 1) / 3
        if B < A and dyadic(odd):
            todo.append((odd, B + 1, G, rev + (1,)))
    return dict(depths=depths, next=e, examined=examined, repair=best)

def main():
    out = []
    for D in (5, 6, 8):
        for t in range(0, 8):
            rows = [test((D,) + ds, e) for ds in itertools.product((2, 3), repeat=t) for e in (2, 3)]
            record = dict(D=D, tail_returns=t, total=len(rows), covered=sum((r['repair'] is not None for r in rows)), states=sum((r['examined'] for r in rows)), first_repairs=[r for r in rows if r['repair'] is not None][:2], failures=[dict(depths=r['depths'], next=r['next']) for r in rows if r['repair'] is None])
            out.append(record)
    return out
