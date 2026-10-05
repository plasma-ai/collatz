#!/usr/bin/env python3
"""Evidence for L9 (bad set structure).

What this checks
----------------
1. Map bridge (0), strongest form: for every n in the range, the
   C-orbit (cut at 1) is EXACTLY the T-orbit with each odd value m
   immediately followed by the intermediate 3m + 1; hence the T-value
   set is contained in the C-value set, the extras are exactly the
   intermediates, and contains-1 agrees. The dip bridge (iii) is
   instantiated NON-VACUOUSLY on fixed-step prefixes not cut at 1:
   the C-prefix aligned to a T-prefix is exactly its interleaving and
   the prefix minima agree (cut-at-1 orbits would make the minima
   comparison tautological -- both always contain 1).
2. Syr bridge: for odd n, the Syr-orbit values are exactly the odd
   T-orbit values, in order.
3. Forward closure (a): the reaches-1 flag is orbit-invariant
   (flag(n) = flag(C(n)) for n > 1) -- checked on 3n+1 AND on the
   3n-1 cousin, where the flag genuinely varies (the bad-set analog
   is inhabited), so the check is non-vacuous.
4. Trivial cycles: 1 -> 4 -> 2 -> 1 under C, 1 -> 2 -> 1 under T.
5. Floor logic (b) at small scale: every n <= N reaches 1 under C
   (small-scale consistency with the cited Barina 2020 verification
   at V = 2^68 -- NOT a re-run of it), hence no nontrivial C-cycle
   meets [1, N] and any B-element orbit value exceeds N.
6. Structure theory (c) + (d) on the inhabited 3n-1 cousin: every
   n <= N resolves (reaches 1 or enters a cycle -- exhaustion would
   fail the check); bad-analog elements exist; each is eventually
   periodic with a cycle avoiding 1, with every in-range cycle member
   inside the bad analog (members above the range bound are not
   classified); each bad orbit attains its minimum m,
   the forward orbit of m never dips below m (sigma infinite, exact:
   verified on the full eventual cycle), and the orbit passes through
   m with m bad -- the PredTree membership reading of (d).

Exact integer arithmetic only; deterministic. Exit 0 iff all checks
pass. Runtime: ~0.2 s (--quick, N = 2000), ~1.5 s (default,
N = 20000).
"""

import sys
from functools import partial

from tools import (
    Checker,
    c_step,
    collatz_c,
    collatz_t,
    evidence_parser,
    orbit_until,
    syracuse,
)


def orbit_to_one(n, step, max_steps):
    """Orbit values of n under step, cut at 1 (1 included); None on
    horizon exhaustion."""
    return orbit_until(n, lambda v: v == 1, step=step, max_steps=max_steps)


def interleave_expected_c(t_values):
    """The C-orbit predicted from a T-orbit by the bridge: each odd
    value m is immediately followed by 3m + 1 (except a final 1)."""
    expected = []
    for i, m in enumerate(t_values):
        expected.append(m)
        if m % 2 == 1 and i + 1 < len(t_values):
            expected.append(3 * m + 1)
    return expected


def prefix_dip_bridge(n, steps):
    """Dip bridge (iii) on fixed-step prefixes NOT cut at 1: the
    C-prefix aligned to the (steps+1)-value T-prefix is exactly its
    interleaving, and their running minima agree at the endpoint."""
    t_values = [n]
    v = n
    for _ in range(steps):
        v = collatz_t(v)
        t_values.append(v)
    c_values = [n]
    w = n
    for _ in range(2 * steps + 2):
        w = collatz_c(w)
        c_values.append(w)
    expected = []
    for m in t_values[:-1]:
        expected.append(m)
        if m % 2 == 1:
            expected.append(3 * m + 1)
    expected.append(t_values[-1])
    return (c_values[:len(expected)] == expected
            and min(expected) == min(t_values))


def resolve_orbit(n, step, max_steps):
    """Classify the orbit of n under step: ('one', values-to-1) if it
    reaches 1, ('cycle', values-to-first-repeat) if it repeats first,
    or ('exhausted', None). Values list starts at n."""
    seen = set()
    values = [n]
    v = n
    for _ in range(max_steps):
        if v == 1:
            return 'one', values
        if v in seen:
            return 'cycle', values
        seen.add(v)
        v = step(v)
        values.append(v)
    return 'exhausted', None


def main():
    arguments = evidence_parser(
        'Verify L9 (bad set structure): the C/T/Syr bridge, forward '
        'closure, small-scale floor consistency, and the (c)/(d) '
        'structure theory on the inhabited 3n-1 cousin.'
    ).parse_args()
    checker = Checker()
    bound = 2000 if arguments.quick else 20000
    horizon = 10 ** 6

    # -- legs 1 + 2: bridge (0) and the Syr bridge, exact interleaving
    bridge_ok = syr_ok = True
    for n in range(1, bound + 1):
        c_values = orbit_to_one(n, collatz_c, horizon)
        t_values = orbit_to_one(n, collatz_t, horizon)
        if c_values is None or t_values is None:
            bridge_ok = False
            break
        if c_values != interleave_expected_c(t_values):
            bridge_ok = False
            break
        if n % 2 == 1:
            odd_t = [v for v in t_values if v % 2 == 1]
            syr_values = orbit_to_one(n, syracuse, horizon)
            if syr_values is None or odd_t != syr_values:
                syr_ok = False
                break
    checker.check(
        f'(0)(i)/(ii): C-orbit = T-orbit interleaved with intermediates '
        f'3m+1, exactly, for all n <= {bound}', bridge_ok)
    prefix_steps = 50 if arguments.quick else 200
    prefix_seeds = list(range(2, min(bound, 2000) + 1))
    prefix_seeds += [2 ** 68 - 1, 2 ** 68, 2 ** 68 + 1,
                     2 ** 71, 2 ** 71 + 1]
    min_ok = all(prefix_dip_bridge(n, prefix_steps)
                 for n in prefix_seeds)
    checker.check(
        f'(0)(iii): running minima agree between aligned C- and '
        f'T-prefixes NOT cut at 1 ({len(prefix_seeds)} seeds incl. '
        f'floor-boundary values, {prefix_steps} T-steps each; '
        f'non-vacuous dip bridge)', min_ok)
    checker.check(
        f'(0) Syr bridge: Syr-orbit = odd T-orbit values, in order, '
        f'for all odd n <= {bound}', syr_ok)

    # -- leg 4: trivial cycles
    checker.check('cycle through 1 under C is 1 -> 4 -> 2 -> 1',
                  collatz_c(1) == 4 and collatz_c(4) == 2
                  and collatz_c(2) == 1)
    checker.check('cycle through 1 under T is 1 -> 2 -> 1',
                  collatz_t(1) == 2 and collatz_t(2) == 1)

    # -- leg 5: floor logic at small scale (consistency, not a re-run
    # of the literature verification)
    all_reach = all(
        orbit_to_one(n, collatz_c, horizon) is not None
        for n in range(1, bound + 1))
    checker.check(
        f'(b) small-scale consistency: every n <= {bound} reaches 1 '
        f'under C (hence no nontrivial C-cycle meets [1, {bound}])',
        all_reach)

    # -- legs 3 + 6: forward closure and (c)/(d) on the 3n-1 cousin,
    # where the bad-set analog is inhabited
    cousin_c = partial(c_step, m=3, b=-1)
    resolution = {}
    exhausted = False
    for n in range(1, bound + 1):
        kind, values = resolve_orbit(n, cousin_c, horizon)
        if kind == 'exhausted':
            exhausted = True
            break
        resolution[n] = (kind, values)
    checker.check(
        f'(c) cousin: every 3n-1 orbit with n <= {bound} resolves '
        f'(reaches 1 or is eventually periodic) within the horizon',
        not exhausted)

    bad = {n for n, (kind, _) in resolution.items() if kind == 'cycle'}
    checker.check(
        f'cousin bad-set analog inhabited below {bound} '
        f'(contains 5 and 17)', 5 in bad and 17 in bad)

    # forward closure on both maps: flag(n) = flag(step(n)) for n > 1
    closure_c = all(
        (orbit_to_one(n, collatz_c, horizon) is not None)
        == (orbit_to_one(collatz_c(n), collatz_c, horizon) is not None)
        for n in range(2, min(bound, 500) + 1))
    in_range_pairs = [n for n in range(2, bound + 1)
                      if cousin_c(n) in resolution]
    closure_cousin = all(
        (n in bad) == (cousin_c(n) in bad) for n in in_range_pairs)
    checker.check(
        '(a) forward closure: reaches-1 flag is orbit-invariant on '
        '3n+1 (sample) and on the 3n-1 cousin (flag varies: '
        'non-vacuous)', closure_c and closure_cousin
        and any(n in bad for n in in_range_pairs)
        and any(n not in bad for n in in_range_pairs))

    # (c)/(d) structure on every cousin bad element
    structure_ok = True
    for n in sorted(bad):
        _, values = resolution[n]           # values end at first repeat
        repeat = values[-1]
        cycle = values[values.index(repeat):-1]   # the eventual cycle
        m = min(values)
        tail_from_min = values[values.index(m):]
        if 1 in cycle:                       # cycle avoids 1
            structure_ok = False
            break
        if not all(v in bad for v in cycle if v <= bound):
            structure_ok = False             # cycle inside the bad set
            break
        if any(v < m for v in tail_from_min):
            structure_ok = False             # sigma(m) infinite, exact
            break
        if not (m in bad or m in cycle):
            structure_ok = False             # PredTree root is bad
            break
    checker.check(
        f'(c)/(d) cousin structure: every bad element <= {bound} is '
        f'eventually periodic, cycle avoids 1 with in-range cycle '
        f'members bad, orbit minimum m attained with forward orbit '
        f'never below m ({len(bad)} bad elements checked)',
        structure_ok and len(bad) > 0)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
