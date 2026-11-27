from itertools import combinations
from math import gcd


def primitive_elimination(rows, P, Q):
    """Integer elimination, exposing every division and checking its exact row."""
    basis = {}
    bad = None
    for a, b in rows:
        a = list(a)
        if not sum((x * y for x, y in zip(a, P))) == Q * b:
            raise ValueError(
                'Exact invariant failed: sum((x * y for x, y in zip(a, P))) == Q * b'
            )
        for j in sorted(basis):
            if not a[j]:
                continue
            u, v = basis[j]
            g = gcd(a[j], u[j])
            s, t = (u[j] // g, a[j] // g)
            a, b = ([s * x - t * y for x, y in zip(a, u)], s * b - t * v)
            if not sum((x * y for x, y in zip(a, P))) == Q * b:
                raise ValueError(
                    'Exact invariant failed: sum((x * y for x, y in zip(a, P))) == Q * b'
                )
            h = gcd(*a)
            if h > 1:
                if b % h:
                    bad = {'coefficients': a, 'rhs': b, 'coefficient_gcd': h}
                    return (len(basis), bad)
                a, b = ([x // h for x in a], b // h)
        if any(a):
            j = next((i for i, x in enumerate(a) if x))
            h = gcd(*a)
            if b % h:
                return (len(basis), {'coefficients': a, 'rhs': b, 'coefficient_gcd': h})
            a, b = ([x // h for x in a], b // h)
            basis[j] = (a, b)
        elif not b == 0:
            raise ValueError('Exact invariant failed: b == 0')
    return (len(basis), bad)


def zero_rows(P, max_r=3):
    out = []
    K = len(P)
    for r in range(2, max_r + 1):
        seen = {}
        for inds in combinations(range(K), r):
            s = sum((P[i] for i in inds))
            if s in seen:
                c = [0] * K
                for i in inds:
                    c[i] += 1
                for i in seen[s]:
                    c[i] -= 1
                out.append((c, 0))
            else:
                seen[s] = inds
    return out


def push(row, word, mult, offset):
    c, b = row
    d = [0] * len(c)
    for i, e in enumerate(word):
        d[(i + 1) % len(c)] = (1 << e) * c[i]
    return (d, mult * b + offset * sum(c))


def study(P, Q, word, mult=3, offset=1):
    base = zero_rows(P)
    layers, current = ([], base)
    result = []
    for depth in range(8):
        layers += current
        rank, bad = primitive_elimination(layers, P, Q)
        row = {
            'depth': depth,
            'rank_before_failure': rank,
            'rows': len(layers),
            'bad': bad,
        }
        result.append(row)
        if bad:
            if not Q > 1:
                raise ValueError('Exact invariant failed: Q > 1')
            break
        current = [push(row, word, mult, offset) for row in current]
    return result
