"""Finite inverse-tree kernel, evaluated in exact rational arithmetic."""
from fractions import Fraction

def kernel(y, beta, s=2, a=3, c=1):
    todo = [(y, 0)]
    seen = set()
    out = Fraction(0)
    maxdepth = 0
    while todo:
        z, m = todo.pop()
        if not z not in seen:
            raise ValueError('exact evidence condition failed')
        seen.add(z)
        maxdepth = max(maxdepth, m)
        out += beta ** m / Fraction(z ** s)
        if 0 < 2 * z < y:
            todo.append((2 * z, m + 1))
        if (2 * z - c) % a == 0:
            u = (2 * z - c) // a
            if u % 2 and 0 < u < y:
                todo.append((u, m + 1))
    return (out, len(seen), maxdepth)
