"""Exact finite lift identities and forced paths; infinite conclusions use the proof."""

from fractions import Fraction
from math import isqrt


def check(condition):
    if not condition:
        raise AssertionError("Exact integer-lift check failed")


def center(x, q):
    return (x + q // 2) % q - q // 2


def depth(x):
    check(x)
    return (abs(x) & -abs(x)).bit_length() - 1


def f(x):
    return Fraction(1 << depth(x), x * x)


def partial(q, r, radius):
    return sum((f(r + k * q) for k in range(-radius, radius + 1)), Fraction())


def path(q, r, pairs):
    rows = []
    for b in pairs:
        q //= 9
        r = center(r * pow(2, -b, q), q)
        rows.append((q, r))
    return rows


def checks():
    checks = 0
    for N in range(1, 7):
        q = 3**N
        for r in range(-min(q // 2, 75), min(q // 2, 75) + 1):
            if r % 3 == 0:
                continue
            val = partial(q, r, 64)
            check(f(r) <= val <= Fraction(20, abs(r)))
            check(val == partial(q, -r, 64))
            checks += 2

    # Independent enumeration of both sides of the exact lift change of variable.
    # The finite cutoff is |x| <= X on both sides; it is NOT |y| <= X.
    for N in range(3, 8):
        q = 3 ** (N - 2)
        for r in (1, 2, -1, 4, -7):
            if r % 3 == 0:
                continue
            for B in (2, 3, 5, 8):
                X = 513
                lhs = Fraction()
                rhs = Fraction()
                for b in range(2, B + 1):
                    residue = r * pow(2, -b, q) % q
                    for y in range(-(X // (1 << b)), X // (1 << b) + 1):
                        if y and y % q == residue:
                            lhs += Fraction(b - 1, 1 << b) * f(y)
                for x in range(-X, X + 1):
                    if x and x % q == r % q:
                        d = min(B, depth(x))
                        rhs += Fraction(d * (d - 1), 2) * f(x)
                check(lhs == rhs)
                checks += 1

    rows = []
    for m in range(1, 7):
        # Conductor subsequences ensure the reciprocal witness has the exact
        # odd centered successor printed in the proof.
        period = 1 << (2 * m - 1)
        h = 1 + period * max(1, (80 + period - 1) // period)
        q1 = 3**h
        q0 = 3 ** (h + 2 * m)
        D = isqrt(q1).bit_length() - 1 - 2 * m - 4
        check(D > 0)
        r0 = (1 << (D + 2 * m)) - q1
        trace = path(q0, r0, [2] * m)
        check(trace[-1] == (q1, 1 << D))
        neg = path(q0, -r0, [2] * m)
        check(neg == [(q, -r) for q, r in trace])
        check(r0 % 3 and abs(r0) <= q0 // 2)
        direct_ratio_lower = Fraction(3, 16) ** m * Fraction(abs(r0), 20 << D)
        check(direct_ratio_lower > 1)
        checks += 5

        k = ((1 << (2 * m)) - 1) // 3
        r1 = (1 + k * q1) // (1 << (2 * m))
        trace1 = path(q0, 1, [2] * m)
        check(trace1[-1] == (q1, r1))
        check(r1 % 2 and r1 % 3 and r1 <= q1 // 2)
        inverse_ratio_lower = Fraction(3, 16) ** m * Fraction(r1, 20)
        check(inverse_ratio_lower > 1)
        completed_ratios = {}
        for w in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            total = Fraction()
            for j in range((h - 1) // 2 + 1):
                qt = 3 ** (h - 2 * j)
                ut = center(r1, qt)
                check((4**m * ut - 1) % qt == 0)
                check(abs(ut) * 4**m >= qt - 1)
                total += w**j / qt
                checks += 2
            completed_upper = 40 * 4**m * total
            completed_ratio = Fraction(3, 16) ** m / completed_upper
            check(completed_ratio > 1)
            completed_ratios[str(w)] = str(completed_ratio)
            checks += 1
        # Wrong full-conductor simplification is visibly false.
        check((r0 - (1 << (D + 2 * m))) % q0 != 0)
        checks += 4
        rows.append({
            "block_pairs": m,
            "h": h,
            "D": D,
            "input": str(r0),
            "output": str(1 << D),
            "direct_ratio_lower": str(direct_ratio_lower),
            "inverse_ratio_lower": str(inverse_ratio_lower),
            "inverse_completed_ratio_lower": completed_ratios,
        })

    # Negation and the direct-return identity work at other odd multipliers;
    # none of the preceding inequalities is an integer-orbit claim.
    for base in (3, 5, 7):
        for h in range(12, 30):
            q = base**h
            D = q.bit_length() // 3
            r = (1 << (D + 2)) - q
            check(center(r * pow(4, -1, q), q) == 1 << D)
            checks += 1

    return {"checks": checks, "forced_block_witnesses": rows}
