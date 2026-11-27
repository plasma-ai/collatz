"""Check the mixed closed returns and their exact native realizations.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L8612_seventeen_mixed_closed_returns/evidence/main.py
Runtime is a few seconds or less. Arithmetic is exact; all inputs are below.
The finite generator samples calibrate the symbolic loop proof, and do not
assert a universal paired-source selector or exhibit a nontrivial integer cycle.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser

STATES = {
    'U': (1, 0, F(3)),
    'J': (4, -1, F(5)),
    'H': (2, -1, F(1)),
    'W': (1, -1, F(7, 3)),
    'X': (3, -1, F(37, 3)),
    'T': (2, 0, F(11)),
    'V': (3, 0, F(13)),
    'B': (3, 0, F(29)),
    'Q': (0, 0, F(3)),
    'G': (-1, 0, F(1)),
    'R': (0, 0, F(2)),
}
ROWS = (
    ('U', 1, '311', 'U'),
    ('U', 2, '2121', 'U'),
    ('U', 0, '1', 'J'),
    ('J', 1, '5111', 'U'),
    ('J', 0, '42', 'H'),
    ('H', 0, '22', 'H'),
    ('H', 1, '3111', 'U'),
    ('W', 1, '122', 'W'),
    ('W', 2, '1111', 'X'),
    ('X', 0, '113', 'T'),
    ('T', 0, '12', 'V'),
    ('V', 1, '511', 'U'),
    ('V', 2, '4121', 'U'),
    ('V', 0, '3', 'J'),
    ('J', 2, '6111', 'W'),
    ('H', 2, '4111', 'W'),
    ('X', 1, '1112', 'B'),
    ('B', 1, '422', 'Q'),
    ('Q', 0, '13', 'R'),
    ('Q', 0, '14', 'G'),
    ('G', 0, '22', 'G'),
    ('G', 0, '21', 'R'),
    ('R', 2, '311', 'W'),
)
OFFSETS = (0, 1, 5)


def valuation(x: F) -> int:
    """The dyadic valuation of a nonzero rational."""
    if not x:
        raise ValueError('zero has no finite valuation')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def rho(word: tuple[int, ...]) -> int:
    """Numerator of the complete target affine word."""
    r = a = 0
    for e in word:
        r = 3 * r + 2**a
        a += e
    return r


def source_data(labels: tuple[int, ...]) -> tuple[int, int, int]:
    """Counts and offset of the single source composition."""
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * OFFSETS[s]
        k += s + 2
        a += s + 4
    return k, a, d


def chart(state: str, w: F) -> F:
    """Evaluate a displayed affine chart."""
    h, j, b = STATES[state]
    return 17 * F(2) ** h * F(3) ** j * w + b


def identity(
    initial: str,
    labels: tuple[int, ...],
    word: tuple[int, ...],
    final: str,
    check: Checker,
) -> None:
    """Check both clock equations and both affine coefficients."""
    k, a, d = source_data(labels)
    h, j, _ = STATES[initial]
    hp, jp, _ = STATES[final]
    check.check('odd clock', len(word) == k + jp - j)
    check.check('division clock', sum(word) == a + h - hp)
    for w in (F(0), F(1)):
        y = (3 ** len(word) * chart(initial, w) + rho(word)) / 2 ** sum(word)
        check.check(
            'complete affine equality', y == chart(final, (3**k * w + d) / 2**a)
        )


def closed(
    initial: str,
    labels: tuple[int, ...],
    word: tuple[int, ...],
    blocks: int,
    check: Checker,
) -> F:
    """Check the complete rational source, target and denominator interface."""
    identity(initial, labels, word, initial, check)
    k, a, d = source_data(labels)
    delta = 2**a - 3**k
    check.check('positive full conductor', delta > 0)
    w = F(d, delta)
    x = 18 * w + 1
    y = chart(initial, w)
    check.check('closed target equation', y == F(rho(word), delta))
    check.check('full denominator containment', x.denominator % y.denominator == 0)
    check.check(
        'strict block count', sum(e > 1 for e in word) == blocks < 2 * len(labels)
    )
    sx = x
    for s in labels:
        for e in (1,) * s + (2, 2):
            check.check('native source exponent', valuation(3 * sx + 1) == e)
            sx = (3 * sx + 1) / 2**e
    check.check('native source closure', sx == x)
    ty = y
    for e in word:
        check.check(
            'native positive target exponent', ty > 0 and valuation(3 * ty + 1) == e
        )
        ty = (3 * ty + 1) / 2**e
    check.check('native target closure', ty == y)
    period = next(
        length
        for length in range(1, len(word) + 1)
        if len(word) % length == 0 and word == word[:length] * (len(word) // length)
    )
    primitive = word[:period]
    check.check(
        'primitive original rank',
        (sum(primitive) - period, sum(e > 1 for e in primitive))
        < (a - k, 2 * len(labels)),
    )
    return y


def main() -> int:
    """Replay identities, generators, complete returns and native controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check.check('row count', len(ROWS) == 23)
    for initial, label, text, final in ROWS:
        identity(initial, (label,), tuple(map(int, text)), final, check)
    for c in range(1, 129):
        uw = (1, 6, 1, 1, 1) if c == 1 else (1, 4, 2) + (2, 2) * (c - 2) + (4, 1, 1, 1)
        identity('U', (0,) * c + (2,), uw, 'W', check)
        head = (1, 1, 1, 1, 1, 1, 1, 2, 4, 2, 2)
        middle = (1, 3) if c == 1 else (1, 4) + (2, 2) * (c - 2) + (2, 1)
        word = head + middle + (3, 1, 1)
        labels = (2, 1, 1) + (0,) * c + (2,)
        check.check(
            '211-zero generator counts',
            source_data(labels)[:2] == (2 * c + 14, 4 * c + 22),
        )
        closed('W', labels, word, 6 if c == 1 else 2 * c + 3, check)
    head = (1, 1, 1, 1, 1, 1, 3, 1, 2)
    identity('W', (2, 0, 0, 2), (*head, 4, 1, 2, 1), 'U', check)
    for d in range(2, 129):
        tail = (
            (5, 1, 1)
            if d == 2
            else (3, 5, 1, 1, 1)
            if d == 3
            else (3, 4, 2) + (2, 2) * (d - 4) + (3, 1, 1, 1)
        )
        identity('W', (2,) + (0,) * d + (1,), head + tail, 'U', check)
        if d >= 3:
            tail = (
                (3, 6, 1, 1, 1)
                if d == 3
                else (3, 4, 2) + (2, 2) * (d - 4) + (4, 1, 1, 1)
            )
            closed('W', (2,) + (0,) * d + (2,), head + tail, 2 * d - 2, check)
    fixture = (1, 2, 2) * 2 + (1, 1, 1, 1, 1, 1, 3, 1, 2, 3, 6, 1, 1, 1)
    y = closed('W', (1, 1, 2, 0, 0, 0, 2), fixture, 8, check)
    check.check('displayed rational fixture', y == F(7683786035, 1956154969))
    for multiplier, forcing, initial in (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ):
        y = F(initial)
        seen: set[F] = set()
        for _ in range(100):
            if y in seen:
                break
            seen.add(y)
            n = multiplier * y + forcing
            y = n / 2 ** valuation(n)
        check.check('native control closes', y == initial)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
