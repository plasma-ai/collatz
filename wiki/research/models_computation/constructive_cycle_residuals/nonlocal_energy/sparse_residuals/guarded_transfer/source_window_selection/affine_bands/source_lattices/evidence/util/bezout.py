"""Test the unlimited gcd repair against the source's positive-height window."""

import json
import gmpy2
from gmpy2 import mpq

from .common import (
    GT,
    need,
    numerators,
    exact_profile,
    affine_at,
    divide,
    literal_constant,
)


def verify():
    w = json.loads((GT / 'evidence/assets/near_critical_word.json').read_text())
    k = len(w)
    d, ns = numerators(w)
    anchor = next(i for i in range(k) if w[i] == w[(i + 1) % k])
    charges = []
    allg = gmpy2.mpz(0)
    for i in range(k):
        a = (1 << w[i]) - (1 << w[(i + 1) % k])
        n = a * ns[(i + 2) % k]
        allg = gmpy2.gcd(allg, n)
        if n:
            charges.append((i, a, n))
    charges.sort(key=lambda z: abs(z[2]))
    g, crows = gmpy2.mpz(0), {}
    for i, a, n in charges:
        gg, u, v = gmpy2.gcdext(g, n)
        crows = {j: c * u for j, c in crows.items() if c * u}
        if v:
            crows[i] = v
        g = gg
        if g == allg:
            break
    crows[anchor] = -sum(crows.values())
    form, original = {}, {}
    for i, c in crows.items():
        a = (1 << w[i]) - (1 << w[(i + 1) % k])
        if a:
            form[('x', (i + 2) % k)] = int(c * a)
        original[i] = original.get(i, 0) - 3 * c
        j = (i + 1) % k
        original[j] = original.get(j, 0) + (1 << w[i]) * c
    need(sum(c * ns[i] for i, c in original.items()) == 0, 'original zero')
    need(
        sum(c * ns[(i + 1) % k] for i, c in original.items()) == g,
        'unlimited shifted gcd',
    )
    gp, t2 = gmpy2.remove(g, 2)
    gp, t3 = gmpy2.remove(gp, 3)
    norm = (gmpy2.mpz(1) << t2) * gmpy2.mpz(3) ** t3
    lit = divide(w, divide(w, form, 2, int(t2)), 3, int(t3))
    need(sum(c * ns[j] for (_, j), c in lit.items()) == gp, 'literal gcd normalization')
    even = {key: -c for key, c in lit.items()}
    literal_constant(w, even, 1)
    need(
        sum(c * ns[j] for (_, j), c in even.items()) == d - gp and 0 < gp < d,
        'pointwise strict gcd repair',
    )
    r = min(range(k), key=lambda i: ns[i])
    _, _, lo, hi, _, _ = exact_profile(w[r:] + w[:r], 0)
    aa = bb = mpq(0)
    for (_, j), c in form.items():
        a0, b0 = affine_at(w, r, j)
        aa += c * a0
        bb += c * b0
    endpoint = max(abs(aa * lo + bb), abs(aa * hi + bb)) / norm
    result = dict(
        K=k,
        charge_gcd=int(g),
        primitive_gcd=int(gp),
        source_gcd=int(gmpy2.gcd(d, ns[0])),
        denominator_bits=int(d).bit_length(),
        row_indices=sorted(crows),
        row_coefficient_bits=max(abs(int(c)).bit_length() for c in crows.values()),
        even_mass_bits=sum(abs(c) for c in even.values()).bit_length(),
        even_height_bits=max(abs(c) for c in even.values()).bit_length(),
        even_support=len(even),
        pointwise_success=True,
        affine_endpoint_below_one=bool(endpoint < 1),
        endpoint_log2_floor_bracket=[
            endpoint.numerator.bit_length() - endpoint.denominator.bit_length() - 1,
            endpoint.numerator.bit_length() - endpoint.denominator.bit_length() + 1,
        ],
    )
    need(
        not result['affine_endpoint_below_one'],
        'point certificate fails its full interval',
    )
    need(
        result['even_mass_bits'] == 24729 and result['even_support'] == 4,
        'retained point-certificate cost',
    )
    need(
        endpoint > (gmpy2.mpz(1) << 24722) and endpoint < (gmpy2.mpz(1) << 24724),
        'exact endpoint failure bounds',
    )
    need(
        result['charge_gcd'] == 2 and result['primitive_gcd'] == 1,
        'exposed full-charge gcd and smooth normalization',
    )
    need(
        result['row_indices'] == [3, 158, 162] and result['even_height_bits'] == 24727,
        'exposed Bezout rows and height',
    )
    return result
