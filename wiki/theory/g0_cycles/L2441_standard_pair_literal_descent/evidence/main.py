"""Exact checks for L2441; run from the repository root with uv run --no-sync.

Default and --quick do the same few-second checks. Integer/rational arithmetic
checks the finite induction sample, literal rows and four ordinary controls.
The infinite induction and conductor transfer remain mathematical proofs.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Report a mathematical obligation without optimized-away assertions."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(w: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Compose the exact length, exponent sum, numerator and conductor."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def delta(w: tuple[int, ...], v: tuple[int, ...]) -> int:
    """Compute the affine interpolation determinant."""
    return data(w)[2] * data(v)[3] - data(v)[2] * data(w)[3]


def unit(n: int) -> bool:
    """Decide whether a nonzero integer has only factors two and three."""
    if not n:
        return False
    n = abs(n)
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


def branch_map(w: tuple[int, ...]) -> tuple[F, F]:
    """Compose every branch independently as rational affine coefficients."""
    a, b = F(1), F(0)
    for e in w:
        a, b = 3 * a / 2**e, (3 * b + 1) / 2**e
    return a, b


def compose(h: tuple[F, F], g: tuple[F, F]) -> tuple[F, F]:
    """Compose two affine coefficient pairs in the specified order."""
    return h[0] * g[0], h[0] * g[1] + h[1]


def controls() -> None:
    """Keep the four ordinary comparison cycles with their exact valuations."""
    for mul, sign, start, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        x = start
        for e in word:
            y = mul * x + sign
            require(y % 2**e == 0 and (y // 2**e) % 2 == 1, 'control valuation')
            x = y // 2**e
            require(x > 0, 'positive control')
        require(x == start, 'control closes')


def main() -> int:
    """Run every declared exact check and propagate failure."""
    evidence_parser(__doc__).parse_args()
    frontier = [((1,), (2,))]
    for _ in range(9):
        children = []
        for w, v in frontier:
            det = delta(w, v)
            require(det > 0 and unit(det), 'positive unit determinant')
            require(delta(w, w + v) == 2 ** sum(w) * det, 'left induction identity')
            require(delta(w + v, v) == 3 ** len(v) * det, 'right induction identity')
            targets = tuple(
                (1,) * (len(z) - 1) + (sum(z) - len(z) + 1,) for z in (w, v)
            )
            n1, d1 = data(w)[2:]
            n2, d2 = data(v)[2:]
            m1, m2 = (data(t)[2] for t in targets)
            u, b = F(m1 * d2 - m2 * d1, det), F(n1 * m2 - n2 * m1, det)
            require(
                unit(u.denominator) and unit(b.denominator), 'admissible coefficients'
            )
            for source, target in zip((w, v), targets, strict=True):
                require(
                    compose((u, b), branch_map(source))
                    == compose(branch_map(target), (u, b)),
                    'both incident affine coefficients',
                )
                require(
                    sum(e > 1 for e in target) <= sum(e > 1 for e in source),
                    'no exit increase',
                )
            source, target = w + v + w, targets[0] + targets[1] + targets[0]
            n, d = data(source)[2:]
            require(
                u * F(n, d) + b == F(data(target)[2], d), 'whole concatenation closure'
            )
            children.extend(((w, w + v), (w + v, v)))
        frontier = children
    controls()
    # The denominator-five control is transported within its own rational fiber.
    w, v = (1, 2), (1, 2, 2)
    t, tp = (1, 2), (1, 1, 3)
    det = delta(w, v)
    u = F(data(t)[2] * data(v)[3] - data(tp)[2] * data(w)[3], det)
    b = F(data(w)[2] * data(tp)[2] - data(v)[2] * data(t)[2], det)
    require(u * F(23, 5) + b == F(19, 5), 'rational denominator-five transfer')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
