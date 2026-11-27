"""Exact tangent exits checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run():
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction
    from math import gcd
    from pathlib import Path

    from histories import history, odd, v2

    counts = {'ternary_exits': 0, 'quinary_exits': 0, 'algebra_cases': 0}
    samples = []
    for p, sources in [
        (3, list(range(2, 129)) + [704, 704 + 2 * 2**53]),
        (5, [4, 10, 22, 40]),
    ]:
        for z in sources:
            H = history(z, p, 2000 if p == 3 else 256)
            zs, bs, As, Es = H
            for T in range(1, len(zs)):
                if bs[T - 1] != 1 or zs[T] % 2 == 0 or zs[T] <= 1:
                    continue
                a, b = (As[T], Es[T] - 2**T)
                if not gcd(a, b) == 1:
                    raise AssertionError('Exact obligation: gcd(a, b) == 1')
                n = a * z + b
                if not n == 2**T * (zs[T] - 1):
                    raise AssertionError('Exact obligation: n == 2 ** T * (zs[T] - 1)')
                k = v2(zs[T] - 1)
                q = odd(zs[T] - 1)
                if not (odd(n) == q and gcd(a, q) == 1):
                    raise AssertionError(
                        'Exact obligation: odd(n) == q and gcd(a, q) == 1'
                    )
                zz = zs[T]
                for j in range(k):
                    if not zz % 2 == 1:
                        raise AssertionError('Exact obligation: zz % 2 == 1')
                    zz = (zz + 1) // 2
                    if T + j + 1 < len(zs):
                        if not zz == zs[T + j + 1]:
                            raise AssertionError(
                                'Exact obligation: zz == zs[T + j + 1]'
                            )
                if not zz == q + 1:
                    raise AssertionError('Exact obligation: zz == q + 1')
                if p == 5:
                    if not (z % 3 == 1 and q % 3 == 0 and (zz % 3 == 1)):
                        raise AssertionError(
                            'Exact obligation: z % 3 == 1 and q % 3 == 0 and (zz % 3 == 1)'
                        )
                A = a * a * z + 2 * a * b
                B = b * b
                if not (A * z + B == n * n and A * z + B != 0):
                    raise AssertionError(
                        'Exact obligation: A * z + B == n * n and A * z + B != 0'
                    )
                g = gcd(A, B)
                if not gcd(q, z) ** 2 % odd(g) == 0:
                    raise AssertionError(
                        'Exact obligation: gcd(q, z) ** 2 % odd(g) == 0'
                    )
                Q = Fraction(2 ** v2(n * n // g), (abs(A) + abs(B)) // g)
                bound = Fraction(z * gcd(q, z) ** 2, q * q)
                if not Q <= bound:
                    raise AssertionError('Exact obligation: Q <= bound')
                counts['ternary_exits' if p == 3 else 'quinary_exits'] += 1
                if z == 704 and T == 53:
                    samples.append(
                        dict(
                            p=p,
                            z=z,
                            T=T,
                            exit=zs[T],
                            zero_length=k,
                            q=q,
                            subsequent_exit=zz,
                            odd_content=odd(g),
                            Q=str(Q),
                            bound=str(bound),
                        )
                    )
    for z in range(2, 13):
        for a in range(1, 10):
            for b in range(-9, 10):
                if gcd(a, b) != 1:
                    continue
                n = a * z + b
                if n == 0:
                    continue
                q = odd(n)
                for delta in [-23, -2, 0, 1, 37]:
                    A = a * a * z + 2 * a * b - delta
                    B = b * b + delta * z
                    if not A * z + B == n * n:
                        raise AssertionError('Exact obligation: A * z + B == n * n')
                    g = gcd(A, B)
                    d = gcd(q, a * a * z + delta)
                    if not d * d % odd(g) == 0:
                        raise AssertionError('Exact obligation: d * d % odd(g) == 0')
                    Q = Fraction(2 ** v2(n * n // g), (abs(A) + abs(B)) // g)
                    if not Q <= Fraction(z * d * d, q * q):
                        raise AssertionError(
                            'Exact obligation: Q <= Fraction(z * d * d, q * q)'
                        )
                    counts['algebra_cases'] += 1
    if not 1 * 4 - 4 == 0:
        raise AssertionError('Exact obligation: 1 * 4 - 4 == 0')
    out = dict(counts=counts, samples=samples, all_tests_passed=True)
    return out
