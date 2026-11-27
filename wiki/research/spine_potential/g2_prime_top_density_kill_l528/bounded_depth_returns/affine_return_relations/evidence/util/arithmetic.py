"""Exact depth-block maps and positive finite realizers."""

from __future__ import annotations

from .guards import require


def block(d, q=3, b=1):
    return (d, d + 1, b * 2**d)


def word(ds, q=3, b=1):
    O, L, E = (0, 0, 0)
    for d in ds:
        o, l, e = block(d, q, b)
        E = q**o * E + 2**L * e
        O += o
        L += l
    return (O, L, E)


def realizer(ds, q=3, b=1):
    """Residue r mod 2^L(ds) of z_0 whose orbit has exact depth word ds
    (3x+1-type maps only: requires z -> q z/2 to halve valuation)."""
    r, mod = (0, 1)
    O, L, E = (0, 0, 0)
    for d in ds:
        require(
            (q**O * r + E) % mod == 0, 'Exact obligation: (q ** O * r + E) % mod == 0'
        )
        cur = (q**O * r + E) // mod
        M = 2 ** (d + 1)
        s = (2**d - cur) * pow(q**O, -1, M) % M
        r += mod * s
        mod *= M
        o, l, e = block(d, q, b)
        E = q**o * E + 2**L * e
        O += o
        L += l
    return (r % mod, mod)


def orbit_blocks(z0, ds, q=3, b=1):
    """Follow the actual shifted orbit through blocks, checking depths.
    Returns list of z at block starts (len(ds)+1 values)."""
    zs = [z0]
    z = z0
    for d in ds:
        v = (z & -z).bit_length() - 1 if z != 0 else None
        if v != d:
            raise ValueError(f'depth mismatch: want {d} got {v} at z={z}')
        z = (q**d * z + b * 2**d) // 2 ** (d + 1)
        require(
            (q**d * zs[-1] + b * 2**d) % 2 ** (d + 1) == 0,
            'Exact obligation: (q ** d * zs[-1] + b * 2 ** d) % 2 ** (d + 1) == 0',
        )
        zs.append(z)
    return zs


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else 10**9
