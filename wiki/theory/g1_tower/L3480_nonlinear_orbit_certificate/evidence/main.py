"""Finite exact controls for L3480; no infinite nonvanishing assertion.

Run from the repository root with ``uv run --no-sync python`` and this path.
Python integers and Fraction independently check the retained auxiliary vectors,
window equations, certificate identity, min-plus divisibility, positive bounds,
and primitive coefficient content. Dependencies: repository tools and stdlib.
The deterministic full check takes a few seconds and is unchanged under -O.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def convolution(a: list[int], b: list[int], size: int) -> list[int]:
    """Multiply truncated coefficient lists by exact integer arithmetic."""
    out = [0] * size
    for i, x in enumerate(a):
        for j, y in enumerate(b[: max(0, size - i)]):
            out[i + j] += x * y
    return out


def evaluate(a: list[int], p: int) -> int:
    """Evaluate at 2/p after clearing the displayed degree denominator."""
    degree = len(a) - 1
    return sum(x * 2**i * p ** (degree - i) for i, x in enumerate(a))


def v2(x: int) -> int:
    """Return the dyadic valuation of a nonzero integer."""
    if not x:
        raise ValueError('v2 requires a nonzero integer')
    return (abs(x) & -abs(x)).bit_length() - 1


def min_plus(a: list[int], b: list[int]) -> list[int]:
    """Compute the truncated min-plus convolution."""
    return [min(a[i] + b[n - i] for i in range(n + 1)) for n in range(len(a))]


def orbit(seed: int, p: int, sign: int, M: int) -> tuple:
    """Collect the literal shortcut orbit through odd step M."""
    x, neven = seed, 0
    values, E, W, times = [], [], [], []
    while len(E) <= M:
        if len(values) > 100000:
            raise RuntimeError('odd-step coverage exhausted')
        values.append(x)
        if x % 2:
            E.append(neven)
            W.append(2**neven * (((p - 2) * x + sign) // 2))
            times.append(len(values) - 1)
            x = (p * x + sign) // 2
        else:
            neven += 1
            x //= 2
    f = [2**e - (2 ** E[i - 1] if i else 1) for i, e in enumerate(E)]
    return (p - 2) * seed + sign, E, W, times, values, f


def main() -> int:
    """Replay every retained finite control and propagate failed checks."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker()
    fixtures = json.loads(
        (Path(__file__).parent / 'assets' / 'auxiliaries.json').read_text()
    )
    expected = {
        (3, 1, 27, 12, 34, 2),
        (3, -1, 5, 12, 34, 2),
        (3, -1, 17, 12, 34, 2),
        (5, 1, 7, 12, 34, 2),
        (5, -1, 9, 12, 34, 2),
        (5, 1, 1, 12, 34, 2),
        (3, 1, 27, 12, 22, 1),
        (3, 1, 27, 12, 45, 3),
        (5, 1, 7, 10, 48, 4),
    }
    actual = {(f['p'], f['sign'], f['seed'], f['L'], f['M'], f['D']) for f in fixtures}
    check.check(
        'exact control domains', actual == expected and len(fixtures) == len(expected)
    )
    for fixture in fixtures:
        p, sign, seed, L, M, D = (
            fixture[k] for k in ('p', 'sign', 'seed', 'L', 'M', 'D')
        )
        label = f'p={p}, sign={sign}, seed={seed}, D={D}'
        N, E, W, times, values, f = orbit(seed, p, sign, M)
        check.check(
            label + ': integer orbit recurrence',
            all(
                2 * W[i] == (p * W[i - 1] if i else N) + sign * f[i]
                and W[i] % 2 ** E[i] == 0
                for i in range(M + 1)
            ),
        )
        powers = [[1] + [0] * M]
        for _ in range(D):
            powers.append(convolution(powers[-1], f, M + 1))
        layer, sigma = E[:], E[:]
        for _ in range(D - 1):
            layer = min_plus(layer, [0, *E[:-1]])
            sigma = [min(a, b) for a, b in zip(sigma, layer)]
        check.check(
            label + ': monotone min-plus bound',
            all(sigma[i] <= sigma[i + 1] for i in range(M))
            and sigma[M - L] >= E[math.ceil((M - L) / D) - 1],
        )
        nonzero, bounds_ok, content_ok, mutation_rejected = 0, True, True, False
        identities_ok, windows_ok = True, True
        for vector in fixture['vectors']:
            if len(vector) != D * (L + 1) or not any(vector):
                identities_ok = False
                continue
            A = [vector[k * (L + 1) : (k + 1) * (L + 1)] for k in range(D)]
            polynomial, S = [0] * (M + 1), [0] * (M + 1)
            for k in range(1, D + 1):
                prod = convolution(A[k - 1], powers[k], M + 1)
                polynomial = [a + b for a, b in zip(polynomial, prod)]
                for j in range(k):
                    prod = convolution(A[k - 1], powers[k - 1 - j], M + 1)
                    S = [a + (-sign * N) ** j * b for a, b in zip(S, prod)]
            windows_ok = windows_ok and not any(polynomial[L + 1 :])
            X = convolution(W, S, M + 1)
            a, b = [evaluate(v, p) for v in A], evaluate(polynomial[: L + 1], p)
            C = sum(a[k - 1] * (-sign * N) ** k for k in range(1, D + 1)) - b
            identities_ok = identities_ok and -sign * 2 ** (L + 1) * X[L] == C
            identities_ok = identities_ok and all(
                2 * X[n] == p * X[n - 1] for n in range(L + 1, M + 1)
            )
            precision = M + 1 + sigma[M - L]
            identities_ok = identities_ok and C % 2**precision == 0
            nonzero += bool(C)
            content = math.gcd(*a, b)
            if content:
                content_ok = content_ok and C % content == 0
                if C:
                    content_ok = content_ok and v2(C // content) >= precision - v2(
                        content
                    )
            else:
                content_ok = content_ok and C == 0
            H = max(map(abs, vector))
            if sign == 1:
                F = sum(f[n] * Fraction(2, p) ** n for n in range(L + 1))
                alpha = N + F
                bound = Fraction(2 * p, p - 2) * p**L * H * alpha**D
                bounds_ok = bounds_ok and abs(C) < bound
                if len(set(values[: times[L]])) == times[L]:
                    bounds_ok = bounds_ok and alpha <= N * (times[L] + 1)
                if content:
                    bounds_ok = (
                        bounds_ok and abs(Fraction(C, content)) < bound / content
                    )
            # A unit change to a coefficient with a nonzero window column must fail.
            for k in range(D):
                for i in range(L + 1):
                    if any(powers[k + 1][n - i] for n in range(L + 1, M + 1)):
                        changed = [
                            polynomial[n] + powers[k + 1][n - i]
                            for n in range(L + 1, M + 1)
                        ]
                        mutation_rejected = mutation_rejected or any(changed)
        check.check(
            label + ': nonempty exact window fixtures',
            bool(fixture['vectors']) and windows_ok,
        )
        check.check(label + ': nonlinear certificate and divisibility', identities_ok)
        check.check(label + ': finite positive bounds', bounds_ok)
        check.check(label + ': primitive coefficient content', content_ok)
        check.check(
            label + ': coefficient mutation breaks the window', mutation_rejected
        )
        if (p, sign, seed) in {(3, -1, 5), (3, -1, 17), (5, 1, 1)}:
            check.check(label + ': periodic control certificates vanish', nonzero == 0)
        else:
            check.check(label + ': nonzero certificate present', nonzero > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
