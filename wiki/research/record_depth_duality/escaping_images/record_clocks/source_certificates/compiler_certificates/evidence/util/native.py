"""Exact tests of native grammar-changing affine images; not source exclusion."""

from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter

P, Q, A, R = 243, 128, 106, 115


def offset(word):
    slope, carry, den = 1, 0, 1
    for bit in word:
        if bit:
            slope, carry = 3 * slope, 3 * carry + den
        den *= 2
    return slope, carry, den


def native_words(n):
    rows = {}
    for ones in combinations(range(7 * n), 5 * n):
        word = tuple(int(i in ones) for i in range(7 * n))
        slope, carry, den = offset(word)
        if not (slope == P**n and den == Q**n):
            raise ArithmeticError(
                'Certificate obligation failed: slope == P ** n and den == Q ** n'
            )
        if not (carry not in rows):
            raise ArithmeticError('Certificate obligation failed: carry not in rows')
        rows[carry] = ''.join(map(str, word))
    return rows


def cubes(rows):
    bs = set(rows)
    out = []
    cube_counts = Counter()

    def grow(base, vertices, weights):
        for w in sorted(
            b - base
            for b in bs
            if b > base and (not weights or b - base >= weights[-1])
        ):
            nxt = {v + w for v in vertices}
            if not nxt <= bs:
                continue
            ww = weights + (w,)
            cube_counts[len(ww)] += 1
            for signs in product((1, -1), repeat=len(ww)):
                ss = sum(a * s for a, s in zip(ww, signs))
                neg = sum(a for a, s in zip(ww, signs) if s < 0)
                intercept = base + neg
                if (A * ss - intercept) % R == 0:
                    out.append(
                        dict(
                            base=base,
                            weights=ww,
                            signs=signs,
                            constant=(A * ss - intercept) // R,
                            intercept=intercept,
                        )
                    )
            grow(base, vertices | nxt, ww)

    for base in sorted(bs):
        grow(base, {base}, ())
    return out, dict(sorted(cube_counts.items()))


def source(bits):
    carry = 0
    for i, b in enumerate(bits):
        carry = P * carry + (A + b) * Q**i
    mod = Q ** len(bits)
    return (-carry * pow(P ** len(bits), -1, mod)) % mod or mod


def collatz(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def replay(bits, u, c, n, original_g=None):
    g = source(bits) if original_g is None else original_g
    y = u * g + c
    if not (y > 0):
        raise ArithmeticError('Certificate obligation failed: y > 0')
    out = []
    for j in range(0, len(bits), n):
        start = y
        word = []
        for _ in range(7 * n):
            word.append(y % 2)
            y = collatz(y)
        if not (sum(word) == 5 * n):
            raise ArithmeticError('Certificate obligation failed: sum(word) == 5 * n')
        for bit in bits[j : j + n]:
            if not ((P * g + A + bit) % Q == 0):
                raise ArithmeticError(
                    'Certificate obligation failed: (P * g + A + bit) % Q == 0'
                )
            g = (P * g + A + bit) // Q
        if not (y == u * g + c):
            raise ArithmeticError('Certificate obligation failed: y == u * g + c')
        out.append(dict(start=str(start), end=str(y), word=''.join(map(str, word))))
    return out


def group_test(n, umax=35):
    rows = native_words(n)
    bs = set(rows)
    pn, qn = P**n, Q**n
    rn = pn - qn
    inputs = []
    for bits in product((0, 1), repeat=n):
        carry = 0
        for i, b in enumerate(bits):
            carry = P * carry + (A + b) * Q**i
        inputs.append((bits, carry))
    mappings = []
    for u in range(1, umax + 1):
        # Necessary range from the first (all zero) input suffices to bound c.
        b0 = inputs[0][1] * u
        lo = -((-(b0 - max(bs))) // rn)
        hi = (b0 - min(bs)) // rn
        for c in range(lo, hi + 1):
            words = [rows.get(u * b - rn * c) for bits, b in inputs]
            if all(w is not None for w in words):
                witnesses = replay(
                    tuple(int(b) for bits, _ in inputs for b in bits), u, c, n
                )
                mappings.append(dict(u=u, c=c, words=words, replay=witnesses))
    return dict(n=n, output_words=len(rows), tested_u_max=umax, mappings=mappings)


def certify():
    rows = native_words(1)
    cub, counts = cubes(rows)
    if not (len(cub) == 18):
        raise ArithmeticError('Certificate obligation failed: len(cub) == 18')
    minimal = []
    for row in cub:
        signed = [a * s for a, s in zip(row['weights'], row['signs'])]
        if len(signed) == 1:
            if not (signed[0] > 0):
                raise ArithmeticError('Certificate obligation failed: signed[0] > 0')
            val = F(signed[0])
            exponents = [0]
        else:
            if not (len(signed) == 2 and sorted(row['signs']) == [-1, 1]):
                raise ArithmeticError(
                    "Certificate obligation failed: len(signed) == 2 and sorted(row['signs']) == [-1, 1]"
                )
            neg = -min(signed)
            pos = max(signed)
            # Both exponents nonnegative and distinct. Divide by their common
            # power; negative at zero yields a value larger than positive at zero.
            if not (F(pos, neg) < F(P, Q) ** 2):
                raise ArithmeticError(
                    'Certificate obligation failed: F(pos, neg) < F(P, Q) ** 2'
                )
            # A positive coefficient at the later index is increasing with
            # the gap.  In the other order, every gap >=2 is already negative.
            vals = []
            v = pos - neg * F(P, Q)
            if v > 0:
                vals.append((v, [1, 0]))
            v = pos * F(P, Q) - neg
            if v > 0:
                vals.append((v, [0, 1]))
            if not vals:
                continue
            val, exponents = min(vals)
        if not (val >= 17):
            raise ArithmeticError('Certificate obligation failed: val >= 17')
        minimal.append(dict(**row, min_ratio_to_g=str(val), exponents=exponents))
    controls = []
    for multiplier, sign, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        cycle = []
        while x not in cycle:
            cycle.append(x)
            x = (multiplier * x + sign) // 2 if x % 2 else x // 2
            if not (len(cycle) < 100):
                raise ArithmeticError('Certificate obligation failed: len(cycle) < 100')
        if not (x == start):
            raise ArithmeticError('Certificate obligation failed: x == start')
        controls.append(dict(multiplier=multiplier, sign=sign, cycle=cycle))
    results = dict(
        native_words=rows,
        cube_counts=counts,
        cubes=minimal,
        grouping=[group_test(n) for n in (1, 2, 3)],
        controls=controls,
    )
    return results


def g_word(bits):
    """Reconstruct one positive source, its native seven-step path, and gaps."""
    g = source(bits)
    replay(bits, 36, 31, 1, original_g=g)
    values = [g]
    for bit in bits:
        numerator = P * g + A + bit
        if numerator % Q:
            raise ArithmeticError('nonintegral input macro')
        g = numerator // Q
        values.append(g)
    return values
