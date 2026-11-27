"""Exact finite-field quadratic images and positive integer roots."""

import itertools
import math


def discr(v):
    a, b, c = v
    return b * b - 4 * a * c


def rational_positive_roots(v):
    """Positive integer C for which a-b*C+c*C*C=0, exactly."""
    a, b, c = v
    if not c:
        if not b:
            return None if not a else []
        return [a // b] if a % b == 0 and a // b > 0 else []
    disc = discr(v)
    if disc < 0:
        return []
    root = math.isqrt(disc)
    if root * root != disc:
        return []
    return sorted(
        {
            (b + s * root) // (2 * c)
            for s in (-1, 1)
            if (b + s * root) % (2 * c) == 0 and (b + s * root) // (2 * c) > 0
        }
    )


def field_basis(vecs, p):
    pivots = []
    originals = []
    for i, v in enumerate(vecs):
        w = [x % p for x in v]
        for k, row in pivots:
            q = w[k]
            w = [(x - q * y) % p for x, y in zip(w, row)]
        k = next((j for j, x in enumerate(w) if x), None)
        if k is not None:
            inv = pow(w[k], -1, p)
            w = [x * inv % p for x in w]
            pivots.append((k, w))
            originals.append(i)
            if len(pivots) == 3:
                break
    return originals


def field_type(vecs, p):
    inds = field_basis(vecs, p)
    nonsplit = None
    for u in itertools.product(range(p), repeat=len(inds)):
        v = [sum((a * vecs[i][j] for a, i in zip(u, inds))) % p for j in range(3)]
        if pow(discr(v) % p, (p - 1) // 2, p) == p - 1:
            nonsplit = list(u)
            break
    roots = []
    for x in range(p):
        if all(((a + b * x + c * x * x) % p == 0 for a, b, c in vecs)):
            roots.append(x)
    if vecs and all((v[2] % p == 0 for v in vecs)):
        roots.append('infinity')
    return dict(
        prime=p,
        rank=len(inds),
        basis_indices=inds,
        nonsplit_coordinates=nonsplit,
        common_roots=roots,
    )
