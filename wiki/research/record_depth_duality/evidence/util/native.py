"""Exact arithmetic shared by the finite record-depth checks."""

from fractions import Fraction


def require(condition, *context):
    if not condition:
        raise ValueError(context)


def step(x, a, c):
    return (a * x + c) // 2 if x % 2 else x // 2


def affine(word, a, c):
    r = k = 0
    for j, bit in enumerate(word):
        if bit:
            r = a * r + c * 2**j
            k += 1
    return r, k


def least_endpoint(word, a, c):
    r, k = affine(word, a, c)
    modulus = a**k
    return (r * pow(2, -len(word), modulus)) % modulus or modulus


def native_path(word, endpoint, a, c):
    values = [endpoint]
    for bit in reversed(word):
        numerator = 2 * values[-1] - c * bit
        denominator = a if bit else 1
        require(numerator % denominator == 0, 'inverse divisibility')
        x = numerator // denominator
        require(x > 0 and x % 2 == bit, 'positive native parity')
        values.append(x)
    values.reverse()
    require(all(step(x, a, c) == y for x, y in zip(values, values[1:])),
            'forward reconstruction')
    return values


def ratios(word, a, initial=Fraction(1)):
    heights = [initial]
    for bit in word:
        heights.append(heights[-1] * Fraction(a if bit else 1, 2))
    return heights


def band_trace(word, endpoint, a, c):
    """Check the full state, including literal paths with negative bands."""
    values = list(reversed(native_path(word, endpoint, a, c)))
    k = band = j = 0
    budget = Fraction(endpoint)
    z = Fraction(endpoint)
    indices = [0]
    residues = [1]
    for s, bit in enumerate(reversed(word), 1):
        new_band = band
        while a**new_band < 2**s:
            new_band += 1
        sigma = new_band - band
        new_j = j + bit - sigma
        budget -= Fraction(c * bit * a**k, 2**s)
        new_z = (2 * z - c * bit * Fraction(a)**j) / a**sigma
        require(new_z == Fraction(a)**new_j * values[s], 'scaled native state')
        require(new_z == Fraction(2**s, a**new_band) * budget, 'budget identity')
        if c == 1:
            require(0 < new_z < endpoint, 'positive plus budget')
        k += bit
        band, j, z = new_band, new_j, new_z
        indices.append(j)
        residues.append(least_endpoint(word[-s:], a, c))
    h = max(0, -min(indices))
    require(all((Fraction(a)**(h + jj) * xx).denominator == 1
                for jj, xx in zip(indices, values)), 'denominator clearing')
    return indices, residues


def v2(value):
    value = Fraction(value)
    require(value != 0, 'valuation of zero')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()
