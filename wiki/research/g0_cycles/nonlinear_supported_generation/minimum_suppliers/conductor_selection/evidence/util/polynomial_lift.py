"""Sharp degree/conductor test and a literal nonlinear conductor lift."""

from storage import output_path
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import json
from transfer_checks import word_at_min, cycle, affine


def e_part(e, d):
    ans = 1
    while (g := gcd(e, d)) > 1:
        ans *= g
        e //= g
    return ans


def coefficients(q, r, degree):
    d = q.denominator
    Y = q.numerator
    g = e_part(degree, d)
    modulus = d * g
    if not modulus % r.denominator == 0:
        raise RuntimeError('Failed obligation: modulus % r.denominator == 0')
    Z = int(r * modulus)
    b = -Z * pow(pow(-Y, degree, modulus), -1, modulus) % modulus
    if not b:
        b = modulus
    a = F(b * d ** (degree - 1), g)
    coeff = [a * comb(degree, j) * (-q) ** (degree - j) for j in range(degree + 1)]
    coeff[0] += r
    if not all((c.denominator == 1 for c in coeff)):
        raise RuntimeError(
            'Failed obligation: all((c.denominator == 1 for c in coeff))'
        )
    return (a, b, coeff)


def main():
    U = word_at_min(47, 125)
    W = word_at_min(1163, 3125)
    q, r = (cycle(U)[0], cycle(W)[0])
    if not (q == F(47, 125) and r == F(1163, 3125) < q):
        raise RuntimeError(
            'Failed obligation: q == F(47, 125) and r == F(1163, 3125) < q'
        )
    if not (len(U) == 19 and sum(U) == 33):
        raise RuntimeError('Failed obligation: len(U) == 19 and sum(U) == 33')
    if not (len(W) == 95 and sum(W) == 165):
        raise RuntimeError('Failed obligation: len(W) == 95 and sum(W) == 165')
    degree = 25
    V = W * 5
    a, b, coeff = coefficients(q, r, degree)
    us, ub = affine(U)
    vs, vb = affine(V)
    if not (vs == us**degree and vb == (1 - vs) * r):
        raise RuntimeError(
            'Failed obligation: vs == us ** degree and vb == (1 - vs) * r'
        )
    if not ub == (1 - us) * q:
        raise RuntimeError('Failed obligation: ub == (1 - us) * q')
    if not all((x.denominator in (125,) for x in cycle(U))):
        raise RuntimeError(
            'Failed obligation: all((x.denominator in (125,) for x in cycle(U)))'
        )
    if not all((x.denominator in (3125,) for x in cycle(W))):
        raise RuntimeError(
            'Failed obligation: all((x.denominator in (3125,) for x in cycle(W)))'
        )
    if not all((1163 % p for p in range(2, 35))):
        raise RuntimeError('Failed obligation: all((1163 % p for p in range(2, 35)))')
    if not all((x.numerator % 1163 for x in cycle(U))):
        raise RuntimeError(
            'Failed obligation: all((x.numerator % 1163 for x in cycle(U)))'
        )
    if not cycle(W)[0].numerator == 1163:
        raise RuntimeError('Failed obligation: cycle(W)[0].numerator == 1163')
    for word, d in ((U, 125), (W, 3125)):
        if not not any(
            (
                len(word) % k == 0 and word == word[:k] * (len(word) // k)
                for k in range(1, len(word))
            )
        ):
            raise RuntimeError(
                'Failed obligation: not any((len(word) % k == 0 and word == word[:k] * (len(word) // k) for k in range(1, len(word))))'
            )
        for x, e in zip(cycle(word), word):
            y = int(x * d)
            v = 3 * y + d
            if not (v & -v).bit_length() - 1 == e:
                raise RuntimeError('Failed obligation: (v & -v).bit_length() - 1 == e')
    report = dict(
        source_word=U,
        primitive_target_word=W,
        target_repeats=5,
        source=str(q),
        target=str(r),
        degree=degree,
        leading_coefficient=str(a),
        b=b,
        coefficient_denominators=sorted({c.denominator for c in coeff}),
        source_clock=[len(U), sum(U)],
        primitive_target_clock=[len(W), sum(W)],
        complete_target_clock=[len(V), sum(V)],
        source_conductor=str(2 ** sum(U) - 3 ** len(U)),
        constant_coefficient=str(coeff[0]),
    )
    output_path('polynomial_lift.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    count = 0
    for d in (5, 7, 13, 25, 35, 125):
        for Y in range(1, 2 * d, 2):
            if gcd(Y, d) > 1:
                continue
            for e in (1, 2, 5, 7, 10, 13, 25):
                Q = d * e_part(e, d)
                for f in (x for x in range(1, Q + 1) if Q % x == 0):
                    coefficients(F(Y, d), F(1, f), e)
                    count += 1
    print('sharp-conductor sufficiency arithmetic cases', count)


if __name__ == '__main__':
    main()
