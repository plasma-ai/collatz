"""Normalized integer cuts and bounded calibration of the prime-power theorem."""

from math import gcd, isqrt

from .checks import require
from .exact import F, P, Q, affine, compose, data, inverse, value


def run():
    normalized = (F(13, 93312), F(-319, 93312))
    recovered = inverse(normalized)
    p, q = 2187, 2048
    require(13 * 3767 + 139 * 319 == 93312 == 2**7 * 3**6, "source determinant")
    require(
        compose(normalized, compose(affine(P), recovered)) == (F(243, 256), F(0)),
        "normalized P",
    )
    require(
        compose(normalized, compose(affine(Q), recovered)) == (F(p, q), F(1, q)),
        "normalized Q",
    )
    require(recovered == (F(93312, 13), F(319, 13)), "recovery coefficients")
    require(93312 % 13 == 11 and (93312 * 10 + 319) % 13 == 0, "recovery residue ten")
    require(value(recovered, 10) == 71803, "least positive compatible normalized cut")
    require(243 * pow(256, -1, 13) % 13 == 1, "P residue action")
    require(p * pow(q, -1, 13) % 13 == 6 and pow(q, -1, 13) == 2, "Q residue action")
    require(
        all(pow(6, j, 13) != 1 for j in range(1, 12)) and pow(6, 12, 13) == 1,
        "order twelve",
    )
    m2, m3 = 2**16, 3**7
    z0 = m2 * (pow(2**11, -1, m3) * pow(m2, -1, m3) % m3)
    modulus = m2 * m3
    z0 += modulus * ((10 - z0) * pow(modulus, -1, 13) % 13)
    require(
        z0 == 759037952 and 13 * modulus == 1863254016, "peak CRT residue and modulus"
    )
    require(value(recovered, z0) == 5448257644411, "ordinary peak lower bound")

    def k(h):
        return (p**h - q**h) // (p - q)

    for h in range(2, 33):
        for i in range(1, h):
            coefficient = F(384 * q**i * k(h - i), k(h))
            require(
                coefficient.denominator == k(h) // k(gcd(h, i)),
                ("reduced denominator", h, i),
            )
    for g in range(2, 65):
        divisors = [h for h in range(2, g + 1) if g % h == 0]
        factors = []
        for prime in range(2, g + 1):
            if any(prime % j == 0 for j in range(2, isqrt(prime) + 1)):
                continue
            power = prime
            while g % power == 0:
                factors.append(k(power) // k(power // prime))
                power *= prime
        gates = {k(h) // k(gcd(h, i)) for h in divisors for i in range(1, h)}
        require(
            all(any(gate % factor == 0 for factor in factors) for gate in gates),
            ("necessity calibration", g),
        )
        require(
            all(factor in gates for factor in factors), ("sufficiency calibration", g)
        )
        inputs = (
            {1, 10, 13, 4235, k(g)}
            | gates
            | set(factors)
            | {13 * factor + 10 for factor in factors}
        )
        for z in inputs:
            require(
                any(z % gate == 0 for gate in gates)
                == any(z % factor == 0 for factor in factors),
                ("selector calibration", g),
            )

    # An ordinary finite segment does not force the quotient gate. This
    # is explicitly not a cycle, and is not an ordinary counterexample.
    letters = (0, 1, 1, 0, 0, 1, 1, 0, 0)
    source = sum(((P, Q)[letter] for letter in letters), ())
    n, total, *_ = data(source)
    _, translation = compose(normalized, compose(affine(source), recovered))
    numerator = translation * 2**total
    require(numerator.denominator == 1, "finite normalized numerator")
    start = (-int(numerator) * pow(3**n, -1, 2**total)) % 2**total
    start += 2**total * ((10 - start) * pow(2**total, -1, 13) % 13)
    if start == 0:
        start += 13 * 2**total
    while start % 4235 == 0:
        start += 13 * 2**total
    current = F(start)
    for letter in letters:
        x = value(recovered, current)
        require(
            current.denominator == x.denominator == 1
            and x > 0
            and x.numerator % 2 == 1,
            "finite ordinary cut",
        )
        for exponent in (P, Q)[letter]:
            production = 3 * x + 1
            require(production.denominator == 1, "finite integral production")
            require(
                (production.numerator & -production.numerator).bit_length() - 1
                == exponent,
                "finite exact valuation",
            )
            x = production / 2**exponent
        current = F(243, 256) * current if letter == 0 else (p * current + 1) / q
        require(x == value(recovered, current), "finite macro conjugacy")
    require(
        current.denominator == 1 and current != start and start % 4235 != 0,
        "nongated finite segment is not closed",
    )
