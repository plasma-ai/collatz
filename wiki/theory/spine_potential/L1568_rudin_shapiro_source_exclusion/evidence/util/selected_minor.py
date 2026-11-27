"""Check the source-selected fixed minor, full prices and explicit cutoffs."""

from fractions import Fraction

from . import rs_basis as b, rs_check as c


def main():
    qrows = b.basis(12)['rows']
    qrows[1] = [poly[1:] for poly in qrows[1]]
    cofactors = []
    for j in range(3):
        k, l = (j + 1) % 3, (j + 2) % 3
        cofactors.append(
            b.add(
                b.mul(qrows[0][k], qrows[1][l]),
                b.scale(b.mul(qrows[0][l], qrows[1][k]), -1),
            )
        )
    expected = [
        [-2, 0, 2, 0, 2, 0, 2],
        [-2, -2, 0, 4, 2, -2, 8],
        [-2, 2, 0, -4, 2, 2, 8],
    ]
    c.check(cofactors == expected, 'explicit selected-minor cofactors')
    source_cases = 0
    integer_directions = 0
    defect_cases = 0
    scales = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        beta = Fraction(q, p)
        cutoff = Fraction(p - q, 6 * p) * beta**3
        c.check((q**11 > p**7) == (p != 3), 'stronger threshold and 3/2 control')
        n = 2
        while beta ** (2**n) >= cutoff:
            n += 1
        for k in (n, n + 1):
            t = 2**k
            w = beta**t
            matrix = c.Aiter(beta, k)
            retained = [[c.val(poly, w) for poly in row] for row in qrows[:2]]
            c.check(w < cutoff and t >= 4, 'explicit integer-source cutoff')
            for y in (-17, -2, -1, 0, 1, 19):
                for sign in (-1, 1):
                    h = c.matmul([[p * (2 * y + 1), sign * (p - q), 0]], matrix)[0]
                    c.check(
                        h[1] + h[2]
                        == sign * (p - q) * sum(b.rs(j) * beta**j for j in range(t)),
                        'transport retains the exact truncated series',
                    )
                    c.check(
                        c.det([h] + retained) != 0, 'integer source selects cheap minor'
                    )
                    integer_directions += 1
            for sign in (-1, 1):
                digits = [(1 + sign * b.rs(j)) // 2 for j in range(11 * t)]
                y = c.source(p, q, digits, 0)
                c.trajectory(p, q, digits, y)
                h = c.matmul([[p * (2 * y + 1), sign * (p - q), 0]], matrix)[0]
                z = c.det([h] + retained) * p ** (7 * t - 1)
                c.check(
                    z.denominator == 1 and z != 0,
                    'nonzero selected integer determinant',
                )
                c.check(
                    c.v2(z) >= 11 * t * c.v2(q), 'selected determinant full contact'
                )
                c.check(
                    abs(z) <= 320 * (abs(y) + 1) * p ** (7 * t),
                    'selected determinant full real price',
                )
                source_cases += 1
            if k == n:
                length = 11 * t
                for last in (t, length - 1):
                    signs = [b.rs(j) * (-1 if j <= last else 1) for j in range(length)]
                    correction = c.val(
                        [signs[j] - b.rs(j) for j in range(length)], beta
                    )
                    for sign in (-1, 1):
                        digits = [(1 + sign * value) // 2 for value in signs]
                        y = c.source(p, q, digits)
                        c.trajectory(p, q, digits, y)
                        h = c.matmul([[p * (2 * y + 1), sign * (p - q), 0]], matrix)[0]
                        h[0] += sign * (p - q) * correction
                        z = c.det([h] + retained) * p ** (max(last, t - 1) + 6 * t)
                        c.check(
                            y >= 1 and w <= Fraction(1, 8), 'positive prefix cutoff'
                        )
                        c.check(
                            z.denominator == 1 and z != 0,
                            'selected positive prefix integer',
                        )
                        c.check(
                            c.v2(z) >= length * c.v2(q),
                            'selected positive prefix contact',
                        )
                        c.check(
                            abs(z)
                            <= 640 * (y + 1) * p ** (max(last, t - 1) + 6 * t + 1),
                            'selected positive prefix complete price',
                        )
                        defect_cases += 1
                c.check(
                    q ** (11 * t) < p ** (17 * t),
                    'selected literal-prefix price still loses',
                )
            scales.append((p, q, t))
    return dict(
        finite_source_cases=source_cases,
        integer_directions=integer_directions,
        selected_defect_cases=defect_cases,
        scales=scales,
    )
