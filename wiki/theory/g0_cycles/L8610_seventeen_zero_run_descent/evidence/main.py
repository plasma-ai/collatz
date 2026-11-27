"""Check seven exact identities, generator paths and the V7 rational target.

Exact Fraction arithmetic; no external inputs. Run from the repository root:
uv run --no-sync python -O <this path>. Runtime: a few seconds or less.
The proof composes the checked loops for arbitrary zero-run lengths; the finite
generator sample is not an assertion of arbitrary paired-source coverage.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser

U = (1, 0, 3)
J = (4, -1, 5)
H = (2, -1, 1)
EDGES = (
    (U, 1, (3, 1, 1), U),
    (U, 2, (2, 1, 2, 1), U),
    (U, 0, (1,), J),
    (J, 1, (5, 1, 1, 1), U),
    (J, 0, (4, 2), H),
    (H, 0, (2, 2), H),
    (H, 1, (3, 1, 1, 1), U),
)
V7 = (1, 1, 1, 2, 2, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2)


def rho(word: tuple[int, ...]) -> int:
    """Compose the complete positive unit-forcing numerator."""
    total = divisions = 0
    for exponent in word:
        total = 3 * total + 2**divisions
        divisions += exponent
    return total


def branch(word: tuple[int, ...], value: F) -> F:
    """Apply prescribed divisions without assuming they are native."""
    for exponent in word:
        value = (3 * value + 1) / 2**exponent
    return value


def chart(state: tuple[int, int, int], value: F) -> F:
    """Evaluate one of the three affine states."""
    h, j, b = state
    return 17 * F(2) ** h * F(3) ** j * value + b


def path(labels: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, int, int]]:
    """Follow the seven declared edges; their labels are deterministic."""
    state = U
    output: list[int] = []
    for label in labels:
        choices = [edge for edge in EDGES if edge[:2] == (state, label)]
        if len(choices) != 1:
            raise ValueError('source outside the declared deterministic language')
        _, _, word, state = choices[0]
        output.extend(word)
    return tuple(output), state


def valuation(value: F) -> int:
    """Return the dyadic valuation of a nonzero exact rational."""
    if not value:
        raise ValueError('zero has no finite valuation')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def main() -> int:
    """Replay the finite identities and their mathematical controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    for initial, label, output, final in EDGES:
        h, j, b = initial
        hh, jj, bb = final
        k, a = len(output), sum(output)
        check.check(
            'both edge counts', k == label + 2 + jj - j and a == label + 4 + h - hh
        )
        check.check(
            'complete edge numerator',
            rho(output)
            == 2**a * bb - 3**k * b + 17 * F(2) ** h * F(3) ** jj * (0, 1, 5)[label],
        )
        for w in (F(0), F(1)):
            next_w = (3 ** (label + 2) * w + (0, 1, 5)[label]) / 2 ** (label + 4)
            check.check(
                'direct affine composition',
                branch(output, chart(initial, w)) == chart(final, next_w),
            )

    for count in range(1, 21):
        labels = (0,) * count + (1,)
        output, final = path(labels)
        check.check('zero-run closed state', final == U)
        check.check(
            'zero-run counts',
            (len(output), sum(output)) == (2 * count + 3, 4 * count + 5),
        )
        check.check(
            'zero-run block loss', 2 * len(labels) - sum(e > 1 for e in output) == 3
        )

    source = tuple(e for s in V7 for e in (1,) * s + (2, 2))
    target, final = path(V7)
    delta = 2 ** sum(source) - 3 ** len(source)
    source_x = F(rho(source), delta)
    w0 = (source_x - 1) / 18
    target_y = chart(U, w0)
    check.check(
        'V7 source counts and cancellation',
        (len(source), sum(source)) == (58, 92) and gcd(rho(source), delta) == 7,
    )
    check.check(
        'V7 full source coordinate',
        w0 == F(924922910245674870829369853, 34518779985039466382127601),
    )
    check.check(
        'V7 complete target return',
        final == U
        and branch(target, target_y) == target_y
        and target_y == F(rho(target), delta),
    )
    check.check(
        'V7 exact target',
        target_y == F(31550935288308064007344957805, 34518779985039466382127601),
    )
    check.check(
        'V7 target counts and blocks',
        (len(target), sum(target), sum(e > 1 for e in target)) == (58, 92, 24),
    )
    check.check(
        'V7 denominator containment',
        source_x.denominator % target_y.denominator == 0 and source_x.denominator > 1,
    )
    check.check('V7 target cancellation', gcd(rho(target), delta) == 7)
    check.check(
        'V7 primitive target',
        all(
            target != target[:d] * (len(target) // d)
            for d in range(1, len(target))
            if len(target) % d == 0
        ),
    )
    for word, initial in ((source, source_x), (target, target_y)):
        value = initial
        for exponent in word:
            check.check(
                'positive native rational row',
                value > 0 and valuation(3 * value + 1) == exponent,
            )
            value = (3 * value + 1) / 2**exponent
        check.check('native rational closure', value == initial)

    controls = (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    )
    for multiplier, forcing, initial in controls:
        value = F(initial)
        seen: set[F] = set()
        for _ in range(100):
            if value in seen:
                break
            seen.add(value)
            n = multiplier * value + forcing
            value = n / 2 ** valuation(n)
        check.check('native control closes', value == initial)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
