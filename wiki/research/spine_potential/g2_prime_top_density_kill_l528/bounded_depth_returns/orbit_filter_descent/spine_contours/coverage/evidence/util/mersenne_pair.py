"""First test of direct exponent descent, with literal finite-prefix transfer.

The paid candidate replaces 3^d-1 by 3^(d-2)-1.  Test the possible repair
that their centered same-clock residual has a uniform bound.  A negative
integer pair supplies an exact growing residual.  Exponent lifting transfers
each finite counterexample to a positive ordinary Mersenne pair.
"""

from fractions import Fraction


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def cycle(x):
    seen = {}
    order = []
    while x not in seen:
        seen[x] = len(order)
        order.append(x)
        x = T(x)
        if not len(order) < 100000:
            raise RuntimeError("len(order) < 100000")
    cyc = order[seen[x] :]
    return {
        "cycle": cyc,
        "density": Fraction(sum(x & 1 for x in cyc), len(cyc)),
        "transient": seen[x],
    }


def counter_pair():
    for y in range(-6, -2000, -8):
        x = 9 * y + 8
        cx, cy = (cycle(x), cycle(y))
        if cx["density"] > cy["density"] and set(cy["cycle"]) != {-1}:
            return (x, y, cx, cy)
    raise AssertionError("No increasing-counter pair in tested class")


def lift_exponent(target, L):
    if not target % 8 == 3:
        raise RuntimeError("target % 8 == 3")
    e = 1
    for l in range(3, L):
        modulus = 2 ** (l + 1)
        if pow(3, e, modulus) != target % modulus:
            e += 2 ** (l - 2)
        if not pow(3, e, modulus) == target % modulus:
            raise RuntimeError("pow(3, e, modulus) == target % modulus")
    if not (e % 2 and 0 < e < 2 ** (L - 2)):
        raise RuntimeError("e % 2 and 0 < e < 2 ** (L - 2)")
    return e


def residual(x, y, L):
    k, C = (2, Fraction(0))
    rows = []
    for t in range(L):
        A = Fraction(3) ** k
        if not x + 1 == A * (y + 1) + C:
            raise RuntimeError("x + 1 == A * (y + 1) + C")
        u, v = (x & 1, y & 1)
        if (u, v) == (1, 1):
            C = 3 * C / 2
        elif (u, v) == (0, 0):
            C = (C + 1 - A) / 2
        elif (u, v) == (1, 0):
            C = 3 * (C - A) / 2
        else:
            C = (C + 1) / 2
        k += u - v
        x, y = (T(x), T(y))
        if not x + 1 == Fraction(3) ** k * (y + 1) + C:
            raise RuntimeError("x + 1 == Fraction(3) ** k * (y + 1) + C")
        rows.append({"t": t + 1, "x": x, "y": y, "k": k, "C": str(C)})
    return rows
