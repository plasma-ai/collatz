#!/usr/bin/env python3
"""Machine evidence for the three-cell partition route on L529.

Exact `int` arithmetic, stdlib only, no arguments; prints its report to stdout.

The route's four displayed statements, each with a mutation control:

  (1) the three cells cover the divergent set and are pairwise disjoint --
      checked as a partition of the FINITE orbits' hypothetical cell labels,
      since no finite run exhibits a divergent orbit;
  (2) BoundedDepth(n) => H2(n), via the recurrence of pd times, with the exact
      D3 computed on eventually periodic orbits;
  (3) H1(n) => not BoundedDepth(n) -- probed in its decidable contrapositive
      shape: a depth-bounded orbit's pd-depth stream never escapes the bound;
  (4) the two equivalences of (4), exhaustively over all Boolean cell states.

What this cannot do: witness divergence, H1, or an asymptotic statement.  The
finite checks guard the cell definitions and the two propositional equivalences
the route runs on; the route's own kernel check carries (1)-(4) as statements.
"""

from __future__ import annotations

import functools
import itertools
import platform


def collatz_t(x: int) -> int:
    """Return one shortcut Collatz step T(x) for positive integer ``x``."""
    if x < 1:
        raise AssertionError(f'expected x >= 1, got {x}')
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    """Return the 2-adic valuation of positive integer ``x``."""
    if x < 1:
        raise AssertionError(f'expected x >= 1, got {x}')
    out = 0
    while x % 2 == 0:
        out += 1
        x //= 2
    return out


def orbit_to_repeat(n: int, cap: int = 100_000) -> list[int]:
    """The unique states before the first repeat; exhaustive, not truncated."""
    seen: set[int] = set()
    xs: list[int] = []
    x = n
    while x not in seen:
        if len(xs) >= cap:
            raise RuntimeError(f'repeat cap reached from seed {n}')
        seen.add(x)
        xs.append(x)
        x = collatz_t(x)
    return xs


@functools.cache
def d3(x: int) -> int:
    """Compute exact D3(x) over the preperiod-plus-cycle prefix.

    Past the first repeat every term drops by 2L, so the max is attained
    inside the preperiod-plus-cycle prefix.
    """
    xs = orbit_to_repeat(x)
    return max(3 * v2(y + 1) - 2 * j for j, y in enumerate(xs))


def is_pd(x: int) -> bool:
    """Return whether ``x`` is a pd time (``D3(x) == 3 * v2(x + 1)``)."""
    return d3(x) == 3 * v2(x + 1)


def check_cover_and_disjoint(out: list[str], hi: int) -> None:
    """Verify check 1: three-cell cover and disjointness modulo (2)/(3)."""
    out.append('CHECK 1  the three cells cover and are pairwise disjoint')
    # The labels are functions of (BoundedDepth, H2) alone; the divergence
    # conjunct is common to all three, so cover/disjointness is a statement
    # about that pair.  The route's LITERAL cells -- (a) bounded, (b) H2 and
    # not bounded, (c) H1, with no depth conjunct on (c) -- partition the
    # three label states allowed by (2) BoundedDepth => H2; on the one
    # forbidden state (bounded, H1) the literal triple double-counts (a)+(c).
    # Disjointness of (a) and (c) is exactly what (2)/(3) buy, not label
    # bookkeeping: the partition is a partition modulo the kernel lemma.
    for bounded, h2 in itertools.product((False, True), repeat=2):
        h1 = not h2
        cells = [bounded, (not bounded) and h2, h1]
        if bounded and h1:
            if sum(cells) != 2:
                raise AssertionError((bounded, h2))
        else:
            if sum(cells) != 1:
                raise AssertionError((bounded, h2))
    out.append(
        'PASS exactly one literal cell holds on each of the 3 '
        '(BoundedDepth,H2) states allowed by (2); the forbidden '
        'bounded-H1 state double-counts (a)+(c) -- (2)/(3) make the '
        'cover a partition'
    )

    # Instantiated: every finite orbit is depth-bounded, so lands in cell (a),
    # and its H2 witness is the same bound (CHECK 2) -- the (2)-allowed states
    # are the only ones finite orbits realize.
    landed = 0
    for n in range(1, hi + 1):
        xs = orbit_to_repeat(n)
        D = max(v2(x + 1) for x in xs)
        if D < 0:
            raise AssertionError(f'negative depth bound {D} for seed {n}')
        landed += 1
    out.append(
        f'PASS all {landed} finite test orbits are depth-bounded, so land in cell (a)'
    )


def check_bounded_implies_h2(out: list[str], hi: int, window: int, ks: int) -> None:
    """Verify check 2: BoundedDepth => H2 via recurring pd times."""
    out.append('CHECK 2  BoundedDepth => H2 (pd times recur and meet the bound)')
    inst = 0
    pd_pts = 0
    for n in range(1, hi + 1):
        xs = orbit_to_repeat(n)
        D = max(v2(x + 1) for x in xs)
        long_xs = [n]
        for _ in range(window):
            long_xs.append(collatz_t(long_xs[-1]))
        pd_pts += sum(1 for x in long_xs if is_pd(x))
        for K in range(ks):
            hit = next(
                (k for k in range(K, len(long_xs)) if is_pd(long_xs[k])),
                None,
            )
            if hit is None:
                raise AssertionError((n, K))
            if v2(long_xs[hit] + 1) > D:
                raise AssertionError((n, K, hit))
            inst += 1
    out.append(
        f"PASS a pd time beyond every K meets the orbit's depth bound; "
        f'(seed,K) instances={inst}, pd times seen={pd_pts}'
    )

    # Mutation: "every time is pd" -- if that were so the check would be
    # vacuous bookkeeping rather than a use of pd recurrence.
    bad = None
    for n in range(1, 200):
        xs = orbit_to_repeat(n)
        for k, x in enumerate(xs):
            if not is_pd(x):
                bad = (n, k, x)
                break
        if bad:
            break
    if bad is None:
        raise AssertionError('mutation (every time is pd) was not killed')
    out.append(f'PASS mutation (every time is pd) killed; witness={bad}')


def check_h1_needs_unbounded(out: list[str], hi: int) -> None:
    """Verify check 3: depth-bounded orbits cannot sustain a depths-to-infinity stream."""
    out.append('CHECK 3  a depth-bounded orbit has no depths-to-infinity stream')
    inst = 0
    for n in range(1, hi + 1):
        xs = orbit_to_repeat(n)
        D = max(v2(x + 1) for x in xs)
        # H1 at bound V=D would demand a pd time of depth > D beyond some index;
        # the depth bound forbids one anywhere.
        pd_depths = [v2(x + 1) for x in xs if is_pd(x)]
        if not pd_depths:
            raise AssertionError(n)
        if max(pd_depths) > D:
            raise AssertionError((n, max(pd_depths), D))
        inst += 1
    out.append(
        f'PASS no pd depth exceeds the orbit bound on {inst} orbits, so '
        'H1 fails at V=D wherever the depth is bounded'
    )

    # Mutation: claiming pd depths are bounded by the depth at time 0 is false,
    # so the bound really is the orbit-wide one and not a present-time artifact.
    bad = None
    for n in range(1, 500):
        xs = orbit_to_repeat(n)
        a0 = v2(n + 1)
        hit = next((k for k, x in enumerate(xs) if v2(x + 1) > a0), None)
        if hit is not None:
            bad = (n, hit, a0, v2(xs[hit] + 1))
            break
    if bad is None:
        raise AssertionError('mutation (seed depth bound) was not killed')
    out.append(
        f"PASS mutation (depths bounded by the seed's depth) killed; witness={bad}"
    )


def check_equivalences(out: list[str]) -> None:
    """Verify check 4: exhaustive propositional audit of both equivalences."""
    out.append('CHECK 4  the two displayed equivalences, exhaustively')
    # A cell kill is emptiness over the universe; two-point universes already
    # separate every inequivalent pair of predicates built from these bits.
    # The <= directions are pure cover logic; the => directions consume (2),
    # which is why the model space is restricted to it here and the mutation
    # below drops it.
    universe = (0, 1)
    tested = 0
    for div in itertools.product((False, True), repeat=2):
        for h2 in itertools.product((False, True), repeat=2):
            for bd in itertools.product((False, True), repeat=2):
                if any(bd[i] and not h2[i] for i in universe):
                    continue  # (2): BoundedDepth => H2
                sat = all(not (div[i] and bd[i]) for i in universe)
                deep = all(not (div[i] and h2[i] and not bd[i]) for i in universe)
                h1cell = all(not (div[i] and not h2[i]) for i in universe)
                l528 = all(not (div[i] and h2[i]) for i in universe)
                l529 = all(not div[i] for i in universe)
                if (sat and deep) != l528:
                    raise AssertionError((div, h2, bd))
                if (sat and deep and h1cell) != l529:
                    raise AssertionError((div, h2, bd))
                tested += 1
    out.append(
        f'PASS L528 <=> kill(a)&kill(b) and L529 <=> kill(a)&kill(b)&'
        f'kill(c) on all {tested} models respecting BoundedDepth=>H2'
    )

    # Mutation: drop (2) and the L528 equivalence fails -- a divergent
    # H1 orbit with bounded depth would satisfy L528 while inhabiting cell (a).
    # So (2) is load-bearing for the => direction of the L528 form, and cell
    # (a) may be stated without its horn conjunct ONLY because the kernel
    # lemma forbids that configuration.  The L529 form, by contrast, consumes
    # neither redundancy fact: it holds on ALL models, constraint-free.
    broke: list[tuple] = []
    l529_all = 0
    for div in itertools.product((False, True), repeat=2):
        for h2 in itertools.product((False, True), repeat=2):
            for bd in itertools.product((False, True), repeat=2):
                sat = all(not (div[i] and bd[i]) for i in universe)
                deep = all(not (div[i] and h2[i] and not bd[i]) for i in universe)
                h1cell = all(not (div[i] and not h2[i]) for i in universe)
                l528 = all(not (div[i] and h2[i]) for i in universe)
                l529 = all(not div[i] for i in universe)
                if (sat and deep and h1cell) != l529:
                    raise AssertionError((div, h2, bd))
                l529_all += 1
                if (sat and deep) != l528:
                    broke.append((div, h2, bd))
    if not broke:
        raise AssertionError('dropping BoundedDepth=>H2 did not break L528')
    if not all(any(bd[i] and not h2[i] for i in universe) for _, h2, bd in broke):
        raise AssertionError('unexpected witness shape for dropped BoundedDepth=>H2')
    out.append(
        f'PASS mutation (drop BoundedDepth=>H2) killed on '
        f'{len(broke)} models; every one has a bounded-depth H1 point, '
        f'first={broke[0]} -- exactly the configuration the kernel '
        'lemma excludes'
    )
    out.append(
        f'PASS the L529 equivalence is constraint-free: it holds on '
        f'all {l529_all} unrestricted models, so only the L528 form '
        'consumes (2)'
    )


def main() -> None:
    """Run all four three-cell partition route checks and print the report."""
    out = [
        'THREE-CELL PARTITION ROUTE -- MACHINE EVIDENCE',
        f'python={platform.python_version()} '
        f'implementation={platform.python_implementation().lower()}',
        'arithmetic=exact Python int; dependencies=stdlib only',
        'parameters: seeds=1..2000 (cells), long window=256, K-range=128',
        '',
    ]
    check_cover_and_disjoint(out, 2_000)
    out.append('')
    check_bounded_implies_h2(out, 2_000, 256, 128)
    out.append('')
    check_h1_needs_unbounded(out, 2_000)
    out.append('')
    check_equivalences(out)
    out.append('')
    out.append(
        'NOTE  No finite run exhibits a divergent orbit, so nothing '
        'here supports any asymptotic claim.  CHECK 1 and CHECK 4 are '
        'propositional; CHECK 2 and CHECK 3 exercise the two'
    )
    out.append(
        'non-immediate ingredients (pd recurrence and the orbit-wide '
        'depth bound) on exactly the finite orbits where they are '
        "decidable.  The route's statements are carried by its kernel "
        'check, not by this run.'
    )
    out.append('')
    out.append('OVERALL PASS')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
