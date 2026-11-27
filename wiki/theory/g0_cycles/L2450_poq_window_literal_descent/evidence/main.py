"""Exact checks for L2450, from the repository root with uv run --no-sync.

Full and quick have identical scope: three affine rows, every admitted cyclic
coding through eight blocks, actual ordinary windows and four cycle controls.
Expected runtime is a few seconds. Infinite composition and conductor transfer
are proved in the accompanying proof, not inferred from this finite census.
"""

from __future__ import annotations

from collections.abc import Iterable
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
BLOCKS = {'O': (1,), 'P': (1, 2), 'Q': (1, 2, 2)}
ROWS = {'P': (1, 2), 'Q': (3, 1, 1), 'POQ': (1, 1, 1, 2, 3, 1)}
H = F(37, 24), F(65, 24)
Word = tuple[int, ...]
Affine = tuple[F, F]


def require(condition: object, label: str) -> None:
    """Record each obligation even under optimized Python."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def word(names: Iterable[str]) -> Word:
    """Expand the specified source block names."""
    return tuple(a for name in names for a in BLOCKS[name])


def data(w: Word) -> tuple[int, int, int, int]:
    """Compute length, sum, numerator and conductor."""
    n, a = 0, 0
    for exponent in w:
        n, a = 3 * n + 2**a, a + exponent
    return len(w), a, n, 2**a - 3 ** len(w)


def branch(w: Word, multiplier: int = 3, sign: int = 1) -> Affine:
    """Compose the original branch formulas."""
    u, v = F(1), F(0)
    for exponent in w:
        u, v = multiplier * u / 2**exponent, (multiplier * v + sign) / 2**exponent
    return u, v


def compose(f: Affine, g: Affine) -> Affine:
    """Return f composed with g."""
    return f[0] * g[0], f[0] * g[1] + f[1]


def literal(x: int, w: Word, multiplier: int = 3, sign: int = 1) -> int:
    """Check every ordinary phase and exact valuation."""
    for exponent in w:
        require(x > 0 and x % 2 == 1, 'positive odd ordinary vertex')
        raw = multiplier * x + sign
        require(
            raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1, 'exact valuation'
        )
        x = raw // 2**exponent
    return x


def main() -> int:
    """Replay all finite obligations and comparison controls."""
    evidence_parser(__doc__).parse_args()
    for name, target in ROWS.items():
        source = word(name)
        k, a, n, delta = data(source)
        kt, at, nt, _ = data(target)
        require((k, a) == (kt, at), 'equal row totals')
        require(24 * nt == 37 * n + 65 * delta, 'exact numerator identity')
        require(
            compose(H, branch(source)) == compose(branch(target), H),
            'both affine coefficients',
        )
        require(
            sum(e > 1 for e in source) - sum(e > 1 for e in target) == name.count('Q'),
            'exact row saving',
        )
    for length in range(1, 9):
        for names in product('OPQ', repeat=length):
            if 'Q' not in names or any(
                name == 'O'
                and (names[(i - 1) % length] != 'P' or names[(i + 1) % length] != 'Q')
                for i, name in enumerate(names)
            ):
                continue
            triples = [
                ((i - 1) % length, i, (i + 1) % length)
                for i, name in enumerate(names)
                if name == 'O'
            ]
            occupied = [i for triple in triples for i in triple]
            require(len(occupied) == len(set(occupied)), 'cyclic triples disjoint')
            cut = triples[0][0] if triples else 0
            rotated = names[cut:] + names[:cut]
            target, offset = (), 0
            while offset < length:
                name = ''.join(rotated[offset : offset + 3])
                name = name if name == 'POQ' else rotated[offset]
                require(name in ROWS, 'complete cyclic partition')
                target += ROWS[name]
                offset += len(name)
            source = word(rotated)
            k, a, n, delta = data(source)
            kt, at, nt, _ = data(target)
            require((k, a) == (kt, at), 'complete source turn totals')
            require(24 * nt == 37 * n + 65 * delta, 'composed numerator identity')
            require(
                sum(e > 1 for e in source) - sum(e > 1 for e in target)
                == names.count('Q'),
                'full Q count saving',
            )
    for name, target in ROWS.items():
        source = word(name)
        full = source + BLOCKS['P']
        k, a, n, _ = data(full)
        modulus = 2 ** (a + 1)
        start = (2**a - n) * pow(3**k, -1, modulus) % modulus + modulus
        start += ((1 - start) * pow(modulus, -1, 3) % 3) * modulus
        literal(start, full)
        end = literal(start, source)
        y, z = H[0] * start + H[1], H[0] * end + H[1]
        require(y.denominator == z.denominator == 1, 'ordinary window boundaries')
        require(literal(int(y), target) == z, 'every inserted target vertex')
    require(
        literal(11, BLOCKS['P']) == 13 and H[0] * 11 + H[1] == F(59, 3),
        'open-window integrality control',
    )
    for q, sign, start, w in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        require(literal(start, w, q, sign) == start, 'comparison cycle retained')
    require(
        compose(H, branch(BLOCKS['P'], 5)) != compose(branch(ROWS['P'], 5), H),
        'multiplier-specific row',
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
