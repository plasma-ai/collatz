"""Exact signed-source and complete affine-norm checks for L3659.

All inputs are reconstructed from the reset clocks. No files are read or
written. Finite specializations supplement the all-order argument.
"""

from __future__ import annotations

from math import gcd

from flint import fmpq, fmpq_mat

from . import core


def require(condition, message):
    if not condition:
        raise ValueError(message)


def v2(value):
    value = abs(int(value))
    require(value != 0, 'valuation requires a nonzero integer')
    return (value & -value).bit_length() - 1


def integer(value):
    require(value.denominator == 1, 'coefficient denominator was not cleared')
    return int(value.numerator)


def run(checker, quick):
    count = 4 if quick else 6
    for a in (3, 5):
        x = fmpq(2**13, a**10)
        rr, tt, cc = x**40, 2**15 * x**41, fmpq(16, a**10)
        ds, gs = core.tape(10, 20 * (2 * count + 2) + 1)
        ee, dd, units, terms = 0, 0, [], []
        for i in range(20 * (2 * count + 2)):
            dd += ds[i]
            unit = fmpq(2**ee, a**dd)
            units.append(unit)
            terms.append((2 ** gs[i] - 1) * unit)
            ee += gs[i] + ds[i + 1]
        cw = sum((2 ** gs[r] * units[r] / cc for r in range(1, 20)), fmpq(0))
        cu = sum(units[:20], fmpq(0)) / cc
        kappa = 64 * x**2
        require(cw < fmpq(1, 4) and cu < fmpq(1, 12), 'signed source weights')
        require(x**2 < fmpq(1, 50) and fmpq(1, 64) < fmpq(1, 50), 'node gaps')
        require(0 < kappa * rr / (1 - rr) < 1, 'positive product denominator')
        require(
            (1 + kappa) / (1 - kappa * rr / (1 - rr)) < fmpq(9, 4),
            'source product bound',
        )
        require(1 - rr / (1 - rr) > fmpq(99, 100), 'leading product bound')
        require(rr < fmpq(1, 100) and tt < fmpq(1, 100), 'geometric tail constants')
        require(fmpq(5, 4) * cc / (1 - tt) < fmpq(1, 3), 'real partial sum bound')
        require((kappa > 1) == (a == 3), 'ordered-cluster obstruction and control')
        vv = [fmpq(0)]
        for j in range(2 * count + 1):
            vv.append(vv[-1] + sum(terms[20 * j : 20 * (j + 1)], fmpq(0)))
        delta = [vv[j + 1] - vv[j] for j in range(len(vv) - 1)]
        for j, actual in enumerate(delta):
            expected = rr ** (j * (j - 1) // 2) * sum(
                (
                    units[r]
                    * (
                        2 ** gs[r] * (tt * x ** (2 * r)) ** j
                        - (tt * x ** (2 * r) / 64) ** j
                    )
                    for r in range(20)
                ),
                fmpq(0),
            )
            require(actual == expected and actual > 0, 'exact forty-source identity')
        coefficients = {1: (fmpq(1), fmpq(0))}
        contents = {1: 1}
        numerators = [1]
        expected_gbits = (
            (1, 9, 52, 108, 216, 347) if a == 3 else (6, 27, 82, 149, 311, 504)
        )
        expected_hbits = (1859, 6827, 15514, 28574, 46602, 70262)
        for m in range(1, count + 1):
            jm = fmpq_mat([[delta[i + j] for j in range(m)] for i in range(m)]).det()
            numerators.append(abs(int(jm.numerator)) >> v2(jm.numerator))
            require(gcd(numerators[-1], 2 * a) == 1, 'delta numerator prime content')
            fm = (
                (-1) ** (m * (m - 1) // 2)
                * jm
                / (cc**m * tt ** (m * (m - 1)) * rr ** (m * (m - 1) * (m - 2) // 2))
            )
            if m >= 2:
                require(
                    fmpq(9, 10) * fmpq(99, 100) ** m < fm < fmpq(11, 10),
                    'dominant signed-source estimate',
                )
            n = m + 1
            intercept = fmpq_mat(
                [[vv[i + j] for j in range(n)] for i in range(n)]
            ).det()
            slope = (
                fmpq_mat([[1 + vv[i + j] for j in range(n)] for i in range(n)]).det()
                - intercept
            )
            coefficients[n] = slope, intercept
            denominator_exponent = n * (n - 1) * (800 * n + 170) // 3
            aa, bb = [integer(z * a**denominator_exponent) for z in (slope, intercept)]
            require(aa % a != 0 and bb % a == 0, 'minimal multiplier denominator')
            content = gcd(aa, bb)
            even_exponent = (n - 1) * (260 * (n - 2) ** 2 + 282 * (n - 2))
            require(v2(content) == even_exponent, 'complete even content')
            gg = content >> even_exponent
            contents[n] = gg
            require(
                gcd(gg, 2 * a) == 1 and gg.bit_length() == expected_gbits[m - 1],
                'actual odd content',
            )
            aa, bb = aa // content, bb // content
            norm = abs(aa) + abs(bb)
            value = 780 * n * n - 1256 * n + 476
            for eta in (1, -1):
                precision = value + 128
                rho = core.bank(a, eta, 10, precision)
                require(
                    v2((aa * rho + eta * bb) % (1 << precision)) == value,
                    'original-bank value and sign control',
                )
            theta = (abs(slope) + abs(intercept)) / abs(jm)
            if m >= 2:
                require(fmpq(1, 2) < theta < 3, 'complete affine coefficient bound')
                ztail = tt * rr ** (m - 1)
                epsilon = fmpq(0)
                for k in range(1, m + 1):
                    cols = [j for j in range(m + 1) if j != m - k]
                    minor = fmpq_mat(
                        [[delta[i + j] for j in cols] for i in range(m)]
                    ).det()
                    ratio = abs(minor / jm)
                    require(ratio <= 2 * 3**m * ztail**k, 'deletion cofactor estimate')
                    epsilon += ratio
                require(
                    epsilon <= 2 * 3**m * ztail / (1 - ztail) < fmpq(1, 2),
                    'all deletion cofactors',
                )
            zz = (200 * n**3 + 1740 * n * n - 3110 * n + 1170) // 3
            power = 6 * n * n - 14 * n + 8
            require(
                fmpq(2) ** power * fmpq(a) ** zz * fm * theta / gg == norm,
                'exact complete norm identity',
            )
            old_slope, old_intercept = coefficients[n - 1]
            require(
                slope * old_intercept - old_slope * intercept == jm**2,
                'neighboring Hankel resultant',
            )
            require(
                numerators[m] ** 2 % (contents[n] * contents[n - 1]) == 0,
                'neighboring content product divisor',
            )
            if n >= 3:
                joint = gcd(numerators[m - 1], numerators[m])
                require(joint * joint % contents[n - 1] == 0, 'joint-gcd upper divisor')
            if a == 3:
                require(
                    norm.bit_length() == expected_hbits[m - 1],
                    'reported affine norm bits',
                )
            checker.check(
                f'a={a},n={n}: signed-source norm, actual content, value and neighboring divisor',
                True,
            )
