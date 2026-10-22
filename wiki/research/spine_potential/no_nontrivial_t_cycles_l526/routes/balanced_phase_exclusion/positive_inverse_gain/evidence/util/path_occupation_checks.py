"""Exact finite controls for simple_path_occupation.md.

Check parity-word bijectivity and affine errors through shortcut depth 10;
the endpoint correction and the finite counting bound on actual simple
paths; reciprocal tails on selected paths; and the first-visit renewal
identity at one for every odd source at most 1001 through odd depth 24.
All arithmetic is integer or Fraction. The last check restricts sources,
not branch exponents, and certifies no infinite source tail or rate.
The universal bounds and coincidence classification have prose proofs.
Expected runtime: a few seconds.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import comb


def shortcut(n: int) -> int:
    """One shortcut Collatz step, including the auxiliary input zero."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def iterate(n: int, depth: int) -> tuple[int, int]:
    """Return the endpoint and little-endian parity word."""
    word = 0
    for j in range(depth):
        word |= (n % 2) << j
        n = shortcut(n)
    return n, word


def simple_path(start: int, cap: int = 10000) -> list[int]:
    """Keep a literal finite orbit up to, but excluding, its first repeat."""
    values: list[int] = []
    seen: set[int] = set()
    n = start
    while n not in seen:
        if len(values) >= cap:
            raise RuntimeError('The selected simple-path computation exhausted its cap')
        seen.add(n)
        values.append(n)
        n = shortcut(n)
    return values


def finite_bound(cutoff: int, depth: int, odd_cap: int, boundary: bool) -> int:
    """Integer upper bound (4), with the finite endpoint correction optional."""
    modulus = 2**depth
    exceptional_classes = sum(comb(depth, j) for j in range(odd_cap + 1, depth + 1))
    images = (3**odd_cap * cutoff + 3**depth - modulus) // modulus
    return min(cutoff, (depth if boundary else 0) + images
               + ((cutoff + modulus - 1) // modulus) * exceptional_classes)


def path_occupation_checks() -> dict[str, bool]:
    """Replay the finite arithmetic behind the uniform occupation argument."""
    results: dict[str, bool] = {}
    parity_ok = error_ok = census_ok = True
    for depth in range(11):
        modulus = 2**depth
        words: set[int] = set()
        census = [0] * (depth + 1)
        for root in range(1, modulus + 1):
            endpoint, word = iterate(root, depth)
            odd_count = word.bit_count()
            words.add(word)
            census[odd_count] += 1
            error = modulus * endpoint - 3**odd_count * root
            error_ok = error_ok and 0 <= error <= 3**depth - modulus
        parity_ok = parity_ok and words == set(range(modulus))
        census_ok = census_ok and census == [comb(depth, j) for j in range(depth + 1)]
    results['all parity words occur exactly once modulo 2^k, k=0..10'] = parity_ok and census_ok
    results['the literal affine errors lie between zero and 3^k-2^k, k=0..10'] = error_ok
    results['integer power comparisons give the stated exponent 39/40'] = (
        3**24 < 2**39 and 5**40 < 3**24 * 2**55 and 3**40 < 2**79
    )

    paths = [simple_path(n) for n in range(1, 129)]
    paths += [simple_path(n) for n in (1819, 200003, 425645, 86093441)]
    literal_ok = injective_ok = bound_ok = True
    cutoffs = (1, 2, 3, 7, 16, 31, 100, 257, 1000, 4096, 200000, 1000000)
    for path in paths:
        literal_ok = literal_ok and len(set(path)) == len(path)
        literal_ok = literal_ok and all(shortcut(x) == y for x, y in pairwise(path))
        for depth in range(11):
            interior = path[:max(0, len(path) - depth)]
            images = [iterate(z, depth)[0] for z in interior]
            injective_ok = injective_ok and len(set(images)) == len(interior)
            for cutoff in cutoffs:
                count = sum(z <= cutoff for z in path)
                for odd_cap in {0, 3 * depth // 5, depth}:
                    bound_ok = bound_ok and count <= finite_bound(cutoff, depth, odd_cap, True)
    results['132 selected paths are literal, positive and simple, including four large starts'] = (
        len(paths) == 132 and literal_ok
    )
    results['T^k is injective after removing the last k path vertices, k=0..10'] = injective_ok
    results['all selected paths satisfy the exact finite counting bound at the stated cutoffs'] = bound_ok

    path27 = simple_path(27)
    images = [iterate(z, len(path27))[0] for z in path27]
    results['removing the endpoint hypothesis really fails: late images of the path from 27 collide'] = (
        len(set(images)) < len(path27)
    )
    cycle = (1, 2)
    results['the actual cycle is permuted at every k=0..20 and needs no endpoint correction'] = all(
        {iterate(z, k)[0] for z in cycle} == set(cycle)
        and all(sum(z <= cutoff for z in cycle) <= finite_bound(cutoff, k, 3 * k // 5, False)
                for cutoff in (1, 2, 3, 17))
        for k in range(21)
    )

    tails_ok = True
    for path in (path27, paths[-4], paths[-3], paths[-2], paths[-1]):
        for cutoff in (1, 10, 100, 1000, 200000):
            tail = sum((Fraction(1, z) for z in path if z >= cutoff), Fraction(0))
            tails_ok = tails_ok and tail**40 * cutoff <= 240**40
    results['reciprocal tails on five selected paths satisfy the exact 40th-power form of (5)'] = tails_ok

    # Independent ways to compute the source-restricted full law at root one.
    depth_cap = 24
    direct = [Fraction(0) for _ in range(depth_cap + 1)]
    first = [Fraction(0) for _ in range(depth_cap + 1)]
    source_count = 0
    for source in range(1, 1002, 2):
        source_count += 1
        value, exponent_sum, first_seen = source, 0, False
        for depth in range(depth_cap + 1):
            if value == 1:
                weight = Fraction(3**(2 * depth), 2**(2 * exponent_sum))
                direct[depth] += weight
                if not first_seen:
                    first[depth] += weight
                    first_seen = True
            numerator = 3 * value + 1
            exponent = (numerator & -numerator).bit_length() - 1
            exponent_sum += exponent
            value = numerator >> exponent
    q = Fraction(9, 16)
    results['first visits convolve with every return, u=2, 501 odd sources<=1001, depths<=24'] = (
        source_count == 501
        and all(direct[m] == sum((first[h] * q**(m - h) for h in range(m + 1)), Fraction(0))
                for m in range(depth_cap + 1))
        and direct[depth_cap] > first[depth_cap]
    )
    results['set occupation cannot replace time occupation: 200 known-cycle traversals exceed 240'] = (
        sum(Fraction(1, z) for z in cycle) == Fraction(3, 2)
        and 200 * sum(Fraction(1, z) for z in cycle) > 240
    )
    return results
