"""First test of periodic numerator bills plus endpoint-ancestor positivity."""

from fractions import Fraction as F


def periodic_floor(bits, p=243, q=128, d=106):
    best = None
    witness = None
    C_U = 0
    for start in range(len(bits)):
        tail = bits[start:]
        for ell in range(1, len(tail) + 1):
            n = 1
            while (n + 1) * ell <= len(tail) and tail[n * ell : (n + 1) * ell] == tail[
                :ell
            ]:
                n += 1
            carry = 0
            for i, bit in enumerate(tail[:ell]):
                carry = p * carry + (d + bit) * q**i
            D_V = p**ell - q**ell
            floor = F(q**start * (q ** (n * ell) - carry) - D_V * C_U, D_V * p**start)
            if best is None or floor > best:
                best, witness = (floor, dict(start=start, period=ell, repetitions=n))
        C_U = p * C_U + (d + bits[start]) * q**start
    return (best, witness)
