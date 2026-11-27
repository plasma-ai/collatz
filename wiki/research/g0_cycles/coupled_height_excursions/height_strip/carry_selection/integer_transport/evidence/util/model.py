"""Exact rational source profiles and literal integer transport.

All arithmetic is integral or Fraction arithmetic. These constructors do not
assert that a rational source is an ordinary unit source.
"""

from fractions import Fraction
from itertools import combinations


def rho(word):
    value = total = 0
    for exponent in word:
        value = 3 * value + 2**total
        total += exponent
    return value


def compositions(length, total):
    for cuts in combinations(range(1, total), length - 1):
        boundaries = (0, *cuts, total)
        yield tuple(boundaries[i + 1] - boundaries[i] for i in range(length))


def valuation2(value):
    if not isinstance(value, int) or value <= 0:
        raise ValueError('valuation2 needs a positive integer')
    return (value & -value).bit_length() - 1


def profile(word):
    word = tuple(word)
    length, t, a = len(word), len(word) // 2, sum(word) // 2
    if length != 2 * t or sum(word) != 2 * a or min(word) < 1:
        raise ValueError('positive even-even word required')
    D, M = 2**a - 3**t, 2**a + 3**t
    if D <= 0:
        raise ValueError('positive conductor required')
    x = [Fraction(rho(word[i:] + word[:i]), D * M) for i in range(length)]
    h = [sum((word + word)[i:i + t]) - a for i in range(length)]
    H = list(map(abs, h))
    ell = [max(-z, 0) for z in h]
    rr = [max(z, 0) for z in h]
    alpha = [word[i] - ell[(i + 1) % length] + ell[i] for i in range(length)]
    S = [2**ell[i] * x[i] + 2**rr[i] * x[(i + t) % length] for i in range(length)]
    U = [2**ell[i] * x[i] - 2**rr[i] * x[(i + t) % length] for i in range(length)]
    c = [3**(t - 1 - j) * 2**sum(alpha[:j]) for j in range(t)]
    if alpha[:t] != alpha[t:] or min(alpha) < 1 or sum(alpha[:t]) != a:
        raise ValueError('invalid normalized profile')
    return dict(w=word, t=t, a=a, D=D, M=M, x=x, h=h, H=H,
                ell=ell, rr=rr, alpha=alpha[:t], S=S, U=U, c=c)


def numerator(weights, heights):
    return sum(c * 2**q for c, q in zip(weights, heights, strict=True))


def legal_heights(alpha, H):
    """Enumerate every legal periodic height word, without residue pruning."""
    def extend(heights):
        i = len(heights)
        if i == len(alpha):
            if alpha[-1] + heights[0] - heights[-1] >= 1:
                yield tuple(heights)
            return
        lower = max(0, heights[-1] + 1 - alpha[i - 1]) if i else 0
        for q in range(lower, H[i] + 1):
            yield from extend(heights + [q])

    yield from extend([])


def replay(p, start, forcing=1):
    """Return every phase of an ordinary strip path, or None on rejection."""
    x, path = start, [start]
    if not isinstance(start, int) or forcing <= 0 or forcing % 2 == 0:
        raise ValueError('integer start and positive odd forcing required')
    for i, alpha in enumerate(p['alpha']):
        if not 0 < x < forcing * p['S'][i] or valuation2(x) > p['H'][i]:
            return None
        value = 3 * x + forcing * (x & -x)
        if value % 2**alpha:
            return None
        x = value // 2**alpha
        path.append(x)
    if not 0 < x < forcing * p['S'][0] or valuation2(x) > p['H'][0]:
        return None
    return tuple(path)


def folds(S, U, H):
    if S.denominator != 1 or U.denominator != 1:
        raise ValueError('folds require the actual ordinary S and U')
    S, U = int(S), int(U)
    choices = set()
    for b in range(1, S.bit_length() + 2):
        modulus = 2**b
        z = min(U % modulus, modulus - U % modulus)
        for sign in (-1, 1):
            for shift in (-1, 0, 1):
                difference = sign * z + shift * modulus
                if (S - difference) % 2:
                    continue
                R = (S - difference) // 2
                if 0 < R < S and valuation2(R) <= H:
                    choices.add(R)
    return choices


def smooths(limit):
    values = set()
    power2 = 1
    while power2 < limit:
        value = power2
        while value < limit:
            values.add(value)
            value *= 3
        power2 *= 2
    return sorted(values)


def ternary_splits(S):
    choices, denominator = set(), 3
    while denominator <= S:
        if S % denominator == 0:
            value = S // denominator
            while value < S:
                choices.add(value)
                value *= 2
        denominator *= 3
    return choices


def targets_by_words(word, forcing):
    """Complete composition enumeration, independent of height enumeration."""
    p, targets = profile(word), {}
    for v in compositions(p['t'], p['a']):
        value = forcing * rho(v)
        if value % p['D']:
            continue
        delta = [0]
        for exponent, alpha in zip(v, p['alpha'], strict=True):
            delta.append(delta[-1] + exponent - alpha)
        lower = max(-z for z in delta[:-1])
        upper = min(h - z for h, z in zip(p['H'][:p['t']], delta[:-1], strict=True))
        for q0 in range(lower, upper + 1):
            R = (value // p['D']) * 2**q0
            q = tuple(q0 + z for z in delta[:-1])
            path = replay(p, R, forcing)
            if path is None or path[-1] != R:
                raise ValueError('composition lift failed exact transport')
            if tuple(map(valuation2, path[:-1])) != q:
                raise ValueError('composition lift has incorrect valuations')
            targets[R] = dict(v=v, q=q, path=path)
    return targets
