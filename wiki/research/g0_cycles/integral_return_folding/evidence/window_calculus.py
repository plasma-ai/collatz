# evidence: entry
"""Exact finite replay of window_calculus.md; runtime is a few seconds.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick have identical scope. Twelve map residues, counterexamples
to unqualified left extension, the exact shortcut state criterion on small
positive and negative examples, and the retained long failure are recomputed.
No bounded search is interpreted as an unbounded exclusion.
"""

from __future__ import annotations

from collections.abc import Iterable
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
Word = tuple[int, ...]
Affine = tuple[F, F]
State = tuple[int, F]
BLOCKS = {'O': (1,), 'P': (1, 2), 'Q': (1, 2, 2)}
H = F(9, 8), F(-11, 8)
LONG = (
    'PPQQQPQPPQQPQPQPQQQQPPPQQQQPQQPQQQPQQQQQQPPQQQPPPQPPPPQQQQ'
    'PQQPPQPQQPQQQQQPQPQQPQQPPQQQPPQPQQQPQQQQQQQQQQQQPPQQQPQ'
)


def require(condition: object, label: str) -> None:
    """Keep finite obligations active under optimized Python."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def word(names: Iterable[str]) -> Word:
    """Expand a complete sequence of named blocks."""
    return tuple(a for name in names for a in BLOCKS[name])


def data(w: Word) -> tuple[int, int, int, int]:
    """Compute exact affine word data."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def transformed(w: Word, sigma: Affine = H) -> tuple[int, int, F]:
    """Return the prescribed conjugated numerator and its totals."""
    k, a, n, delta = data(w)
    return k, a, sigma[0] * n + sigma[1] * delta


def decode_trace(n: F | int, k: int, a: int) -> tuple[Word | None, str, F | int, int]:
    """Recognize a positive word and distinguish its failure modes."""
    if n.denominator != 1:
        return None, 'fractional', n, a
    n = int(n)
    out = []
    for remaining in range(k, 1, -1):
        diff = n - 3 ** (remaining - 1)
        if diff <= 0:
            return None, 'nonpositive', n, a
        e = (diff & -diff).bit_length() - 1
        if e < 1:
            return None, 'zero exponent', n, a
        out.append(e)
        n = diff >> e
        a -= e
    if n != 1:
        return None, 'terminal numerator', n, a
    if a < 1:
        return None, 'terminal sum', n, a
    return (*out, a), 'closed', n, a


def closes(w: Word, sigma: Affine = H) -> bool:
    """Test the entire source word under its chosen map."""
    k, a, n = transformed(w, sigma)
    return decode_trace(n, k, a)[0] is not None


def bits(w: Word) -> Word:
    """Convert accelerated exponents to shortcut parity bits."""
    return tuple(b for a in w for b in (1,) + (0,) * (a - 1))


def shortcut_numerator(v: Word) -> int:
    """Compose shortcut branch constants directly."""
    n = 0
    for i, e in enumerate(v):
        n = 3**e * n + e * 2**i
    return n


GOALS = {
    (sum(v) - 2, F(-11 - shortcut_numerator(v), 9)) for v in product((0, 1), repeat=3)
}


def state_step(state: State, e: int) -> State:
    """Advance both shortcut clocks and check the affine identity."""
    d, c = state
    f = (e + c.numerator) % 2
    new_d = d + e - f
    new_c = (3**e * c + F(3) ** new_d * f - e) / 2
    require(new_c.denominator % 2 == 1, 'odd state denominator')
    require(
        (new_c / F(3) ** min(new_d, 0)).denominator == 1,
        'integral normalized affine coefficients',
    )
    # Both coefficients of the symbolic shortcut identity, independently.
    left = (F(3) ** f / (2 * F(3) ** d), (F(3) ** f * c / F(3) ** d + f) / 2)
    right = (F(3) ** e / (2 * F(3) ** new_d), (F(e, 2) + new_c) / F(3) ** new_d)
    require(left == right, 'shortcut intertwining identity')
    return new_d, new_c


def state_word(state: State, w: Word) -> State:
    """Read all source bits without restricting the state range."""
    for e in bits(w):
        state = state_step(state, e)
    return state


def state_closes(w: Word) -> bool:
    """Recognize the eight possible final shortcut states."""
    require(w[:2] == (1, 2), 'specified initial P prefix')
    return state_word((0, F(-2)), w[2:]) in GOALS


def fixed_point(w: Word) -> F:
    """Return the exact rational fixed point of a word map."""
    _, _, n, delta = data(w)
    return F(n, delta)


def main() -> int:
    """Replay qualification checks and every retained counterexample."""
    evidence_parser(__doc__).parse_args()
    maps = []
    for p in ((1, 2), (2, 1)):
        for q in ((1, 1, 3), (1, 3, 1), (3, 1, 1), (1, 2, 2), (2, 1, 2), (2, 2, 1)):
            alpha = (fixed_point(q) - fixed_point(p)) / (F(23, 5) + 5)
            sigma = alpha, fixed_point(p) + 5 * alpha
            maps.append(sigma)
            for left in 'PQ':
                for size in range(5):
                    for y in product('PQ', repeat=size):
                        s = word(left + 'O' + ''.join(y))
                        _, _, c = transformed(s, sigma)
                        require(
                            c.denominator % 2 and c.numerator % 2,
                            'odd LOY numerator in the odd-denominator ring',
                        )
                        for x in ('P', 'Q', 'PP', 'PQ', 'QP', 'QQ'):
                            require(
                                closes(word(x) + s, sigma) == closes(s, sigma),
                                'qualified left extension',
                            )
    require(len(set(maps)) == 12, 'complete distinct simultaneous map list')
    sigma = F(7, 6), F(5, 6)
    require(
        transformed((2,), sigma)[2] == 2
        and not closes((2,), sigma)
        and closes(word('Q'), sigma),
        'even integral counterexample',
    )
    require(
        transformed((2,))[2] == F(-1, 4) and not closes((2,)) and closes(word('Q')),
        'fractional counterexample',
    )
    source = word('QOPQQQ')
    sigma = F(535776), F(-12136865)
    k, a, n = transformed(source, sigma)
    require(
        decode_trace(n, k, a)[0] == (1,) * 14 + (10,),
        'exit-saving whole-source map outside the twelve-map pool',
    )
    require(
        state_word((0, F(-2)), (2, 1, 1, 2, 1, 2, 2)) == (2, F(-1)),
        'QOPQ initial state',
    )
    admitted = {z for z in GOALS if (z[1] / F(3) ** min(z[0], 0)).denominator == 1}
    require(
        admitted == {(-2, F(-11, 9)), (-1, F(-4, 3)), (-1, F(-5, 3)), (0, F(-2))},
        'four admissible end states',
    )
    for base in ('QOQ', 'QOPQ'):
        for size in range(8):
            for y in product('PQ', repeat=size):
                w = word(base + ''.join(y))
                require(
                    state_closes(w) == closes(w),
                    'state criterion versus direct numeral decoder',
                )
    require(
        closes(word('QOQ')) and not closes(word('QOPQ')),
        'positive and negative criterion controls',
    )
    require(
        state_word((2, F(-1)), word('PPQQQPQPPQQPQPQPQQ')) == (1, F(7898)),
        'deficit lower bound is false',
    )
    require(len(LONG) == 113, 'complete long witness length')
    require(
        state_word((2, F(-1)), word(LONG))
        == (-55, F(-18025652720676239551829300, 174449211009120179071170507)),
        'positive carry invariant is false',
    )
    w = word('QOPQ' + LONG + 'Q' * 10)
    k, a, n = transformed(w)
    target, failure, residual, unused = decode_trace(n, k, a)
    require((k, a) == (338, 549) and data(w)[3] > 0, 'positive-conductor long word')
    require(
        target is None
        and failure == 'terminal numerator'
        and residual == 1779486377695276933425096979
        and unused == 89,
        'positive terminal residual failure witness',
    )
    w = word('QOPQ' + 'P' * 7 + 'Q' * 6)
    k, a, n, delta = data(w)
    x = F(n, delta)
    values = []
    for e in w:
        values.append(x)
        x = (3 * x + 1) / 2**e
    require(
        (k, a) == (41, 65) and delta > 0 and n % delta != 0,
        'rational spread control domain',
    )
    require(
        F(n, delta) == x
        and 556 < min(values) < 557
        and 4 * min(values) < max(values) < 5 * min(values),
        'rational minimum and spread',
    )
    require(not closes(w), 'formal failure does not force small spread')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
