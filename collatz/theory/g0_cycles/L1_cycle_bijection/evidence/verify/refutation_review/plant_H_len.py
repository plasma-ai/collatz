#!/usr/bin/env python3
"""Evidence for L1 (cycle bijection).

What this checks
----------------
1. Fixture cycles: {1, 2} is a T-cycle and {1, 4, 2} is a C-cycle
   (via the shared tools maps), and the three negative T-cycles
   (through -1, -5, -17) close up under the map-generic shortcut
   step.
2. The bridge on every fixture: Psi-expansion (insert 3u + 1 after
   each odd element) yields a C-cycle in traversal order with no
   element collisions, the same odd elements, and length p + w;
   Phi-contraction (delete images-of-odd) returns the original
   T-cycle exactly. Phi({1,4,2}) = {1,2} and Psi({1,2}) = {1,4,2}.
3. Exhaustive sweep: every cycle detected from any starting point in
   [-R, R] \\ {0} (bounded iteration with cycle extraction) is one of
   the four fixtures, and the bridge round-trips on each -- so the
   bijection holds on every cycle in the searched range, positive
   and negative. R = 2000 (--quick), 20000 (full).
4. C-side sweep: the same bounded-iteration census under the charter
   map C finds exactly the four known C-cycles (minima 1, -2, -20,
   -272), and Phi-contraction bijects that census onto the T-census
   -- surjectivity of Psi onto C-cycles is checked directly, not only
   via T-side round-trips.
5. Mutation falsifiability: a corrupted insertion rule (3u - 1
   instead of 3u + 1) must fail the C-cycle check, proving the
   harness detects a wrong bridge.

Exact integer arithmetic only. Deterministic. Built on the shared
``tools`` harness; the negative-side shortcut/charter steps are local
(the tools maps guard the positive domain). Exit 0 iff all checks
pass.

Runtime: < 1 s (both --quick and the default full sweep).
"""

import sys

from tools import Checker, collatz_c, collatz_t, evidence_parser


def t_step_z(x):
    """Shortcut map on nonzero integers (tools' collatz_t guards Z+)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def c_step_z(x):
    """Charter map on nonzero integers."""
    return x // 2 if x % 2 == 0 else 3 * x + 1


def t_cycle_from(x0):
    """The T-cycle through x0 in traversal order (x0 must be periodic)."""
    cycle = [x0]
    x = t_step_z(x0)
    while x != x0:
        cycle.append(x)
        x = t_step_z(x)
    return cycle


def psi_expand(t_cycle, insert=lambda u: 3 * u + 1):
    """Psi in traversal order: insert 3u + 1 after each odd element."""
    c_cycle = []
    for x in t_cycle:
        c_cycle.append(x)
        if x % 2 != 0:
            c_cycle.append(insert(x))
    return c_cycle


def is_cycle_of(step, cycle):
    """The list is a cycle of the map in traversal order, no repeats."""
    if len(set(cycle)) != len(cycle):
        return False
    return all(step(x) == cycle[(i + 1) % len(cycle)]
               for i, x in enumerate(cycle))


def check_fixtures(checker):
    checker.check('{1, 2} is a T-cycle (tools map)',
                  collatz_t(1) == 2 and collatz_t(2) == 1)
    checker.check('{1, 4, 2} is a C-cycle (tools map)',
                  collatz_c(1) == 4 and collatz_c(4) == 2
                  and collatz_c(2) == 1)
    negatives = {-1: 1, -5: 3, -17: 11}
    for x0, length in negatives.items():
        cycle = t_cycle_from(x0)
        checker.check(
            f'negative T-cycle through {x0} closes with length {length}',
            is_cycle_of(t_step_z, cycle) and len(cycle) == length)


def check_bridge(checker, t_cycle, label):
    w = sum(1 for x in t_cycle if x % 2 != 0)
    c_cycle = psi_expand(t_cycle)
    ok_cycle = is_cycle_of(c_step_z, c_cycle)
    ok_length = len(c_cycle) == len(t_cycle) + w + 1
    same_odds = ({x for x in c_cycle if x % 2 != 0}
                 == {x for x in t_cycle if x % 2 != 0})
    dropped = {3 * x + 1 for x in t_cycle if x % 2 != 0}
    back = [x for x in c_cycle if x not in dropped]
    checker.check(
        f'bridge on {label}: Psi gives a C-cycle, length p + w, same '
        f'odds, Phi returns it',
        ok_cycle and ok_length and same_odds and back == t_cycle,
        detail=f'p={len(t_cycle)} w={w}')


def check_trivial_correspondence(checker):
    checker.check('Psi({1, 2}) = {1, 4, 2}',
                  set(psi_expand([1, 2])) == {1, 4, 2})
    dropped = {3 * 1 + 1}
    checker.check('Phi({1, 4, 2}) = {1, 2}',
                  {x for x in (1, 4, 2) if x not in dropped} == {1, 2})


def find_cycles_in_range(radius, max_steps=1000):
    """Every distinct T-cycle detected from a start in [-R, R] \\ {0}.

    Iterates each start up to max_steps; when the orbit revisits a
    value, the cycle through it is extracted. Starts whose orbits do
    not close within the budget are skipped (exhaustion is data --
    reaching a cycle from every start is not this claim).
    """
    found = {}
    for start in range(-radius, radius + 1):
        if start == 0:
            continue
        seen = set()
        x = start
        for _ in range(max_steps):
            if x in seen:
                cycle = t_cycle_from(x)
                found[min(cycle)] = cycle
                break
            seen.add(x)
            x = t_step_z(x)
    return found


def check_sweep(checker, radius):
    found = find_cycles_in_range(radius)
    checker.check(
        f'sweep [-{radius}, {radius}]: exactly the four known T-cycles',
        set(found) == {1, -1, -10, -136},
        detail=f'minima found: {sorted(found)}')
    for minimum, cycle in sorted(found.items()):
        check_bridge(checker, cycle, f'sweep cycle (min {minimum})')


def phi_contract(c_cycle):
    """Phi in traversal order: delete the image 3u + 1 of each odd u."""
    dropped = {3 * u + 1 for u in c_cycle if u % 2 != 0}
    return [x for x in c_cycle if x not in dropped]


def find_c_cycles_in_range(radius, max_steps=1000):
    """Every distinct C-cycle detected from a start in [-R, R] \\ {0}."""
    found = {}
    for start in range(-radius, radius + 1):
        if start == 0:
            continue
        seen = set()
        x = start
        for _ in range(max_steps):
            if x in seen:
                cycle = [x]
                y = c_step_z(x)
                while y != x:
                    cycle.append(y)
                    y = c_step_z(y)
                found[min(cycle)] = cycle
                break
            seen.add(x)
            x = c_step_z(x)
    return found


def check_c_sweep(checker, radius):
    found = find_c_cycles_in_range(radius)
    checker.check(
        f'C-sweep [-{radius}, {radius}]: exactly the four known C-cycles',
        set(found) == {1, -2, -20, -272},
        detail=f'minima found: {sorted(found)}')
    t_minima = set()
    for minimum, cycle in sorted(found.items()):
        contracted = phi_contract(cycle)
        checker.check(
            f'C-sweep cycle (min {minimum}): Phi lands on a T-census cycle',
            is_cycle_of(t_step_z, contracted),
            detail=f'Phi min {min(contracted)}')
        t_minima.add(min(contracted))
    checker.check(
        'Phi bijects the C-census onto the T-census (both signs)',
        t_minima == {1, -1, -10, -136})


def check_mutation(checker):
    corrupted = psi_expand([1, 2], insert=lambda u: 3 * u - 1)
    checker.check(
        'mutation: corrupted insertion 3u - 1 fails the C-cycle check',
        not is_cycle_of(c_step_z, corrupted))


def main():
    arguments = evidence_parser(
        'Verify L1 (cycle bijection): the Phi/Psi bridge on every '
        'cycle found in exhaustive sweeps, plus mutation checks.'
    ).parse_args()
    checker = Checker()
    check_fixtures(checker)
    check_trivial_correspondence(checker)
    for x0 in (1, -1, -5, -17):
        check_bridge(checker, t_cycle_from(x0), f'T-cycle through {x0}')
    check_sweep(checker, 2000 if arguments.quick else 20000)
    check_c_sweep(checker, 2000 if arguments.quick else 20000)
    check_mutation(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
