#!/usr/bin/env python3
"""Independent check of the L1 cycle bijection by complete period-bounded census.

Subject: wiki/theory/g0_cycles/L1_cycle_bijection (statement field, _proof.md),
as frozen on 2026-11-11 (files as they stood at 2026-11-11T00:19:14Z).

Route. The author's evidence finds cycles by iterating from every start in a
window [-R, R] and checks the bridge in traversal order (lists). This leg uses
a structurally different route:

* Cycles are enumerated, not swept. Every integer x with f^n(x) = x has a
  parity vector v of length n, and on the integers whose first n parities are
  v the map f^n is one affine map x -> (a x + b) / d. So x is the unique
  rational fixed point b / (d - a) of that affine map. A depth-first walk over
  all parity vectors of length <= n_max, keeping the integer fixed points that
  really have that parity vector under exact iteration, therefore lists every
  integer cycle of period <= n_max, of either sign, and nothing else.
* Phi and Psi are plain set operations, and "is a cycle" is a set predicate
  (one orbit that covers the set exactly), independent of any traversal order.
* The maps are checked for the whole 3x + k family (k odd): C_k(x) = x/2 or
  3x + k, T_k(x) = x/2 or (3x + k)/2, with Phi_k / Psi_k deleting / inserting
  3u + k. L1 is the case k = 1. The L1 proof uses only that 3u + 1 is even
  for odd u, that T(u) = C(C(u)) for odd u, and unique preimages inside a
  cycle, all of which hold verbatim for every odd k. For k != 1 the maps have
  many nontrivial positive cycles, so the construction is exercised on cycles
  with many odd elements, which the k = 1 positive census cannot supply.

What this checks (exit 0 iff every check passes)
------------------------------------------------
1. For each k and period bound M (C side) with M - 1 (T side):
   a. every enumerated C_k-cycle G: Phi(G) is a T_k-cycle, has the same odd
      elements, has size |G| - w, and Psi(Phi(G)) = G;
   b. every enumerated T_k-cycle G: Psi(G) is a C_k-cycle, has the same odd
      elements, has size |G| + w, and Phi(Psi(G)) = G;
   c. the images match the independent censuses exactly:
      Phi(all C_k-cycles of period <= M)
        = {T_k-cycles G of period <= M - 1 with |G| + w <= M},
      which is a complete slice on both sides because w >= 1 for every
      cycle other than {0}.
2. Enumerator sanity: for every k, each cycle of period <= the bound that is
   reached by direct iteration from a start in [-3000, 3000] is in the
   enumerated census (an iteration route cross-checking the algebraic one).
   For k = 1: the enumerator finds exactly the known integer cycles of the
   period bound (positive {1, 2} and {1, 4, 2}; negative through -1, -5, -17;
   and {0}), and Phi({1, 4, 2}) = {1, 2}, Psi({1, 2}) = {1, 4, 2}.
3. Mutation self-test: six wrong versions of Phi or Psi are each run through
   check 1 on k = 1 and must each be caught, so the checks above are not
   decoration.
4. Parenthetical witness (the statement's "a threshold that refers to ...
   its length need not transfer"): for k = 1 on the negative integers the
   cycle through -5 has C-length 5 and T-length 3, and for k = 5 on the
   positive integers corresponding cycles have different lengths, so a length
   threshold is not carried across by the correspondence.
5. Definitional attack (proof Remark 2): if "cyclic permutation" were read
   loosely as one cycle plus fixed points, {-1, -5, -7, -10} would be a
   T-"cycle" (T fixes -1) and Psi of it is not a C-cycle under either
   reading, so Remark 2 needs the strict reading that the statement uses. On
   the positive integers neither map has a fixed point, so the two readings
   agree there; the sampled check on [1, 100000] only illustrates the
   one-line proof (x/2 = x and 3x + 1 = x and (3x + 1)/2 = x have no
   positive solution).

Exact integer arithmetic only. Deterministic. Standard library only.

Rerun:  python3 cycle_bijection_check.py
Runtime: about 8 s on a current laptop.
"""

import sys

# family parameters k and the C-side period bound M used for each
FAMILY = {
    1: 25,
    -1: 22,
    3: 20,
    5: 22,
    7: 20,
    11: 20,
    13: 20,
    17: 20,
    19: 20,
    23: 20,
    25: 20,
    29: 20,
    31: 20,
}

# start window for the enumerator's completeness sanity check (check 2)
SANITY_RADIUS = 3000


def c_step(x, k):
    """Charter-type step C_k on the integers."""
    return x // 2 if x % 2 == 0 else 3 * x + k


def t_step(x, k):
    """Shortcut-type step T_k on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + k) // 2


def phi(cycle, k):
    """Phi_k: delete the images 3u + k of the odd elements."""
    return cycle - {3 * u + k for u in cycle if u % 2 != 0}


def psi(cycle, k):
    """Psi_k: insert the images 3u + k of the odd elements."""
    return cycle | {3 * u + k for u in cycle if u % 2 != 0}


def odd_part_of(cycle):
    """The set of odd elements."""
    return frozenset(u for u in cycle if u % 2 != 0)


def is_cycle(step, k, cycle):
    """Set predicate: one orbit of the map covers the set exactly."""
    if not cycle:
        return False
    start = min(cycle)
    visited = set()
    x = start
    for _ in range(len(cycle)):
        if x not in cycle or x in visited:
            return False
        visited.add(x)
        x = step(x, k)
    return x == start and visited == cycle


def orbit_set(step, k, x0):
    """The periodic orbit through x0 as a frozenset (x0 must be periodic)."""
    members = [x0]
    x = step(x0, k)
    while x != x0:
        members.append(x)
        x = step(x, k)
    return frozenset(members)


def swept_cycles(step, k, radius, period_bound, max_steps=5000):
    """Cycles of period <= period_bound reached from starts in [-R, R].

    Raises if a start does not revisit a value within max_steps, so a
    skipped start can never hide a cycle.
    """
    found = set()
    for start in range(-radius, radius + 1):
        seen = set()
        x = start
        for _ in range(max_steps):
            if x in seen:
                break
            seen.add(x)
            x = step(x, k)
        else:
            raise RuntimeError(f'k={k}: start {start} exhausted the budget')
        cycle = orbit_set(step, k, x)
        if len(cycle) <= period_bound:
            found.add(cycle)
    return found


def enumerate_cycles(kind, k, n_max):
    """Every integer cycle of the map with period <= n_max.

    Walks parity vectors depth first. Along a vector the iterate is the
    affine map x -> (a x + b) / d; a fixed point solves x (d - a) = b. An
    integer fixed point is kept only if exact iteration reproduces the vector
    and returns to x. For the charter map, a parity 1 is never followed by a
    parity 1 inside a real orbit (3u + k is even), so such prefixes are
    pruned; the cyclic wrap is left to the exact iteration check.
    """
    step = c_step if kind == 'C' else t_step
    found = set()
    # stack entries: (a, b, d, parity vector)
    stack = [(1, 0, 1, ())]
    while stack:
        a, b, d, vector = stack.pop()
        n = len(vector)
        if n > 0:
            denominator = d - a
            if denominator == 0:
                raise ArithmeticError(f'degenerate affine map at {vector}')
            if b % denominator == 0:
                x = b // denominator
                y = x
                ok = True
                for parity in vector:
                    if y % 2 != parity:
                        ok = False
                        break
                    y = step(y, k)
                if ok and y == x:
                    found.add(orbit_set(step, k, x))
        if n == n_max:
            continue
        # even step: y -> y / 2
        stack.append((a, b, 2 * d, vector + (0,)))
        # odd step
        if kind == 'T':
            stack.append((3 * a, 3 * b + k * d, 2 * d, vector + (1,)))
        elif not vector or vector[-1] == 0:
            stack.append((3 * a, 3 * b + k * d, d, vector + (1,)))
    return found


def bridge_failures(k, m_bound, c_cycles, t_cycles, phi_map, psi_map):
    """Every failed obligation of check 1 for one k, as messages."""
    failures = []
    for cycle in c_cycles:
        w = len(odd_part_of(cycle))
        image = frozenset(phi_map(cycle, k))
        if not is_cycle(t_step, k, image):
            failures.append(f'k={k}: Phi of C-cycle min {min(cycle)} '
                            f'is not a T-cycle')
            continue
        if odd_part_of(image) != odd_part_of(cycle):
            failures.append(f'k={k}: Phi changed odd elements, min '
                            f'{min(cycle)}')
        if len(image) != len(cycle) - w:
            failures.append(f'k={k}: Phi size {len(image)} != '
                            f'{len(cycle)} - {w}')
        if frozenset(psi_map(image, k)) != cycle:
            failures.append(f'k={k}: Psi(Phi(G)) != G, min {min(cycle)}')
    for cycle in t_cycles:
        w = len(odd_part_of(cycle))
        image = frozenset(psi_map(cycle, k))
        if not is_cycle(c_step, k, image):
            failures.append(f'k={k}: Psi of T-cycle min {min(cycle)} '
                            f'is not a C-cycle')
            continue
        if odd_part_of(image) != odd_part_of(cycle):
            failures.append(f'k={k}: Psi changed odd elements, min '
                            f'{min(cycle)}')
        if len(image) != len(cycle) + w:
            failures.append(f'k={k}: Psi size {len(image)} != '
                            f'{len(cycle)} + {w}')
        if frozenset(phi_map(image, k)) != cycle:
            failures.append(f'k={k}: Phi(Psi(G)) != G, min {min(cycle)}')
    images = {frozenset(phi_map(cycle, k)) for cycle in c_cycles}
    t_slice = {cycle for cycle in t_cycles
               if len(cycle) + len(odd_part_of(cycle)) <= m_bound}
    if images != t_slice or len(images) != len(c_cycles):
        failures.append(f'k={k}: Phi(C-census, period <= {m_bound}) is not '
                        f'a bijection onto the T-census slice '
                        f'({len(c_cycles)} C, {len(images)} images, '
                        f'{len(t_slice)} in slice)')
    return failures


def census(k, m_bound):
    """Complete C-census to period M and T-census to period M - 1."""
    return (enumerate_cycles('C', k, m_bound),
            enumerate_cycles('T', k, m_bound - 1))


def describe(cycles):
    """Short census line: (min, length, odd count) per cycle."""
    rows = sorted((min(c), len(c), len(odd_part_of(c))) for c in cycles)
    return ', '.join(f'(min {lo}, len {n}, w {w})' for lo, n, w in rows)


def main():
    failures = []
    count = 0

    def check(name, ok, detail=''):
        nonlocal count
        count += 1
        print(f'  [{"ok" if ok else "FAIL"}] {name}'
              + (f' -- {detail}' if detail else ''))
        if not ok:
            failures.append(name)

    censuses = {}
    # 1. the bridge on complete period-bounded censuses, whole family
    for k, m_bound in FAMILY.items():
        c_cycles, t_cycles = census(k, m_bound)
        censuses[k] = (c_cycles, t_cycles)
        positive = [c for c in c_cycles if min(c) > 0]
        max_w = max(len(odd_part_of(c)) for c in positive)
        problems = bridge_failures(k, m_bound, c_cycles, t_cycles, phi, psi)
        swept_c = swept_cycles(c_step, k, SANITY_RADIUS, m_bound)
        swept_t = swept_cycles(t_step, k, SANITY_RADIUS, m_bound - 1)
        check(f'k={k}: enumerator holds every swept cycle of bounded period '
              f'({len(swept_c)} C, {len(swept_t)} T)',
              swept_c <= c_cycles and swept_t <= t_cycles)
        check(f'k={k}: bridge on all {len(c_cycles)} C-cycles (period <= '
              f'{m_bound}) and {len(t_cycles)} T-cycles (period <= '
              f'{m_bound - 1}); {len(positive)} positive C-cycles, max w '
              f'{max_w} among them',
              not problems, '; '.join(problems[:3]))

    # 2. k = 1: known census and the trivial correspondence
    c_cycles, t_cycles = censuses[1]
    expected_t = {frozenset({0}), frozenset({1, 2}), frozenset({-1}),
                  orbit_set(t_step, 1, -5), orbit_set(t_step, 1, -17)}
    expected_c = {frozenset({0}), frozenset({1, 4, 2}), frozenset({-1, -2}),
                  orbit_set(c_step, 1, -5), orbit_set(c_step, 1, -17)}
    check(f'k=1: C-census to period {FAMILY[1]} is exactly {{0}}, {{1,4,2}} '
          'and the cycles through -1, -5, -17',
          c_cycles == expected_c, describe(c_cycles))
    check(f'k=1: T-census to period {FAMILY[1] - 1} is exactly {{0}}, '
          '{1,2} and the cycles through -1, -5, -17',
          t_cycles == expected_t, describe(t_cycles))
    check('k=1: Phi({1,4,2}) = {1,2} and Psi({1,2}) = {1,4,2}',
          phi(frozenset({1, 4, 2}), 1) == {1, 2}
          and psi(frozenset({1, 2}), 1) == {1, 4, 2})

    # 3. mutation self-test: wrong bridges must be caught by check 1
    mutants = {
        'Phi deletes (3u+k)/2': (
            lambda s, k: s - {(3 * u + k) // 2 for u in s if u % 2}, psi),
        'Phi deletes nothing': (lambda s, k: set(s), psi),
        'Phi deletes every even element': (
            lambda s, k: {u for u in s if u % 2}, psi),
        'Psi inserts 3u+k+2': (
            phi, lambda s, k: s | {3 * u + k + 2 for u in s if u % 2}),
        'Psi inserts (3u+k)/2': (
            phi, lambda s, k: s | {(3 * u + k) // 2 for u in s if u % 2}),
        'Psi inserts 3u+k after every element': (
            phi, lambda s, k: s | {3 * u + k for u in s}),
    }
    for name, (phi_map, psi_map) in mutants.items():
        problems = bridge_failures(1, FAMILY[1], c_cycles, t_cycles,
                                   phi_map, psi_map)
        check(f'mutation caught: {name}', bool(problems),
              f'{len(problems)} obligations failed')

    # 4. parenthetical: lengths are not carried across the correspondence
    minus_five = orbit_set(c_step, 1, -5)
    check('k=1, negative side: C-cycle through -5 has length 5, its '
          'T-partner length 3',
          len(minus_five) == 5 and len(phi(minus_five, 1)) == 3)
    c5, _ = censuses[5]
    shifted = sorted((len(c), len(phi(c, 5))) for c in c5 if min(c) > 0)
    check('k=5, positive side: corresponding cycles have different lengths',
          bool(shifted) and all(n_c > n_t for n_c, n_t in shifted),
          f'(C-length, T-length) pairs: {shifted}')

    # 5. definitional attack: a looser reading of "cyclic permutation"
    loose = frozenset({-1, -5, -7, -10})
    loose_cycles = sorted(len(orbit_set(t_step, 1, x)) for x in (-1, -5))
    expanded = psi(loose, 1)
    expanded_cycles = sorted(len(orbit_set(c_step, 1, x)) for x in (-1, -5))
    check('loose reading (one cycle plus fixed points): T permutes '
          '{-1,-5,-7,-10} as a fixed point plus a 3-cycle, and Psi of it '
          'splits into C-cycles of lengths 2 and 5',
          {t_step(x, 1) for x in loose} == loose
          and loose_cycles == [1, 3]
          and {c_step(x, 1) for x in expanded} == expanded
          and expanded_cycles == [2, 5]
          and not is_cycle(c_step, 1, frozenset(expanded)))
    window = range(1, 100001)
    check('no fixed point of C or T on [1, 100000] (the readings agree on '
          'Z+; C(x) = x and T(x) = x have no positive solution)',
          all(c_step(x, 1) != x and t_step(x, 1) != x for x in window))

    if failures:
        print(f'FAILURES ({len(failures)} of {count} checks): '
              + ', '.join(failures))
        return 1
    print(f'ALL CHECKS PASS ({count} checks)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
