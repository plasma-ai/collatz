"""Exact source-reference and common-outer witnesses.

Checks rational block minimization, eighteen feedback choices and their
integer realizers, full periodic controls, finite alternative-route witnesses,
and the algebraic full-tail selector overrun. Default and --quick agree.
SymPy and tools are required. Writes nothing; no Haar or H1 certificate.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F

import sympy as sp
from util.interval_certificate import certify

from tools import Checker, evidence_parser


def orbit(n: int, count: int, a: int = 3, toll: int = 1) -> list[int]:
    """Return the literal shortcut states, without a stopping assumption."""
    xs = []
    for _ in range(count):
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + toll) // 2
    return xs


def reference(signs: list[int]) -> sp.MatrixBase:
    """Construct the literal source reference at u=-1."""
    K = len(signs) + 1
    return sp.Matrix(
        K, K, lambda i, j: int(i == j) if i <= j else signs[i - 1] * signs[i - 1 - j]
    )


def lower_ones(K: int) -> sp.MatrixBase:
    """Actual convolution at the target phase u squared equals one."""
    return sp.Matrix(K, K, lambda i, j: 1 if i >= j else 0)


def fit(R: sp.MatrixBase) -> tuple[sp.Expr, sp.MatrixBase, sp.MatrixBase]:
    """Compute the constrained minimum and inverse covariance exactly."""
    B = (sp.eye(R.rows) + R.T * R).inv()
    tau = 1 / B[0, 0]
    g = tau * B[:, 0]
    return tau, g, B - g * g.T / tau


def realizer(signs: list[int]) -> int:
    """Choose a positive representative of the finite parity residue."""
    C, odds = 0, 0
    for t, s in enumerate(signs):
        if s == -1:
            C = 3 * C + 2**t
            odds += 1
    modulus = 2 ** len(signs)
    return (-C * pow(3**odds, -1, modulus)) % modulus or modulus


def convolve(h: dict[tuple[int, int], F], graph: list[int]) -> dict[tuple[int, int], F]:
    """Multiply every time-spatial coefficient, without truncation."""
    out = defaultdict(F)
    for (j, k), c in h.items():
        for t, x in enumerate(graph):
            out[j + t, k + x] += c
    return dict(out)


def energy(coefficients: dict[tuple[int, int], F]) -> F:
    """The exact Haar squared norm of a real Laurent polynomial."""
    return sum((c * c for c in coefficients.values()), F(0))


def main() -> int:
    """Run all retained finite obligations, including under Python -O."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def check(name: str, condition: object) -> None:
        checker.check(name, bool(condition))
        if not condition:
            raise ValueError(name)

    xs = orbit(3, 5)
    R = reference([1 - 2 * (x % 2) for x in xs[:4]])
    tr, _, _ = fit(R)
    t5, _, _ = fit(lower_ones(5))
    t4, _, _ = fit(lower_ones(4))
    check('same-cut reference value', tr == sp.Rational(25, 6))
    check(
        'actual causal values', (t5, t4) == (sp.Rational(89, 34), sp.Rational(34, 13))
    )
    check(
        'opposite comparison signs',
        t5 / tr == sp.Rational(267, 425) and t5 / t4 == sp.Rational(1157, 1156),
    )
    check('signed resolvent q', 1 - tr / t5 == -sp.Rational(158, 267))

    for n, a, toll, K, r in (
        (3, 3, 1, 3, 4),
        (27, 3, 1, 4, 5),
        (5, 3, -1, 4, 4),
        (13, 5, 1, 7, 3),
    ):
        xs = orbit(n, K + r, a, toll)
        signs = [1 - 2 * (x % 2) for x in xs[: K + r - 1]]
        new = reference(signs)
        old, C, D = new[:K, :K], new[K:, :K], new[K:, K:]
        tau, g, V = fit(old)
        Y = C * g
        Gamma = sp.eye(r) + D * D.T + C * V * C.T
        z = Gamma.inv() * Y
        candidate = (g - V * C.T * z).col_join(-D.T * z)
        next_tau, next_g, _ = fit(new)
        tag = f'block source {n}, map {a},{toll}'
        check(tag + ' exact cost', next_tau == tau + (Y.T * z)[0])
        check(tag + ' exact minimizer', candidate == next_g)
        check(
            tag + ' all causal coordinates',
            (candidate.T * candidate)[0] + ((new * candidate).T * (new * candidate))[0]
            == next_tau,
        )
        expected_D = sp.Matrix(
            r,
            r,
            lambda i, j, signs=signs, K=K: (
                int(i == j) if i <= j else signs[K + i - 1] * signs[i - j - 1]
            ),
        )
        check(tag + ' shifted selector and original origin', expected_D == D)

    signs = []
    for _ in range(18):
        tau, g, V = fit(reference(signs))
        K = len(g)
        w = sp.Matrix([0, *signs[::-1]])
        b = (w.T * g)[0]
        sign = 1 if b >= 0 else -1
        v = sp.Matrix([1] + [sign * s for s in signs[::-1]])
        ell, eta = (v.T * V * v)[0], (v.T * g)[0]
        inc = eta**2 / (2 + ell)
        check(f'feedback bound {K}', ell <= K - 1 and inc >= sp.Rational(1, K + 1))
        signs.append(sign)
        new_tau, _, _ = fit(reference(signs))
        check(f'feedback direct inversion {K}', new_tau == tau + inc)
        n = realizer(signs)
        actual = orbit(n, len(signs))
        check(
            f'positive integer realization {K}',
            all(x > 0 for x in actual) and [1 - 2 * (x % 2) for x in actual] == signs,
        )
    check(
        'retained feedback word',
        ''.join(str((1 - s) // 2) for s in signs) == '011000101111101001',
    )
    check('retained feedback source', realizer(signs) == 211462)
    check(
        'retained feedback cost',
        new_tau == sp.Rational(536112448726534, 46553330326033),
    )
    check(
        'harmonic lower bound',
        new_tau >= 1 + sum(sp.Rational(1, j) for j in range(1, 20)),
    )

    # Fully charged periodic controls and source-indexed covariant corrections.
    for n, a, toll, p in ((1, 3, -1, 1), (5, 3, -1, 3), (13, 5, 1, 7)):
        graph = orbit(n, 2 * p, a, toll)
        check(f'periodic source {n},{a},{toll}', graph[:p] == graph[p:])
        h = {(0, 0): F(1), (p, 0): F(-1)}
        check(
            f'complete periodic energy {n},{a},{toll}',
            energy(h) + energy(convolve(h, graph)) == 2 + 2 * p,
        )
    first = orbit(7, 3)
    for start in (0, 1):
        graph = first[start : start + 2]
        gap = graph[1] - graph[0]
        h = {(0, 0): F(1), (1, gap): F(-1, 3)}
        check(
            f'complete covariant source window {start}',
            energy(h) + energy(convolve(h, graph)) == F(8, 3),
        )
    check(
        'nonconstant source-indexed covariance',
        3 * (first[1] - first[0]) == 2 * (first[2] - first[1]) != 0,
    )

    # Exact first tests retained on the alternative-route research page.
    deep = 28421783759099645432693444557934690303
    graph = orbit(deep, 1194)
    even = sum(x % 2 == 0 for x in graph[:1192])
    check(
        'whole deep transient and vector predictor cost',
        graph[-1] == 1 and even == 518 and 4 + 2 * even == 1040,
    )
    for depth, n, next_core in (
        (16, 9785245695, 49036781),
        (64, deep, 143397702209100129805880471045),
    ):
        core = (n + 1) // 2**depth
        check(
            f'paired core equation {depth}',
            2 ** (depth + 1) * next_core - 3**depth * core == 1,
        )
        for value in (core, next_core):
            reduced = value
            for prime in (2, 3):
                while reduced % prime == 0:
                    reduced //= prime
            check(f'nonsmooth Fourier carrier {depth},{value}', reduced > 1)
    formal = []
    for depth in range(16, 20):
        formal.extend([-1] * depth + [1])
    check('formal word finite realizer', realizer(formal) == 8957332378192808181759)
    check(
        'formal word exact source parities',
        [1 - 2 * (x % 2) for x in orbit(realizer(formal), len(formal))] == formal,
    )

    certify(check)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
