"""Signed native construction of complete unary components and unequal sibling ages.
All source congruences, signed corrections and predecessor exclusions are checked.
The finite search cap is an error, never a mathematical exclusion."""

from fractions import Fraction
from .common import require

def T(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def ceildiv(a, b):
    return -(-a // b)

def imbalance(n):
    v = 32 * 3 ** n - 1
    sibling = 3 * v + 1
    Y = 1 << sibling.bit_length()
    require(sibling < Y <= 2 * sibling, 'certificate obligation')
    require(sibling % 3 == 1 and sibling % 2 == 0, 'certificate obligation')
    require(2 * sibling >= Y, 'certificate obligation')
    path = [2 ** (n + 5 - i) * 3 ** i - 1 for i in range(n + 6)]
    require(path[n] == v, 'certificate obligation')
    require(path[-1] >= Y, 'certificate obligation')
    require(all((0 < x < Y for x in path[:n + 1])), 'certificate obligation')
    require(all((T(a) == b for a, b in zip(path, path[1:]))), 'certificate obligation')
    require(T(v) == T(sibling), 'certificate obligation')
    return dict(n=n, q=Y.bit_length() - 1, Y=Y, source=path[0], odd=v, even=sibling, odd_height_at_least=n, even_height=0, guaranteed_exit_by=n + 5)

def pure_cell(n, a=3):
    """An exact rotation cell with both the initial and final high bands."""
    cuts = {Fraction(1, a), Fraction(1, 2), Fraction(2, a), Fraction(1)}
    pa = 1
    for i in range(1, n + 2):
        d = 1 << i
        while a * pa < d:
            pa *= a
        require(d <= a * pa and pa < d, 'certificate obligation')
        cuts.add(Fraction(pa, d))
    cuts = sorted(cuts)
    candidates = []
    for lo, hi in zip(cuts, cuts[1:]):
        if lo < Fraction(2, a):
            continue
        t = (lo + hi) / 2
        num, den = (t.numerator * (1 << n), t.denominator)
        while num >= den:
            den *= a
        if 2 * num > den:
            candidates.append((hi - lo, lo, hi, t))
    require(candidates, 'certificate obligation')
    _, lo, hi, t = max(candidates)
    word = []
    for _ in range(n):
        if t < Fraction(1, 2):
            word.append('E')
            t *= 2
        else:
            word.append('O')
            t *= Fraction(2, a)
        require(Fraction(1, a) < t < 1, 'certificate obligation')
    require(Fraction(1, 2) < t < 1, 'certificate obligation')
    require('E' * a.bit_length() not in ''.join(word), 'certificate obligation')
    return (''.join(word), lo, hi)

def unary_component(n, a=3, c=1):
    require(a >= 3 and a % 2 and (c in (-1, 1)), 'certificate obligation')
    word, lo, hi = pure_cell(n, a)
    P, Q, C = (1, 1, 0)
    rows = []
    for letter in word:
        rows.append((P, Q, C, letter))
        if letter == 'E':
            P, C = (2 * P, 2 * C)
        else:
            P, C, Q = (2 * P, 2 * C + c * Q, a * Q)
    rows.append((P, Q, C, 'L'))
    M = a * Q
    r = C * pow(P, -1, M) % M
    if r % 2 == 0:
        r += M
    modulus = 2 * M
    require(r % 2 and (P * r - C) % (a * Q) == 0, 'certificate obligation')
    q = 1
    while True:
        Y = 1 << q
        lower, upper = (max(ceildiv(2 * Y, a), ceildiv(2 * Y - c, a)), Y - 1)
        for pp, qq, cc, letter in rows:
            if letter == 'E':
                lower = max(lower, ceildiv(Y * qq + a * cc, a * pp))
                upper = min(upper, (Y * qq + 2 * cc - 1) // (2 * pp))
            else:
                lower = max(lower, ceildiv(Y * qq + 2 * cc, 2 * pp))
                upper = min(upper, (Y * qq + cc - 1) // pp)
        source = r + modulus * ceildiv(lower - r, modulus)
        if source <= upper:
            break
        q += 1
        require(q <= 10 * n + 100, 'certificate obligation')
    path = [(pp * source - cc) // qq for pp, qq, cc, _ in rows]
    require(all(((pp * source - cc) % qq == 0 for pp, qq, cc, _ in rows)), 'certificate obligation')
    require(len(set(path)) == n + 1, 'certificate obligation')
    require(path[0] % 2 and T(path[0], a, c) >= Y, 'certificate obligation')
    require(all((Y <= a * x and 0 < x < Y for x in path)), 'certificate obligation')
    for i, v in enumerate(path):
        predecessors = []
        if 2 * v < Y:
            predecessors.append(2 * v)
        if (2 * v - c) % a == 0:
            u = (2 * v - c) // a
            if 0 < u < Y:
                require(u % 2 and T(u, a, c) == v, 'certificate obligation')
                predecessors.append(u)
        expected = [path[i + 1]] if i < n else []
        require(predecessors == expected, (n, i, v, predecessors, expected))
    return dict(a=a, c=c, length=n, q=q, Y=Y, root=path[0], exit=T(path[0], a, c), leaf=path[-1], nodes=n + 1, word=word, modulus=modulus, residue=r, pure_cell=[[lo.numerator, lo.denominator], [hi.numerator, hi.denominator]], original_source_interval=[lower, upper], ancestor_path=path)
