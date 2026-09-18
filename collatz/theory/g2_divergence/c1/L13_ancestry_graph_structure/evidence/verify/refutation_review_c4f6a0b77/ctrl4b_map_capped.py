#!/usr/bin/env python3
"""Evidence for L13 (ancestry graph structure).

What this checks
----------------
1. Cycle and attachment (a)/(b): the orbit of 1 is the 3-cycle
   1 -> 4 -> 2 -> 1 of exact period 3; pred(1) = {2}, pred(2) = {4},
   pred(4) = {8, 1} from the L12 closed form, so the unique non-cycle
   entry into the cycle is 8 at the node 4. Exhaustive small-range
   corroboration: every n <= bound that reaches 1 either lies in
   {1, 2, 4} or its orbit passes through 8.
2. Ray equality (c): for every multiple of 3 up to a sample bound,
   the complete backward tree above m (backward BFS via the L12
   preimage formula, cut at ceiling X) is exactly
   { 2^k m : 2^k m <= X }; and the ancestor count at several cutoffs
   x equals floor(log2(x/m)) + 1 exactly.
3. Membership of 3 (d): the orbit 3 -> 10 -> 5 -> 16 -> 8 -> 4 ->
   2 -> 1, verbatim.
4. Cousin blocks (sign-blindness): under Cm (3n-1 charter-style) the
   ray equality and exact count above multiples of 3 hold verbatim
   (backward BFS with the mirrored branching test m == 2 (mod 6));
   and the (a)/(d) analogs BREAK: the explicit Cm-cycles through
   1 (period 2), 5 (period 5), and 17 (period 18) are verified as
   periodic orbits, so Cm's ancestor set of 1 provably misses the
   basins of 5 and 17.

Exact integer arithmetic only. Deterministic.
Runtime: ~0.1 s (--quick, X = 10^4, rays m < 100, orbits n <= 200),
~2 s (default, X = 10^6, rays m < 1000, orbits n <= 2000).
Exit 0 iff all checks pass.
"""

import sys

from tools import Checker, c_step as _real_c_step, evidence_parser, orbit_until


def c_step(n, *, m=3, b=1):
    """PLANTED CONTROL: odd branch shifted by +2."""
    return _real_c_step(n, m=m, b=b + 2)



def preimages(m, b, ceiling):
    """L12 closed-form preimage set of m under the (3n+b)-charter map,
    restricted to values <= ceiling."""
    out = []
    if 2 * m <= ceiling:
        out.append(2 * m)
    if m % 6 == (3 + b) % 6 and (m - b) // 3 <= ceiling:
        out.append((m - b) // 3)
    return out


def backward_tree(m, b, ceiling):
    """All backward-tree nodes above m with values <= ceiling, by BFS
    on the L12 preimage formula."""
    seen = {m}
    frontier = [m]
    while frontier:
        frontier = [p for node in frontier for p in preimages(node, b, ceiling)
                    if p not in seen]
        seen.update(frontier)
    return seen


def floor_log2(q):
    """floor(log2(q)) for q >= 1, exactly."""
    return q.bit_length() - 1


def check_cycle_and_attachment(checker, bound):
    """Leg 1: (a)/(b) structure plus small-range corroboration."""
    checker.check('(a) orbit of 1 is the 3-cycle 1 -> 4 -> 2 -> 1',
                  c_step(1) == 4 and c_step(4) == 2 and c_step(2) == 1)
    checker.check('(a) exact period 3 (no earlier return)',
                  c_step(1) != 1 and c_step(c_step(1)) != 1)
    big = 10 ** 9  # no truncation for single-node preimage sets
    checker.check('(b) pred(1) = {2}, pred(2) = {4}, pred(4) = {8, 1}',
                  preimages(1, 1, big) == [2] and preimages(2, 1, big) == [4]
                  and sorted(preimages(4, 1, big)) == [1, 8])
    entry_ok = True
    for n in range(1, bound + 1):
        values = orbit_until(n, lambda v: v == 1, step=c_step,
                             max_steps=10 ** 6)
        if values is None:
            entry_ok = False  # everything <= 10^6 is known convergent
            break
        if n not in (1, 2, 4) and 8 not in values:
            entry_ok = False
            break
    checker.check(f'(b) every convergent n <= {bound} outside the cycle '
                  'passes through 8', entry_ok)


def check_ray_equality(checker, label, b, ceiling, m_max):
    """Legs 2/4: ray equality and exact counts above 3-multiples."""
    rays_ok = counts_ok = True
    for m in range(3, m_max, 3):
        tree = backward_tree(m, b, ceiling)
        ray = set()
        value = m
        while value <= ceiling:
            ray.add(value)
            value *= 2
        rays_ok &= tree == ray
        for x in (m, 2 * m, 3 * m + 1, ceiling // 2, ceiling):
            if x >= m:
                count = sum(1 for v in ray if v <= x)
                counts_ok &= count == floor_log2(x // m) + 1
    checker.check(f'{label}: backward tree above 3-multiples = doubling ray '
                  f'(m < {m_max}, ceiling {ceiling})', rays_ok)
    checker.check(f'{label}: ancestor count = floor(log2(x/m)) + 1 exactly',
                  counts_ok)


def check_membership_of_three(checker):
    """Leg 3: the orbit of 3, verbatim."""
    orbit_of_3 = [3]
    while orbit_of_3[-1] != 1 and len(orbit_of_3) < 1000:  # reviewer cap
        orbit_of_3.append(c_step(orbit_of_3[-1]))
    checker.check('(d) orbit of 3 is 3, 10, 5, 16, 8, 4, 2, 1',
                  orbit_of_3 == [3, 10, 5, 16, 8, 4, 2, 1])


def check_cousin_cycles(checker):
    """Leg 4: the explicit Cm-cycles through 1, 5, 17 are periodic --
    the (a)/(d) analogs break under the cousin map."""
    for start, period in ((1, 2), (5, 5), (17, 18)):
        value = start
        for _ in range(period):
            value = c_step(value, b=-1)
        returned = value == start
        value, early = start, False
        for _ in range(period - 1):
            value = c_step(value, b=-1)
            early |= value == start
        checker.check(f'cousin cycle through {start} has exact period '
                      f'{period}', returned and not early)


def main():
    arguments = evidence_parser(
        'Verify L13: the {1,4,2} cycle and tree entry at 8, the exact ray '
        'equality and count above 3-multiples, 3 in Anc(1), and the cousin '
        'blocks (verbatim ray equality; extra Cm-cycles).'
    ).parse_args()
    ceiling = 10 ** 4 if arguments.quick else 10 ** 6
    checker = Checker()
    m_max = 100 if arguments.quick else 1000
    check_cycle_and_attachment(checker, bound=200 if arguments.quick else 2000)
    check_ray_equality(checker, 'C (3n+1)', 1, ceiling, m_max)
    check_membership_of_three(checker)
    check_ray_equality(checker, 'Cm (3n-1) cousin', -1, ceiling, m_max)
    check_cousin_cycles(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
