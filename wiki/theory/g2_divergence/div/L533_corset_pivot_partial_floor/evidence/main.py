#!/usr/bin/env python3
"""Fresh finite checks for the L533 corset-pivot partial-floor claim.

This program uses the shared ``tools`` evidence harness/map primitive and
Python exact ``Fraction`` arithmetic.  It checks:

* the closed forms for ``tail`` and the corrected 5/12 and 3/10 tail ratios;
* the 3/4 contraction of ``delta'`` and its first-part factor;
* the multiplicity bound for ``L_0(j) = max(2, ceil(a*j))``;
* exact partial sums through j=300 and rigorous geometric tails for the three
  displayed C(a) caps;
* the complete 51/100 polynomial ratio certificate for the Q-tail;
* the exact L*(j) formula and the inequalities used by the floor;
* an exhaustive all-odd-entry dwell census in every B_j through j=16
  (default full run: through j=20), including the per-block Abel bound.
* the complete corset-pivot inequality on four convergent reference orbits.

Expected runtime: a few seconds in quick mode and under a minute in full mode
on a laptop.  Exit 0 means every stated finite check passed; it is not an
independent verification of the analytic claim.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step


class CheckFailure(RuntimeError):
    """Raised when an exact obligation fails (enforced under python -O)."""


def require(condition: bool, detail: object = '') -> None:
    """Enforce a check obligation unconditionally, even under python -O."""
    if not condition:
        raise CheckFailure(str(detail) if detail != '' else 'obligation failed')


def ceil_fraction(x: Fraction) -> int:
    """Return ceil(x) exactly for a Fraction."""
    return -(-x.numerator // x.denominator)


def pow2_minus(n: int) -> Fraction:
    """Return 2^(-n) as an exact Fraction."""
    require(n >= 0, ('n < 0', n))
    return Fraction(1, 1 << n)


def e_min(L: int) -> int:
    """Return E_min(L) = (L - 1) + floor((L - 1) / 2)."""
    require(L >= 1, ('L < 1', L))
    m = L - 1
    return m + m // 2


def l_star(j: int) -> int:
    """Return the least L with E_min(L) >= j + 1."""
    require(j >= 2, ('j < 2', j))
    return ceil_fraction(Fraction(2 * (j + 1), 3)) + 1


def tail_closed(L: int) -> Fraction:
    """Return the exact closed-form geometric tail starting at L."""
    require(L >= 2, ('L < 2', L))
    if L % 2 == 0:
        return Fraction(12, 7) * Fraction(1, 8 ** (L // 2))
    return Fraction(5, 7) * Fraction(1, 8 ** ((L - 1) // 2))


def delta(L: int) -> Fraction:
    """Return delta(L) = L * 2^(-E_min(L)) + tail_closed(L)."""
    return L * pow2_minus(e_min(L)) + tail_closed(L)


def L0(j: int, a: Fraction) -> int:
    """Return the moving cutoff L_0(j) = max(2, ceil(a * j))."""
    return max(2, ceil_fraction(a * j))


def Q(j: int, lower: int) -> int:
    """Return the exact quadratic Q-sum for block j from lower to l_star(j)."""
    upper = l_star(j)
    require(2 <= lower < upper, (j, lower, upper))
    # lower^2 + sum_{L=lower+1}^{upper-1} L
    return lower * lower + ((lower + 1 + upper - 1) * (upper - lower - 1) // 2)


def syracuse_step(x: int) -> int:
    """Return the next odd integer under the Syracuse map."""
    return syr_step(x)[0]


def all_block_dwells(j: int) -> dict[int, int | None]:
    """Return dwell_j(x) for every odd x in B_j; None means never exits."""
    lo, hi = 1 << j, 1 << (j + 1)
    memo: dict[int, int | None] = {}
    for start in range(lo | 1, hi, 2):
        if start in memo:
            continue
        path: list[int] = []
        position: dict[int, int] = {}
        x = start
        while lo <= x < hi and x not in memo and x not in position:
            position[x] = len(path)
            path.append(x)
            x = syracuse_step(x)

        if not (lo <= x < hi):
            for exit_steps, y in enumerate(reversed(path), start=1):
                memo[y] = exit_steps
        elif x in memo:
            value = memo[x]
            for y in reversed(path):
                if value is None:
                    memo[y] = None
                else:
                    value += 1
                    memo[y] = value
        else:
            # Every point leading into an in-block cycle has infinite dwell.
            cycle_start = position[x]
            for y in path[cycle_start:]:
                memo[y] = None
            for y in reversed(path[:cycle_start]):
                memo[y] = None

    expected = 1 << (j - 1)
    require(len(memo) == expected, (j, len(memo), expected))
    return memo


def check_tail_and_contraction() -> None:
    """Verify closed-form tails, corrected ratios, and 3/4 contraction."""
    # The recurrence plus decay to zero is the exact geometric-tail identity.
    for L in range(2, 401):
        require(tail_closed(L) == pow2_minus(e_min(L + 1)) + tail_closed(L + 1), L)

        expected_tail_ratio = Fraction(5, 12) if L % 2 == 0 else Fraction(3, 10)
        require(tail_closed(L + 1) / tail_closed(L) == expected_tail_ratio, L)

        first = L * pow2_minus(e_min(L))
        first_next = (L + 1) * pow2_minus(e_min(L + 1))
        require(first_next / first <= Fraction(3, 4), L)
        require(delta(L + 1) <= Fraction(3, 4) * delta(L), L)

    require(delta(2) == Fraction(17, 14), 'delta(2)')
    require(delta(5) == Fraction(5, 56), 'delta(5)')
    require(delta(10) == Fraction(73, 57344), 'delta(10)')
    require(delta(15) == Fraction(55, 7340032), 'delta(15)')
    require(delta(20) == Fraction(143, 1879048192), 'delta(20)')


def check_lstar() -> None:
    """Verify the exact L*(j) formula and floor inequalities."""
    for j in range(2, 10001):
        L = l_star(j)
        require(e_min(L) >= j + 1, (j, L))
        require(e_min(L - 1) < j + 1, (j, L))
        require(Fraction(L) <= Fraction(2 * (j + 1), 3) + 2, (j, L))
        require(j + 3 >= L, (j, L))


def check_multiplicity() -> None:
    """Verify the moving-cutoff integer multiplicity caps."""
    samples = (
        Fraction(1, 6),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 7),
        Fraction(3, 5),
    )
    for a in samples:
        counts: dict[int, int] = {}
        for j in range(2, 5001):
            m = L0(j, a)
            counts[m] = counts.get(m, 0) + 1
        ordinary_cap = Fraction(1, 1) / a + 1
        plateau_cap = Fraction(2, 1) / a + 1
        for m, count in counts.items():
            require(
                Fraction(count) <= (plateau_cap if m == 2 else ordinary_cap),
                (a, m, count),
            )


def c_partial(a: Fraction, J: int) -> Fraction:
    """Return the exact partial sum for C(a) through block J."""
    total = Fraction(0)
    for j in range(2, J + 1):
        lower = L0(j, a)
        if lower < l_star(j):
            total += delta(lower) + Fraction(Q(j, lower), 1 << j)
    return total


def c_tail_bound(a: Fraction, J: int) -> tuple[Fraction, Fraction]:
    """Return rigorous separate delta and Q bounds for the sum over j > J."""
    first_lower = L0(J + 1, a)
    multiplicity_cap = ceil_fraction(Fraction(1, 1) / a) + 1
    # delta(m+r) <= (3/4)^r delta(m), hence sum <= 4 delta(m).
    delta_tail = multiplicity_cap * 4 * delta(first_lower)

    first_j = J + 1
    first_q_majorant = Fraction(3, 2) * (first_j + 3) ** 2 * pow2_minus(first_j)
    # A_{j+1}/A_j <= 51/100 for j>=300.
    q_tail = first_q_majorant / (1 - Fraction(51, 100))
    return delta_tail, q_tail


def check_q_ratio_certificate() -> None:
    """Verify the 51/100 polynomial ratio certificate for the Q-tail."""
    # 100(j+4)^2 <= 102(j+3)^2 iff j^2 - 94j - 341 >= 0.
    for j in (300, 301, 400, 1000, 10000):
        require(100 * (j + 4) ** 2 <= 102 * (j + 3) ** 2, j)
        t = j - 300
        require(j * j - 94 * j - 341 == t * t + 506 * t + 61459, j)
        require(t * t + 506 * t + 61459 > 0, j)


def check_c_caps() -> None:
    """Verify exact C(a) partial sums plus rigorous tails against displayed caps."""
    caps = {
        Fraction(1, 6): Fraction(224, 10),
        Fraction(1, 3): Fraction(124, 10),
        Fraction(1, 2): Fraction(93, 10),
    }
    J = 300
    for a, cap in caps.items():
        partial = c_partial(a, J)
        delta_tail, q_tail = c_tail_bound(a, J)
        upper = partial + delta_tail + q_tail
        require(upper < cap, (a, float(partial), float(upper), float(cap)))
        print(
            f'C({a}) partial[J={J}]={float(partial):.12f}; '
            f'certified upper={float(upper):.12f} < {float(cap):.1f}'
        )


def check_exhaustive_census(max_j: int) -> None:
    """Run exhaustive all-odd-entry dwell census and Abel bounds through max_j."""
    for j in range(2, max_j + 1):
        dwells = all_block_dwells(j)
        finite_dwells = [d for d in dwells.values() if d is not None]
        infinite_count = len(dwells) - len(finite_dwells)
        max_finite = max(finite_dwells)

        # Check the imported universal law on every nontrivial census threshold
        # reached here, counting an infinite dwell at every threshold.
        for L in range(2, max(max_finite, l_star(j)) + 2):
            count = sum(d is None or d >= L for d in dwells.values())
            bound = Fraction(1 << j, 1 << e_min(L)) + L
            require(count <= bound, (j, L, count, bound))

        # The per-block Abel bound used by L533, for every possible mid-band
        # lower endpoint rather than just the three displayed slopes.
        for lower in range(2, l_star(j)):
            mass = sum(d for d in finite_dwells if lower <= d < l_star(j))
            bound = (1 << j) * delta(lower) + Q(j, lower)
            require(mass <= bound, (j, lower, mass, bound))

        print(
            f'block j={j:2d}: {len(dwells):7d} odd entries, '
            f'max finite dwell={max_finite:2d}, infinite={infinite_count}'
        )


def odd_orbit(seed: int) -> list[int]:
    """Return the Syracuse odd points through the first 1, with repeat guard."""
    require(seed > 0 and seed % 2 == 1, seed)
    points: list[int] = []
    seen: set[int] = set()
    x = seed
    for _ in range(1_000_000):
        require(x not in seen or x == 1, (seed, x))
        points.append(x)
        if x == 1:
            return points
        seen.add(x)
        x = syracuse_step(x)
    raise CheckFailure(f'orbit step limit exceeded for seed={seed}')


def orbit_runs(points: list[int]) -> dict[int, list[int]]:
    """Group a complete finite odd orbit into maximal same-block run dwells."""
    runs: dict[int, list[int]] = {}
    current_j: int | None = None
    current_dwell = 0
    for x in points:
        j = x.bit_length() - 1
        if j == current_j:
            current_dwell += 1
            continue
        if current_j is not None and current_j >= 2:
            runs.setdefault(current_j, []).append(current_dwell)
        current_j = j
        current_dwell = 1
    if current_j is not None and current_j >= 2:
        runs.setdefault(current_j, []).append(current_dwell)
    return runs


def check_reference_pivots() -> None:
    """Verify the corset-pivot inequality on four complete reference orbits."""
    for seed in (27, 26623, 82411, 2**20 - 1):
        points = odd_orbit(seed)
        runs = orbit_runs(points)
        total_mass = sum(
            (Fraction(dwell, 1 << j) for j, ds in runs.items() for dwell in ds),
            Fraction(),
        )
        for a in (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)):
            short_mass = sum(
                (
                    Fraction(dwell, 1 << j)
                    for j, ds in runs.items()
                    for dwell in ds
                    if dwell < L0(j, a)
                ),
                Fraction(),
            )
            short_envelope = sum(
                (Fraction((a * j + 2) * len(ds), 1 << j) for j, ds in runs.items()),
                Fraction(),
            )
            mid_mass = sum(
                (
                    Fraction(dwell, 1 << j)
                    for j, ds in runs.items()
                    for dwell in ds
                    if L0(j, a) <= dwell < l_star(j)
                ),
                Fraction(),
            )
            hover_mass = Fraction()
            hover_envelope = Fraction()
            for j, ds in runs.items():
                hover_dwells = [dwell for dwell in ds if dwell >= l_star(j)]
                if hover_dwells:
                    require(len(hover_dwells) <= l_star(j), (seed, a, j))
                    hover_mass += sum(
                        (Fraction(dwell, 1 << j) for dwell in hover_dwells),
                        Fraction(),
                    )
                    hover_envelope += Fraction(l_star(j) * max(hover_dwells), 1 << j)

            c_upper = c_partial(a, 300) + sum(c_tail_bound(a, 300), Fraction())
            require(total_mass == short_mass + mid_mass + hover_mass, (seed, a))
            require(short_mass <= short_envelope, (seed, a))
            require(mid_mass <= c_upper, (seed, a))
            require(hover_mass <= hover_envelope, (seed, a))
            require(total_mass <= short_envelope + c_upper + hover_envelope, (seed, a))


def record(checker: Checker, name: str, fn: Callable[[], None]) -> None:
    """Run one obligation check and report it through the corpus harness."""
    try:
        fn()
    except CheckFailure as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def main() -> None:
    """Run all L533 verification checks."""
    arguments = evidence_parser(
        'Verify L533: corrected tail ratios, moving-cutoff summability, '
        'the three exact C(a) caps, threshold arithmetic, and exhaustive '
        'all-odd-entry block-dwell censuses.'
    ).parse_args()
    checker = Checker()
    max_j = 16 if arguments.quick else 20

    started = time.monotonic()
    record(
        checker,
        'tail closed forms, corrected ratios, and 3/4 contraction',
        check_tail_and_contraction,
    )
    record(checker, 'L* exact formula and floor bounds', check_lstar)
    record(checker, 'moving-cutoff integer multiplicities', check_multiplicity)
    record(checker, 'Q-tail 51/100 polynomial certificate', check_q_ratio_certificate)
    record(checker, 'C(1/6), C(1/3), C(1/2) certified caps', check_c_caps)
    record(
        checker,
        f'all-entry dwell census and Abel bounds, j=2..{max_j}',
        lambda: check_exhaustive_census(max_j),
    )
    record(
        checker,
        'corset-pivot inequality on four complete reference orbits',
        check_reference_pivots,
    )
    elapsed = time.monotonic() - started
    print(f'L533 finite checks completed in {elapsed:.3f}s')
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
