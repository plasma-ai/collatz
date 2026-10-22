"""Check finite guarded ancestor masses and exact inverse stopping laws.

Run from the repository root with uv run --no-sync python and this path.
Reads assets/controls.json; standard library and tools only; writes nothing.
Default and --quick cover the same 64 seeds, each to its first repeat with
an explicit step ceiling. Geometric sums handle the cycle exactly. No H1
test or infinite exclusion is performed. Expected time a few seconds,
memory below 1 GiB. Explicit failures remain active under python -O.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def require(condition: bool, label: str) -> None:
    """Fail a mathematical or input obligation without a bare assertion."""
    if not condition:
        raise ValueError(label)


def step(x: int) -> int:
    """Literal positive shortcut map."""
    require(x > 0, 'positive state')
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parents(z: int) -> list[int]:
    """All positive parents, including the exact odd inverse guard."""
    result = [2 * z]
    if z % 3 == 2:
        result.append((2 * z - 1) // 3)
    return result


def trace(
    m: int, maximum_steps: int
) -> tuple[list[int], list[Fraction], int, Fraction]:
    """Return distinct states, their slopes, cycle start and cycle slope."""
    states: list[int] = []
    slopes: list[Fraction] = []
    seen: dict[int, int] = {}
    x, slope = m, Fraction(1)
    while x not in seen:
        require(len(states) < maximum_steps, 'finite orbit ceiling exhausted')
        seen[x] = len(states)
        states.append(x)
        slopes.append(slope)
        slope *= Fraction(3, 2) if x % 2 else Fraction(1, 2)
        x = step(x)
    start = seen[x]
    cycle_slope = slope / slopes[start]
    require(0 < cycle_slope < 1, 'positive cycle has contracting affine slope')
    return states, slopes, start, cycle_slope


def main() -> int:
    """Reconstruct the finite inputs and check each stated interface."""
    parser = evidence_parser(__doc__ or '')
    parser.add_argument(
        '--controls', type=Path, default=Path(__file__).parent / 'assets/controls.json'
    )
    args = parser.parse_args()
    data = json.loads(args.controls.read_text())
    limit = data['source_limit']
    maximum_steps = data['maximum_steps']
    forcing = data['green_forcing']
    require(
        isinstance(limit, int) and 1 <= limit <= 1024, 'bounded positive seed range'
    )
    require(
        isinstance(maximum_steps, int) and maximum_steps > 0, 'positive step ceiling'
    )
    require(forcing > 0, 'positive Green forcing')

    green: dict[int, Fraction] = {}
    mass: dict[int, Fraction] = {}
    hits: dict[int, dict[int, int]] = {}
    paths: dict[int, list[int]] = {}
    periodic: set[int] = set()
    for m in range(1, limit + 1):
        states, slopes, start, cycle_slope = trace(m, maximum_steps)
        paths[m] = states
        periodic.update(states[start:])
        for t, z in enumerate(states):
            term = forcing * slopes[t] ** 2
            if t >= start:
                term /= 1 - cycle_slope**2
            green[z] = green.get(z, Fraction(0)) + term
            mass[z] = mass.get(z, Fraction(0)) + Fraction(1, m * m)
            hits.setdefault(z, {})[m] = t

    checker = Checker()
    checker.check(
        'observed periodic labels', sorted(periodic) == data['periodic_labels']
    )
    transient = set(green) - periodic
    checker.check(
        'finite state coverage',
        len(green) == data['green_state_count']
        and len(transient) == data['transient_state_count'],
    )
    upper_coefficient = forcing * sum(
        (Fraction(1, m * m) for m in range(1, limit + 1)), Fraction(0)
    )
    green_ok, recurrence_ok, upper_ok, stopping_ok = True, True, True, True
    for z, value in green.items():
        transferred = Fraction(1, 4) * green.get(2 * z, Fraction(0))
        if z % 3 == 2:
            transferred += Fraction(9, 4) * green.get((2 * z - 1) // 3, Fraction(0))
        green_ok &= value - transferred == (forcing if z <= limit else 0)
        if z not in transient:
            continue
        upper_ok &= value <= upper_coefficient * z * z
        source_mass = Fraction(1, z * z) if z <= limit else Fraction(0)
        parent_mass = sum((mass.get(u, Fraction(0)) for u in parents(z)), Fraction(0))
        recurrence_ok &= mass[z] == source_mass + parent_mass
        stopping_ok &= source_mass / mass[z] + parent_mass / mass[z] == 1
    checker.check('exact Green recurrences with finite forcing', green_ok)
    checker.check('exact nonperiodic ancestor recurrences', recurrence_ok)
    checker.check('nonperiodic affine-slope upper bounds', upper_ok)
    checker.check('normalized stopped inverse laws', stopping_ok)

    telescopes_ok = True
    path_count = 0
    for z in sorted(transient):
        for m, t in hits[z].items():
            probability = Fraction(1, m * m) / mass[m]
            for j in range(t):
                left, right = paths[m][j : j + 2]
                telescopes_ok &= left in parents(right)
                probability *= mass[left] / mass[right]
            telescopes_ok &= probability == Fraction(1, m * m) / mass[z]
            path_count += 1
    checker.check(
        'all retained inverse paths telescope to their seed atoms', telescopes_ok
    )

    certificate = data['certificate']
    n, t, z = (certificate[key] for key in ('source', 'time', 'target'))
    require(n in paths and 0 <= t < len(paths[n]), 'certificate source and time')
    certificate_ok = paths[n][t] == z and z in transient
    checker.check('named target is the actual nonperiodic source state', certificate_ok)
    if not certificate_ok:
        return checker.finish()
    threshold = Fraction(1, n * n) + Fraction(1, n)
    smaller = sorted(m for m in hits[z] if m < n)
    checker.check(
        'finite mass crosses the original-height threshold with named ancestors',
        mass[z] > threshold
        and smaller == certificate['smaller_ancestors']
        and bool(smaller),
    )
    tails_ok = True
    for cutoff in certificate['inverse_cutoffs']:
        require(
            isinstance(cutoff, int) and 0 <= cutoff < t, 'inverse cutoff before source'
        )
        truncated = sum(
            (Fraction(1, m * m) for m, time in hits[z].items() if time <= cutoff),
            Fraction(0),
        )
        tails_ok &= mass[z] - truncated >= Fraction(1, n * n)
    checker.check('omitted original seed atom at every named inverse cutoff', tails_ok)

    no_smaller = data['no_smaller_source']
    stem = data['no_smaller_stem']
    checker.check(
        'literal transient stem has no smaller source',
        paths[no_smaller][: len(stem)] == stem
        and not (set(stem) & periodic)
        and all(not (set(paths[m]) & set(stem)) for m in range(1, no_smaller)),
    )

    def harmonic(z: int) -> int:
        return int(z >= 4 and z & (z - 1) == 0)

    checker.check(
        'bounded homogeneous powers-of-two control',
        all(
            harmonic(z) == sum(harmonic(u) for u in parents(z))
            for z in range(3, data['harmonic_maximum'] + 1)
        ),
    )
    print(
        f'Finite scope: {limit} seeds, {len(green)} Green states, '
        f'{len(transient)} nonperiodic states, {path_count} ancestral paths.'
    )
    print(f'Certificate: n={n}, t={t}, z={z}, mass={mass[z]}, threshold={threshold}.')
    print('No infinite H1 hypothesis or universal mass lower bound is tested.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
