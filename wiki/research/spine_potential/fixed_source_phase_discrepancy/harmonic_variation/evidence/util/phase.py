"""Exact small first tests of global six-weight boundary closure.

No all-horizon supplier is certified. The finite domain has depth at most 15.
"""

from fractions import Fraction as F


def words(n):
    rows = [(1, 1, 0)]
    for _ in range(n):
        rows = [
            child
            for r, q, o in rows
            for child in (
                ((r + q * (r % 2)) // 2, q, o),
                ((3 * (r + q * (1 - r % 2)) + 1) // 2, 3 * q, o + 1),
            )
        ]
    return rows


def hinge(r, q, R):
    if R <= r:
        return F(0)
    length = (R.numerator - r * R.denominator - 1) // (q * R.denominator) + 1
    return length * (R - r) - q * length * (length - 1) // 2


def b2(x):
    f = x - x.numerator // x.denominator
    return f * f - f + F(1, 6)


def phase(rows, n, R):
    A = sum((6**o * (F(1, 2) - F(r, q)) for r, q, o in rows), F(0))
    Q = sum(
        (F(6**o * q, 2) * (b2(F(r, q)) - b2((R - r) / q)) for r, q, o in rows), F(0)
    )
    K = sum((6**o * hinge(r, q, R) for r, q, o in rows), F(0))
    bulk = 3**n * R * R / 2
    if K != bulk + R * A + Q:
        raise AssertionError((n, R, "phase identity"))
    return (A, Q, K, bulk)


def orbit(m, n, a=3, c=1):
    x, o = (m, 0)
    for _ in range(n):
        if x & 1:
            x = (a * x + c) // 2
            o += 1
        else:
            x //= 2
    return (x, o)


def main():
    output = {"global_moments": [], "singleton_phases": []}
    old_A = None
    old_S = None
    for n in range(16):
        rows = words(n)
        A = sum((6**o * (F(1, 2) - F(r, q)) for r, q, o in rows), F(0))
        S = sum((6**o * (1 if r % 2 else -1) for r, q, o in rows))
        if n and A != F(7, 2) * old_A + F(5, 4) * old_S - 3 ** (n - 1):
            raise AssertionError((n, "global recurrence"))
        output["global_moments"].append(
            dict(
                n=n,
                A=str(A),
                S=S,
                scaled_A=float(A / F(7**n)),
                scaled_S=float(F(S, 7**n)),
            )
        )
        old_A, old_S = (A, S)
        if n in (6, 7, 11, 15):
            h = n
            j = (3**h).bit_length() - n
            R = F(j * 3**h, 2**n)
            A, Q, K, bulk = phase(rows, n, R)
            den = R * 6**h
            output["singleton_phases"].append(
                dict(
                    n=n,
                    h=h,
                    j=j,
                    singletons=2**n > j**3 - 1,
                    mass=str(K / den),
                    bulk=str(bulk / den),
                    initial=str(R * A / den),
                    terminal=str(Q / den),
                    cancel_ratio=float((abs(R * A) + abs(Q)) / (K + bulk)),
                )
            )
    n = 60
    x, o = orbit(5, n, 3, -1)
    j = (3**o).bit_length() - n
    U = F(3**o, 2**n)
    output["minus_localization_control"] = dict(
        source=5,
        n=n,
        o=o,
        j=j,
        x=x,
        lambda_=str(U),
        theta=str(F(x) / U),
        own_term=str(max(F(0), 1 - F(x) / (j * U))),
        first_three=[orbit(5, k, 3, -1)[0] for k in range(4)],
    )
    return output
