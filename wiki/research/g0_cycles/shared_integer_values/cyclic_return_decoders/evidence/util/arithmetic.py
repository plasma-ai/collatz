"""Exact word arithmetic and actual two-sheet return constructions."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def core6(n):
    n = abs(n)
    for p in (2, 3):
        while n and n % p == 0:
            n //= p
    return n


def unit6(q):
    q = F(q)
    return q > 0 and core6(q.numerator) == core6(q.denominator) == 1


def numerator(word):
    c = s = 0
    for e in word:
        require(isinstance(e, int) and e > 0, "positive integer exponent")
        c = 3*c + 2**s
        s += e
    return c


def apply_word(x, word, m=3, c=1):
    x = F(x)
    for e in word:
        x = (m*x+c)/2**e
    return x


def cycle(word, m=3, c=1):
    s = n = 0
    for e in word:
        require(e >= 1, "positive word")
        n = m*n + 2**s
        s += e
    d = 2**s-m**len(word)
    require(d != 0, "nonzero closure denominator")
    x = F(c*n, d)
    first = x
    values = []
    for e in word:
        values.append(x)
        x = (m*x+c)/2**e
    require(x == first, "literal closure")
    return values


def decode(n, k, total):
    if n < 1 or k < 1 or total < k:
        return None
    word = []
    for remaining in range(k, 1, -1):
        diff = n-3**(remaining-1)
        if diff <= 0:
            return None
        e = (diff & -diff).bit_length()-1
        if e < 1:
            return None
        word.append(e)
        n = diff >> e
    last = total-sum(word)
    if n != 1 or last < 1:
        return None
    return word+[last]


def targets(k, total):
    for cuts in combinations(range(1, total), k-1):
        marks = (0,)+cuts+(total,)
        word = [b-a for a, b in zip(marks, marks[1:])]
        yield word, numerator(word)


def compose(maps):
    k = total = c = 0
    for length, exponent, force in maps:
        c = 3**length*c + force*2**total
        k += length
        total += exponent
    return k, total, c


LOOP = (1, -1, 1, 1, False)
A_PATH = [(1, -1, 4, 1, False), (4, -1, 3, 2, False),
          (3, 3, 1, 4, True)]
B_PATH = [(1, -1, 3, 1, False), (3, -1, 2, 2, False),
          (2, 1, 3, 1, False), (3, 3, 1, 4, True)]


def path_map(path):
    """Validate the matched rows and return their oriented affine map."""
    p, q = F(1), F(0)
    parity = total = 0
    for i, (t, z, tp, b, flip) in enumerate(path):
        nt, nz = path[(i+1) % len(path)][:2]
        require(nt == tp and 3*z+2**t-1 == (-1)**flip*2**b*nz,
                "signed row and connected state")
        ex, ey = (b-t, b+tp) if flip else (b+tp-t, b)
        require(min(ex, ey) >= 1, "both physical exponents positive")
        eff = b+tp-t
        slope = F(3)*F(2)**(-eff)
        intercept = F(1-3*z, 2**(b+tp)) if flip else F(2)**(-eff)
        p, q = slope*p, slope*q+intercept
        total += b
        parity ^= flip
    require(path[0][:2] == (1, -1) or list(path[0][:2]) == [1, -1],
            "common actual anchor")
    require(parity == 1, "odd exchange return")
    require(p == F(3**len(path), 2**total), "return slope")
    c = q*2**total
    require(c.denominator == 1, "integer return numerator")
    return len(path), total, c.numerator


def padded(row, a):
    length, total, c = row
    return (length+a, total+a,
            3**length*(3**a-2**a)+c*2**a)


def source(spec):
    """spec consists of (actual return path, number of preceding loops)."""
    require(len(spec) % 2 == 1, "odd number of odd-exchange returns")
    maps = [padded(path_map(path), a) for path, a in spec]
    k, total, c = compose(maps)
    require(2**total > 3**k, "positive contracting source")
    edges = [edge for path, a in spec for edge in [LOOP]*a+list(path)]
    require(len(edges) == k, "half length")
    word, label = [], 0
    for j in range(2*k):
        t, _, tp, b, flip = edges[j % k]
        ex, ey = (b-t, b+tp) if flip else (b+tp-t, b)
        word.append((ex, ey)[label])
        label ^= flip
    require(label == 0 and sum(word) == 2*total, "full matching closes")
    values = cycle(word)
    require(min(values) > 0, "positive actual values")
    oriented, label = [], 0
    for i, (t, z, _, _, flip) in enumerate(edges):
        x, y = (values[i], values[i+k]) if not label else (values[i+k], values[i])
        require(2**t*x-y == z, "same shared values realize signed row")
        oriented.append(x)
        label ^= flip
    require(label == 1 and oriented[0] == F(c, 2**total-3**k),
            "closed oriented return")
    anchors, at = [], 0
    for path, a in spec:
        anchors.append(oriented[at])
        at += a+len(path)
    primitive = all(word != word[p:]+word[:p] for p in range(1, len(word)))
    return dict(word=word, values=values, oriented=oriented, edges=edges,
                anchors=anchors, k=k, total=total, c=c, primitive=primitive,
                g=gcd(2*k, 2*total))


def b_source(padding):
    return source([(B_PATH, a) for a in padding])


def centered_choices(x, k, total):
    """Exhaust ALL positive localized coefficients; no search cap."""
    d = 2**total-3**k
    c = x*d
    require(c.denominator == 1 and d > 0, "half-denominator input")
    force = c.numerator+d
    require(force > 0, "positive source plus one")
    m = core6(force)
    least = 3**k-2**k
    greatest = 3**(k-1)+2**(total-k+1)*(3**(k-1)-2**(k-1))
    lo = (least+d+m-1)//m
    hi = (greatest+d)//m
    choices = []
    for q in range(lo+lo % 2, hi+1, 2):
        n = q*m-d
        word = decode(n, k, total)
        if word is not None:
            alpha = F(q*m, force)
            require(alpha > 0 and core6(alpha.denominator) == 1,
                    "complete progression coefficient")
            choices.append((alpha, word))
    return hi-lo+1, choices


def check_same_forcing(src, target):
    q = src['values'][0].denominator
    values = cycle(target)
    require(all((q*x).denominator == 1 for x in src['values']+values),
            "one denominator clears source and target")
    require(all(3*q*values[i]+q == 2**e*q*values[(i+1) % len(target)]
                for i, e in enumerate(target)), "same clearing forcing")
    return values
