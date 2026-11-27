#!/usr/bin/env python3
"""Grader's independent check of the L1 cycle bijection mechanism.

Subject: wiki/theory/g0_cycles/L1_cycle_bijection (statement field, _proof.md),
as frozen on 2026-11-11 (files as they stood at 2026-11-11T00:19:14Z).

Route. The author sweeps start values of L1's own maps; the reviewer enumerates
integer cycles of 3x + k maps from parity-vector fixed points. This leg uses
neither. It checks the proof's mechanism on every finite map structure, with no
integer arithmetic at all.

The reduction. For odd x, C(x) = 3x + 1 is even and C(3x + 1) = (3x + 1)/2 =
T(x); for even x, T(x) = x/2 = C(x). So T = C on even numbers and T = C o C on
odd numbers, and C sends odd numbers to even numbers. Phi deletes and Psi
inserts C(u) = 3u + 1 for the odd elements u. Abstractly: take a finite set X
split into odd and even points and any map C: X -> X with C(odd) inside
even; define T := C on even points and C o C on odd points,
Phi(G) := G minus C(odd(G)) and Psi(G) := G union C(odd(G)). A C-cycle G of
L1 sits inside the C-closed finite set G, and a T-cycle G inside the C-closed
finite set G union C(odd(G)), of size at most 2|G|. So any counterexample to
L1's bijection clauses would give a counterexample to the abstract statement
on a finite structure. This leg checks the abstract statement on every
structure up to a size bound. That is finite base-case evidence of the
mechanism, not a proof of L1; the proof carries the universal content.

What this checks (exit 0 iff every check passes)
------------------------------------------------
1. Reduction on a window: for every x in [-W, W] minus {0}, C(x) is even when
   x is odd, and T(x) = C(x) (x even) or C(C(x)) (x odd); C and T send
   [1, W] into the positive integers.
2. Exhaustive abstract check: for every n <= N, every split of n points into
   k odd and n - k even points (odd points first, which loses no generality
   since the property is invariant under relabeling) and every map C with
   C(odd) inside even: Phi sends each C-cycle to a T-cycle with the same odd
   points and size |G| - w; Psi sends each T-cycle to a C-cycle of size
   |G| + w; Psi(Phi(G)) = G and Phi(Psi(G)) = G; and Phi is a bijection
   from the set of C-cycles onto the set of T-cycles. N = 7 (full), 5
   (--quick).
3. Falsifiability: (a) dropping the hypothesis C(odd) inside even breaks the
   bijection on some structure with n <= 3, and the first witness is printed;
   (b) three wrong bridges (Phi deletes C of the even points; Phi deletes
   nothing; Psi inserts C(C(u))) are each caught by check 2 at n <= 4.
4. Concrete positive cycles of other maps with odd multipliers: for
   a x + b with (a, b) in {(5, 1), (5, 3), (7, 1), (7, 3)}, every cycle
   reached from a start in [1, S] within a 400-step budget satisfies the
   bridge in its own (a, b) form. Starts that do not repeat within the
   budget are counted and reported, since these maps have orbits that grow.
   No completeness is claimed; the check exercises the bridge on nontrivial
   positive cycles of maps whose multiplier is not 3.
5. Consequence sentences on Z+: the trivial pair {1, 4, 2} <-> {1, 2} has
   lengths 3 and 2, so the correspondence does not preserve length even on
   the trivial pair; and on every positive cycle in check 4 (and the trivial
   cycles) the minimum is odd, so corresponding cycles share their minimum.
6. Definitional attack: under T, {-1, -5, -7, -10} is a fixed point plus a
   3-cycle, and C splits Psi of it into two cycles (lengths 2 and 5).

Exact integer arithmetic only. Deterministic. Standard library only.

Rerun:  python3 grader_check.py            (full, about 12 s)
        python3 grader_check.py --quick    (under 1 s)
"""

import itertools
import sys

WINDOW = 20000
SWEEP = 3000
BUDGET = 400
FAMILIES = [(5, 1), (5, 3), (7, 1), (7, 3)]


def c_step(x, a=3, b=1):
    """Charter-type step: x/2 for even x, a x + b for odd x."""
    return x // 2 if x % 2 == 0 else a * x + b


def t_step(x, a=3, b=1):
    """Shortcut-type step: x/2 for even x, (a x + b)/2 for odd x."""
    return x // 2 if x % 2 == 0 else (a * x + b) // 2


def orbit(step, x0):
    """The periodic orbit through x0 as a frozenset (x0 must be periodic)."""
    members = {x0}
    x = step(x0)
    while x != x0:
        members.add(x)
        x = step(x)
    return frozenset(members)


def is_cycle(step, s):
    """Set predicate: one orbit of the map covers s exactly."""
    if not s:
        return False
    x0 = next(iter(s))
    seen = set()
    x = x0
    for _ in range(len(s)):
        if x not in s or x in seen:
            return False
        seen.add(x)
        x = step(x)
    return x == x0 and seen == s


def finite_cycles(f):
    """Every cycle of a map on range(len(f)) given as a tuple, as frozensets."""
    n = len(f)
    periodic = set()
    for x in range(n):
        y = x
        for _ in range(n):
            y = f[y]
        periodic.add(y)
    found = set()
    done = set()
    for p in periodic:
        if p in done:
            continue
        members = {p}
        y = f[p]
        while y != p:
            members.add(y)
            y = f[y]
        done |= members
        found.add(frozenset(members))
    return found


def abstract_failures(f, k, phi, psi):
    """Failed bridge obligations for map f with odd points range(k)."""
    n = len(f)
    t = tuple(f[f[x]] if x < k else f[x] for x in range(n))
    c_cycles = finite_cycles(f)
    t_cycles = finite_cycles(t)
    problems = []
    images = set()
    for g in c_cycles:
        w = sum(1 for u in g if u < k)
        image = phi(g, f, k)
        images.add(image)
        if image not in t_cycles:
            problems.append(f'Phi({sorted(g)}) = {sorted(image)} is not a '
                            f'T-cycle')
            continue
        if {u for u in image if u < k} != {u for u in g if u < k}:
            problems.append(f'Phi changed odd points of {sorted(g)}')
        if len(image) != len(g) - w:
            problems.append(f'|Phi({sorted(g)})| != |G| - w')
        if psi(image, f, k) != g:
            problems.append(f'Psi(Phi({sorted(g)})) != G')
    for g in t_cycles:
        w = sum(1 for u in g if u < k)
        image = psi(g, f, k)
        if image not in c_cycles:
            problems.append(f'Psi({sorted(g)}) = {sorted(image)} is not a '
                            f'C-cycle')
            continue
        if len(image) != len(g) + w:
            problems.append(f'|Psi({sorted(g)})| != |G| + w')
        if phi(image, f, k) != g:
            problems.append(f'Phi(Psi({sorted(g)})) != G')
    if images != t_cycles or len(images) != len(c_cycles):
        problems.append('Phi is not a bijection of C-cycles onto T-cycles')
    return problems


def phi_true(g, f, k):
    """Phi: delete C(u) for the odd points u of g."""
    return frozenset(g - {f[u] for u in g if u < k})


def psi_true(g, f, k):
    """Psi: insert C(u) for the odd points u of g."""
    return frozenset(g | {f[u] for u in g if u < k})


def maps_with_parity(n, k):
    """Every map on range(n) sending the odd points range(k) to even points."""
    choices = [range(k, n)] * k + [range(n)] * (n - k)
    return itertools.product(*choices)


def all_maps(n):
    """Every map on range(n), with no parity condition."""
    return itertools.product(range(n), repeat=n)


def main():
    quick = '--quick' in sys.argv[1:]
    n_max = 5 if quick else 7
    failures = []
    count = 0

    def check(name, ok, detail=''):
        nonlocal count
        count += 1
        print(f'  [{"ok" if ok else "FAIL"}] {name}'
              + (f' -- {detail}' if detail else ''), flush=True)
        if not ok:
            failures.append(name)

    # 1. the reduction T = C on even, C o C on odd, C(odd) even
    window = [x for x in range(-WINDOW, WINDOW + 1) if x != 0]
    check(f'reduction on [-{WINDOW}, {WINDOW}] minus 0: C(odd) is even, '
          'T = C on even and C o C on odd',
          all((x % 2 == 0 or c_step(x) % 2 == 0)
              and t_step(x) == (c_step(x) if x % 2 == 0
                                else c_step(c_step(x)))
              for x in window))
    check(f'C and T send [1, {WINDOW}] into the positive integers',
          all(c_step(x) > 0 and t_step(x) > 0 for x in range(1, WINDOW + 1)))

    # 2. exhaustive abstract check
    for n in range(1, n_max + 1):
        structures = 0
        c_total = 0
        first = None
        for k in range(n):
            for f in maps_with_parity(n, k):
                structures += 1
                c_total += len(finite_cycles(f))
                problems = abstract_failures(f, k, phi_true, psi_true)
                if problems and first is None:
                    first = f'f={f} k={k}: {problems[0]}'
        check(f'abstract bridge on every map of {n} points with C(odd) '
              f'even ({structures} maps, {c_total} C-cycles)',
              first is None, first or '')

    # 3a. without the parity hypothesis the bijection fails somewhere
    witness = None
    for n in range(1, 4):
        for k in range(n + 1):
            for f in all_maps(n):
                if abstract_failures(f, k, phi_true, psi_true):
                    witness = (f, k)
                    break
            if witness:
                break
        if witness:
            break
    if witness:
        f, k = witness
        detail = (f'witness: points 0..{len(f) - 1}, odd points '
                  f'{list(range(k))}, C = {f}: '
                  + abstract_failures(f, k, phi_true, psi_true)[0])
    else:
        detail = 'no witness found'
    check('dropping C(odd) even breaks the bijection at n <= 3',
          witness is not None, detail)

    # 3b. wrong bridges are caught
    mutants = {
        'Phi deletes C of the even points': (
            lambda g, f, k: frozenset(g - {f[u] for u in g if u >= k}),
            psi_true),
        'Phi deletes nothing': (lambda g, f, k: frozenset(g), psi_true),
        'Psi inserts C(C(u))': (
            phi_true,
            lambda g, f, k: frozenset(g | {f[f[u]] for u in g if u < k})),
    }
    for name, (phi, psi) in mutants.items():
        caught = any(abstract_failures(f, k, phi, psi)
                     for n in range(1, 5) for k in range(n)
                     for f in maps_with_parity(n, k))
        check(f'mutant caught at n <= 4: {name}', caught)

    # 4. concrete positive cycles of a x + b
    positive_cycles = [frozenset({1, 4, 2}), frozenset({1, 2})]
    for a, b in FAMILIES:
        found = set()
        skipped = 0
        for start in range(1, SWEEP + 1):
            seen = set()
            x = start
            for _ in range(BUDGET):
                if x in seen:
                    break
                seen.add(x)
                x = c_step(x, a, b)
            else:
                skipped += 1
                continue
            found.add(orbit(lambda y: c_step(y, a, b), x))
        bad = []
        for g in found:
            d = frozenset(a * u + b for u in g if u % 2)
            image = g - d
            w = len([u for u in g if u % 2])
            if not (d <= g
                    and is_cycle(lambda y: t_step(y, a, b), image)
                    and len(image) == len(g) - w
                    and image | frozenset(a * u + b for u in image if u % 2)
                    == g):
                bad.append(min(g))
            positive_cycles.extend([g, image])
        shape = sorted((min(g), len(g), len([u for u in g if u % 2]))
                       for g in found)
        check(f'{a}x+{b}: bridge on all {len(found)} positive C-cycles '
              f'reached from [1, {SWEEP}] ({skipped} starts did not repeat '
              f'within {BUDGET} steps)',
              bool(found) and not bad,
              f'(min, length, odd count): {shape}')

    # 5. consequence sentences on Z+
    trivial_c = frozenset({1, 4, 2})
    trivial_t = trivial_c - {3 * u + 1 for u in trivial_c if u % 2}
    check('trivial pair: {1,4,2} is a C-cycle, Phi of it is the T-cycle '
          '{1,2}, lengths 3 and 2',
          is_cycle(c_step, trivial_c) and trivial_t == {1, 2}
          and is_cycle(t_step, trivial_t)
          and (len(trivial_c), len(trivial_t)) == (3, 2))
    check(f'every positive cycle above has an odd minimum '
          f'({len(positive_cycles)} cycles)',
          all(min(g) % 2 == 1 for g in positive_cycles))

    # 6. definitional attack
    loose = frozenset({-1, -5, -7, -10})
    expanded = loose | {3 * u + 1 for u in loose if u % 2}
    check('loose reading: T fixes -1 and 3-cycles -5, -7, -10; C splits '
          'Psi of it into cycles of lengths 2 and 5',
          {t_step(x) for x in loose} == loose
          and t_step(-1) == -1
          and sorted(len(orbit(c_step, x)) for x in (-1, -5)) == [2, 5]
          and orbit(c_step, -1) | orbit(c_step, -5) == expanded
          and not is_cycle(c_step, expanded))

    if failures:
        print(f'FAILURES ({len(failures)} of {count} checks): '
              + ', '.join(failures))
        return 1
    print(f'ALL CHECKS PASS ({count} checks)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
