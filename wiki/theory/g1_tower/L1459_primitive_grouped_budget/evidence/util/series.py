"""Finite 2-adic checks of the ancillary period-two seed decomposition."""

from fractions import Fraction

from .base import ck, vp


def run_checks():
    precision = 400
    modulus = 2 ** precision

    def residue(x):
        ck(x.denominator % 2 == 1)
        return x.numerator * pow(x.denominator, -1, modulus) % modulus

    records = []
    for d0 in (3, 4, 7):
        ds = [d0 + (j + 1) // 2 for j in range(400)]
        direct, clock, depth = 0, 0, ds[0]
        for j in range(len(ds) - 1):
            direct = (direct - pow(2, clock, modulus) * pow(3 ** depth, -1, modulus)) % modulus
            clock += ds[j + 1] + 1
            depth += ds[j + 1]
            if clock >= precision:
                break
        ck(clock >= precision)
        q = Fraction(3, 2)
        Q = q * q
        z = Fraction(2 ** (d0 + 1), 3 ** d0)
        w = z * z / Q

        def tq(x):
            total = 0
            for n in range(precision):
                term = x ** n / Q ** (n * (n - 1) // 2)
                valuation = vp(term.numerator, 2) - vp(term.denominator, 2)
                if valuation >= precision:
                    # v2(x)>0 and v2(Q)=-2 make later valuations larger.
                    ck(vp(x.numerator, 2) - vp(x.denominator, 2) > 0)
                    return total
                total = (total + residue(term)) % modulus
            raise RuntimeError('series precision bound was not reached')

        split = (-residue(Fraction(1, 3 ** d0)) * (tq(w) + residue(z / q) * tq(w / q))) % modulus
        ck(split == direct)
        for m in range(50):
            phi_even = sum((j + 1) // 2 for j in range(2 * m + 1))
            phi_odd = sum((j + 1) // 2 for j in range(2 * m + 2))
            ck(phi_even == m * (m + 1))
            ck(phi_odd == (m + 1) ** 2)
        records.append(dict(initial_depth=d0, precision=precision))
    ck(3 ** 2 > 2 ** 3)
    ck(17 > 4 ** 2)
    return records
