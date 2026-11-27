"""Complete dyadic reverse trees for four fixed tail maps; no word-length cutoff."""
import json
from fractions import Fraction as F
from pathlib import Path
from .exact import carry, residue, bits
from .exact import T
HERE = Path(__file__).resolve().parents[1] / 'assets'
TAILS = (('A2', 13, -15, 4, 2), ('A3', 13, -11, 4, 3), ('B2', 17, -75, 5, 2), ('B3', 17, -55, 5, 3))

def dyadic(x):
    d = x.denominator
    return d & d - 1 == 0

def backtree(r, maxzero):
    if not r < -1:
        raise RuntimeError('r < -1')
    found = []

    def visit(value, reverse_word, zeros):
        if not (value < -1 and dyadic(value)):
            raise RuntimeError('value < -1 and dyadic(value)')
        found.append((value, tuple(reversed(reverse_word))))
        odd = (2 * value - 1) / 3
        if dyadic(odd):
            visit(odd, reverse_word + (1,), zeros)
        if zeros < maxzero:
            visit(2 * value, reverse_word + (0,), zeros + 1)
    visit(r, (), 0)
    return found

def run_tail(label, a, b, m, e):
    s = 0
    reduced = a
    while reduced % 3 == 0:
        reduced //= 3
        s += 1
    gmax = -1
    while reduced * 2 ** s * 2 ** (gmax + 1) < 2 ** (m + 1):
        gmax += 1
    if not gmax >= 0:
        raise RuntimeError('gmax >= 0')
    r = F(2 * b - a, 2 ** (m + 1))
    tree = backtree(r, gmax)
    records = []
    greatest_bound = 0
    for value, word in tree:
        L, B = (len(word), sum(word))
        G = L - B
        k = 0
        while F(reduced * 2 ** s, 2 ** (m + 1)) * F(3, 2) ** k * 2 ** G < 1:
            D = B + k - s
            greatest_bound = max(greatest_bound, D)
            if D >= 2:
                slope = F(a, 2 ** m) * F(3 ** D, 2 ** (D + 1)) * F(2 ** L, 3 ** B)
                beta = value + slope
                if not (0 < slope < 1 and dyadic(slope) and dyadic(beta)):
                    raise RuntimeError('0 < slope < 1 and dyadic(slope) and dyadic(beta)')
                incoming = tuple([1] * D + [0] + [1] * e + [0] + [1, 1, 0])
                rr = residue(incoming)
                mod = 1 << len(incoming)
                if (slope * mod).denominator == 1 and (slope * rr + beta).denominator == 1:
                    n = rr + 256 * mod
                    y = slope * n + beta
                    if not (y.denominator == 1 and 0 < y < n):
                        raise RuntimeError('y.denominator == 1 and 0 < y < n')
                    x = n
                    for _ in range(D + 1):
                        x = T(x)
                    target = F(a * x + b, 2 ** m)
                    if not target.denominator == 1:
                        raise RuntimeError('target.denominator == 1')
                    check = int(y)
                    actual = []
                    for _ in word:
                        actual.append(check & 1)
                        check = T(check)
                    if not (tuple(actual) == word and check == target):
                        raise RuntimeError('tuple(actual) == word and check == target')
                    records.append(dict(D=D, next_depth=e, slope=str(slope), beta=str(beta), output_word=bits(word), source=n, output_source=int(y)))
            k += 1
    return dict(label=label, a=a, b=b, m=m, next_depth=e, reference=str(r), max_zero=gmax, tree=[dict(value=str(v), word=bits(w)) for v, w in tree], absolute_depth_bound=greatest_bound, records=records)
