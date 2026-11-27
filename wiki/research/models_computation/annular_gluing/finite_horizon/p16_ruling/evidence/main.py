"""Exact finite controls for the P16 implication ruling.

From the repository root:
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/p16_ruling/evidence/main.py

Recomputes four complete integer control cycles with coefficient 16 and slope
19/10, the convergent c=1 failure at 9, and nine named ordinary integer starts.
Every compared rank is computed from its own full horizon using integers only.
Also checks the stated drift constants and the sufficient, start-dependent
horizon on those nine convergent examples. No source implementation is imported.
The run takes a few seconds, uses much less than 2 GiB, and proves no universal
P16 statement or converse. --quick performs the same finite checks.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not condition:
        raise RuntimeError(message)


def step(n: int, multiplier: int = 3, additive: int = 1) -> tuple[int, int]:
    """Return the actual odd successor and exact valuation."""
    require(n > 0 and n % 2 == 1, 'positive odd integer source')
    z = multiplier * n + additive
    require(z > 0 and z % 2 == 0, 'positive even affine numerator')
    valuation = (z & -z).bit_length() - 1
    return z >> valuation, valuation


@cache
def local_rank(
    n: int,
    c: int = 16,
    multiplier: int = 3,
    additive: int = 1,
) -> tuple[int, int, int, int]:
    """Compute rank, horizon, length and maximum from this source alone."""
    horizon = (n**c).bit_length() - 1
    x, total, length, maximum = n, 0, 0, 0
    while True:
        following, valuation = step(x, multiplier, additive)
        if total + valuation > horizon:
            break
        x = following
        total += valuation
        length += 1
        maximum = max(maximum, 19 * length - 10 * total)
    return n**10 << maximum, horizon, length, maximum


def window(
    m: int,
    c: int = 16,
    multiplier: int = 3,
    additive: int = 1,
) -> tuple[tuple[int, int, int, int], int, int | None, int | None]:
    """Evaluate every complete local rank in the prescribed shifted window."""
    initial = local_rank(m, c, multiplier, additive)
    successor, _ = step(m, multiplier, additive)
    bound = 1 + local_rank(successor, c, multiplier, additive)[2]
    x, first, least = m, None, None
    for t in range(1, bound + 1):
        x, _ = step(x, multiplier, additive)
        current = local_rank(x, c, multiplier, additive)[0]
        least = current if least is None else min(least, current)
        if current < initial[0] and first is None:
            first = t
    return initial, bound, first, least


def cycle_control(
    multiplier: int,
    additive: int,
    states: list[int],
    valuations: list[int],
    minimum: int,
    expected: tuple[int, int, int],
) -> None:
    """Check the entire cycle and its minimum-rank failing window."""
    require(1 not in states, 'control cycle avoids 1')
    actual = [step(n, multiplier, additive) for n in states]
    required = list(zip(states[1:] + states[:1], valuations))
    require(actual == required, 'every control cycle edge and valuation')
    ranks = [local_rank(n, 16, multiplier, additive)[0] for n in states]
    minimizers = [n for n, r in zip(states, ranks) if r == min(ranks)]
    require(minimizers == [minimum], 'exact minimum-rank source')
    initial, bound, first, least = window(minimum, 16, multiplier, additive)
    require((initial[1], initial[3], bound) == expected, 'H, lambda, T certificate')
    require(first is None and least == initial[0], 'complete shifted window fails P16')


def convergent_path(m: int) -> tuple[int, int]:
    """Return the first hitting time and its cumulative valuation."""
    n, total = m, 0
    for t in range(10000):
        if n == 1:
            return t, total
        n, a = step(n)
        total += a
    raise RuntimeError('named convergence check exceeded 10000 odd steps')


def short_horizon() -> None:
    """Recompute the convergent counterexample to the coefficient-one property."""
    initial, bound, first, _ = window(9, 1)
    require((bound, first) == (3, None), 'c=1 failure at convergent 9')
    require(convergent_path(9)[0] == 6, '9 reaches 1 in six odd steps')
    ranks = [local_rank(n, 1)[0] for n in [9, 7, 11, 17]]
    require(
        ranks == [892616806656, 74049191673856, 13279961395712, 2015993900449],
        'exact short-horizon ranks',
    )
    require(
        ranks[0] == initial[0] and all(r > ranks[0] for r in ranks[1:]),
        'all three future ranks are strictly larger',
    )


def named_integers() -> None:
    """Replay all named windows and their sufficient saturation horizons."""
    # source, H16, lambda16, T16, first rank drop, first hit of 1 in odd steps
    cases = [
        (9, 50, 17, 22, 1, 6),
        (27, 76, 168, 49, 1, 41),
        (16408062403, 542, 984, 341, 1, 376),
        (10383226991, 532, 975, 335, 1, 372),
        (36211143151, 561, 1167, 358, 1, 456),
        (29298405119, 556, 665, 326, 1, 294),
        (1136939359903, 640, 880, 384, 1, 379),
        (35140604398799008052524135, 1357, 1953, 822, 7, 899),
        (52832768957887423, 888, 1166, 526, 1, 503),
    ]
    for m, horizon, lam, bound, first, tau in cases:
        initial, observed_bound, observed_first, _ = window(m)
        observed_tau, stopping_valuation = convergent_path(m)
        require(
            (initial[1], initial[3], observed_bound, observed_first, observed_tau)
            == (horizon, lam, bound, first, tau),
            'named full-window certificate',
        )
        c0 = 1
        while (m**c0).bit_length() - 1 < stopping_valuation:
            c0 += 1
        successor, _ = step(m)
        for coefficient in (c0, c0 + 1):
            require(
                local_rank(successor, coefficient)[0] < local_rank(m, coefficient)[0],
                'a horizon containing the stopping valuation gives immediate descent',
            )


def main() -> int:
    """Run the complete finite scope and return its failure-sensitive status."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('unit drift constant', 10**70 < 3**70 * 2**123)
    checker.check('contracting horizon constant', 10**8 < 3**8 * 2**14)
    controls = [
        (3, -1, [5, 7], [1, 2], 5, (37, 105, 30)),
        (3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4], 17, (65, 159, 48)),
        (5, 1, [13, 33, 83], [1, 1, 5], 13, (59, 18, 35)),
        (5, 1, [17, 43, 27], [1, 3, 3], 27, (76, 0, 29)),
    ]
    tasks = [
        (f'control cycle {i + 1}', lambda row=row: cycle_control(*row))
        for i, row in enumerate(controls)
    ]
    tasks.extend(
        [
            ('short horizon and convergence', short_horizon),
            ('nine integer windows and horizon saturation', named_integers),
        ]
    )
    for name, task in tasks:
        try:
            task()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
