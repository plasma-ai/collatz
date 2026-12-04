"""Costed literal division using actual predecessor and successor rows."""

import gmpy2
from gmpy2 import mpz, mpq
from .source import need, block_len, coordinates, smooth, coeffs, exact_profile


def centered_inverse(a, m):
    u = int(gmpy2.invert(a, m)) if m > 1 else 0
    return u - m if 2 * u > m else u


def plus(v, key, c):
    v[key] = v.get(key, 0) + int(c)
    if not v[key]:
        del v[key]


def literal_constant(w, out, c):
    h = w.index(1)
    plus(out, ('x', h), -3 * c)
    plus(out, ('x', (h + 1) % len(w)), 2 * c)


def divide(w, v, p, t):
    if t == 0:
        return dict(v)
    m = mpz(p) ** t
    out = {}
    cn = mpz(0)
    k = len(w)
    for (kind, j), c in v.items():
        if p == 3:
            ee = 0
            offset = mpz(0)
            for h in range(t):
                offset = 3 * offset + (mpz(1) << ee)
                ee += w[(j - t + h) % k]
            kk = block_len(w, j) if kind == 'q' else 0
            power = mpz(1) << (ee + kk)
            if kind == 'q':
                offset += mpz(1) << ee
            # power*a_j = m*x_(j-t) + offset
            u = centered_inverse(power, m)
            z = (1 - u * power) // m
            plus(out, ('x', (j - t) % k), c * u)
            plus(out, (kind, j), c * z)
            cn += c * u * offset
        else:
            # odd*a_j = 2^ee*x_end + offset, with ee>=t.
            if kind == 'q':
                kk = block_len(w, j)
                ee = w[(j + kk - 1) % k] - 1
                odd = mpz(3) ** kk
                offset = mpz(1)
                end = (j + kk) % k
            else:
                ee = 0
                odd = mpz(1)
                offset = mpz(0)
                end = j
            while ee < t:
                offset = 3 * offset - (mpz(1) << ee)
                odd *= 3
                ee += w[end]
                end = (end + 1) % k
            u = centered_inverse(odd, m)
            z = (1 - u * odd) // m
            plus(out, ('x', end), c * u * (mpz(1) << ee) // m)
            plus(out, (kind, j), c * z)
            cn += c * u * offset
    need(cn % m == 0, 'constant division')
    literal_constant(w, out, cn // m)
    return out


def replay(w, terms, name):
    d, rows = coordinates(w)
    values = {key: mpq(n, d) for key, n in rows}
    v = {}
    for c, key in terms:
        plus(v, key, c)
    val = sum(c * values[key] for key, c in v.items())
    need(val != 0, 'nonzero form')
    _, t2, t3 = smooth(val.numerator)
    norm = (mpz(1) << t2) * mpz(3) ** t3
    literal = divide(w, divide(w, v, 2, t2), 3, t3)
    lit = sum(c * values[key] for key, c in literal.items())
    need(lit == val / norm, 'literal identity')
    need(sum(literal.values()) % 2 == 1 and 0 < abs(lit) < 1, 'odd small residual')
    even = {key: -c for key, c in literal.items()}
    literal_constant(w, even, 1)
    image = sum(c * values[key] for key, c in even.items())
    need(sum(even.values()) % 2 == 0 and 0 < image < 2, 'even literal residual')
    r = min(range(len(w)), key=lambda j: values[('x', j)])
    wr = w[r:] + w[:r]
    _, _, lo, hi, _, _ = exact_profile(wr, 0)
    cc = coeffs(w)
    aa = sum(c * cc[key][0] for key, c in v.items())
    bb = sum(c * cc[key][1] for key, c in v.items())
    need(aa * values[('x', r)] + bb == val, 'full affine identity')
    endpoint = max(abs(aa * lo + bb), abs(aa * hi + bb)) / norm
    need(endpoint < 1, 'strict affine endpoint bound')
    return dict(
        name=name,
        terms=[[c, list(key)] for c, key in terms],
        levels=[t2, t3],
        exact_ratio=str(abs(lit)),
        ratio=float(abs(lit)),
        exact_endpoint=str(endpoint),
        endpoint=float(endpoint),
        odd_vector=[[list(key), c] for key, c in sorted(literal.items())],
        odd_mass=sum(abs(c) for c in literal.values()),
        odd_support=len(literal),
        odd_height=max(abs(c) for c in literal.values()),
        even_vector=[[list(key), c] for key, c in sorted(even.items())],
        even_mass=sum(abs(c) for c in even.values()),
        even_support=len(even),
        even_height=max(abs(c) for c in even.values()),
        even_image=str(image),
    )


def add(v, j, c):
    v[j] = v.get(j, 0) + int(c)
    if not v[j]:
        del v[j]


def divide_pair_two(w, a, b):
    k = len(w)
    r, ee = 0, 0
    while w[(a + r) % k] == w[(b + r) % k]:
        ee += w[(a + r) % k]
        r += 1
        need(r < k, 'primitive difference')
    if w[(a + r) % k] > w[(b + r) % k]:
        v, power = divide_pair_two(w, b, a)
        return {j: -c for j, c in v.items()}, power
    e, f = w[(a + r) % k], w[(b + r) % k]
    power = ee + e
    q = mpz(1) << power
    p = mpz(3) ** (r + 1)
    s = centered_inverse(p, q)
    t = (1 - s * p) // q
    v = {}
    add(v, (a + r + 1) % k, s)
    add(v, (b + r + 1) % k, -s * (mpz(1) << (f - e)))
    add(v, a, t)
    add(v, b, -t)
    return v, power
