#!/usr/bin/env python3
"""Green gate for the all_odd_archimedean_budget lead (Tier 0).

Exits 0 only if every printed assertion holds.  Standard library only;
arbitrary-precision integers throughout.  Three checks:

  (M1) the mod-16 carrier's exact [2,2,2,2] split, exact criticality, and
       exact depth-symmetry, by finite exhaustion;
  (M2) the Archimedean depth-2 density floor, verified against the pinned
       450-hop all-odd certificate's own realized density and exact integer
       margins;
  (X)  extinction of the full all-odd exactly-supercritical tree from the
       pinned onset at depth exactly 465, and the same tree's density
       headroom at extinction.

Usage:  python main.py
"""

from __future__ import annotations

import random
from fractions import Fraction

# log_2 3 strictly bracketed by rationals; the UPPER bound is the one the
# density floor's denominator needs for a valid lower bound on the density.
LOG2_3_LO = Fraction(1584962500721156, 10**15)
LOG2_3_HI = Fraction(1584962500721157, 10**15)
P_STAR_LO = (2 - LOG2_3_HI) / (LOG2_3_HI - 1)  # < p*
P_STAR_HI = (2 - LOG2_3_LO) / (LOG2_3_LO - 1)  # > p*

P_BLOCK_DEPTHS = [1, 2, 2, 2, 1, 2, 2, 2, 2]
Q_BLOCK_DEPTHS = [1, 2, 2, 2, 2, 1, 2, 2, 2]

_POW3: dict[int, int] = {}


def pow3(n: int) -> int:
    """Return cached 3**n."""
    if n not in _POW3:
        _POW3[n] = 3**n
    return _POW3[n]


def next_b(b: int, d: int, d_next: int, D_next: int) -> int:
    """b_{N+1} = (3^d b + 1 + j 3^{D_next}) / 2^{1+d_next} -- the (PT) law."""
    e = 1 + d_next
    A = 3**d * b + 1
    P = pow3(D_next)
    j = (-A * pow(P, -1, 1 << e)) % (1 << e)
    q, rem = divmod(A + j * P, 1 << e)
    if rem != 0:
        raise AssertionError(f'non-zero remainder in next_b: {rem}')
    return q


def int_margin(D: int, H: int) -> int:
    """floor(log2 3^D) - H, exact; >= 0 iff 3^D > 2^H."""
    return pow3(D).bit_length() - 1 - H


def check_m1() -> None:
    """(M1) exact carrier split, criticality, depth-symmetry."""
    hist = {0: 0, 1: 0, 2: 0}
    admits = {1: 0, 2: 0}
    for d in (1, 2):
        for parity_D in (0, 1):
            split = [0, 0, 0, 0]
            for b in range(1, 16, 2):
                seen = set()
                for rep in (parity_D, parity_D + 2):
                    seen.add(tuple(next_b(b, d, dn, rep) & 1 for dn in (1, 2)))
                if len(seen) != 1:
                    raise AssertionError('mod-4 phase must collapse for odd b')
                e1, e2 = seen.pop()
                admits[1] += e1
                admits[2] += e2
                hist[e1 + e2] += 1
                split[0 if e1 and e2 else 1 if e1 else 2 if e2 else 3] += 1
            if split != [2, 2, 2, 2]:
                raise AssertionError((d, parity_D, split))
            print(
                f'  (M1) d={d}, D_next mod 2={parity_D}: '
                f'both/only-1/only-2/dead = {split}'
            )
    total = sum(hist.values())
    mean = Fraction(sum(k * v for k, v in hist.items()), total)
    if not (total == 32 and hist == {0: 8, 1: 16, 2: 8}):
        raise AssertionError((total, hist))
    if mean != 1:
        raise AssertionError(mean)
    if not (admits[1] == admits[2] == 16):
        raise AssertionError(admits)
    print(
        f'  (M1) 32 carrier cells; offspring histogram {hist}; '
        f'mean offspring = {mean} EXACTLY'
    )
    print(
        f"  (M1) cells admitting d'=1: {admits[1]}; d'=2: {admits[2]} "
        '-> exactly depth-symmetric'
    )


def density_floor(m0: int, n: int) -> Fraction:
    """Valid lower bound on the depth-2 density of an n-hop supercritical run."""
    return Fraction(n - m0 - 2) / (n * (LOG2_3_HI - 1)) - 1


def pinned_onset() -> tuple[int, int, int, int]:
    """(D,H,b,d) at anchor 1287 of the random.Random(4112026) 800-block prefix."""
    rng = random.Random(4_112_026)
    letters = ''.join(rng.choice('PQ') for _ in range(800))
    depths = [
        x for L in letters for x in (P_BLOCK_DEPTHS if L == 'P' else Q_BLOCK_DEPTHS)
    ]
    D = H = C = 0
    for N in range(1287):
        C = 3 ** depths[N] * C + (1 << H)
        D += depths[N]
        H += 1 + depths[N + 1]
    b = (C * pow(pow(2, H, pow3(D)), -1, pow3(D))) % pow3(D)
    if not ((D, H) == (2288, 3575) and b % 2 == 1 and pow3(D) > (1 << H)):
        raise AssertionError(f'pinned onset invariant failed: D={D}, H={H}')
    return D, H, b, depths[1287]


def check_m2_and_extinction() -> None:
    """(M2) the floor, and (X) extinction at exactly 465 with its headroom."""
    D0, H0, b0, d0 = pinned_onset()
    m0 = int_margin(D0, H0)
    if m0 != 51:
        raise AssertionError(m0)
    print(f'  (M2) pinned onset: D={D0} H={H0} exact integer margin m0={m0}')
    print(f'  (M2) p* in ({float(P_STAR_LO):.12f}, {float(P_STAR_HI):.12f})')

    # full all-odd + exactly-supercritical tree, no beam
    frontier = [(D0, H0, b0, d0, 0)]
    depth = 0
    peak = 1
    last: tuple[int, int] | None = None
    while frontier:
        depth += 1
        nxt = []
        for D, H, b, d, twos in frontier:
            Dn = D + d
            for dn in (1, 2):
                bn = next_b(b, d, dn, Dn)
                if bn & 1 and pow3(Dn) > (1 << (H + 1 + dn)):
                    nxt.append((Dn, H + 1 + dn, bn, dn, twos + (dn == 2)))
        if nxt:
            last = (depth, max(z[4] for z in nxt))
            peak = max(peak, len(nxt))
        frontier = nxt
    if depth != 465:
        raise AssertionError(depth)
    print(f'  (X)  full tree extinct at depth {depth} (peak frontier {peak})')

    if last is None:
        raise AssertionError('expected nonempty surviving frontier')
    n, twos = last
    realized = Fraction(twos, n)
    floor_n = density_floor(m0, n)
    if realized <= floor_n:
        raise AssertionError((realized, floor_n))
    print(
        f'  (X)  deepest surviving path: {n} hops, depth-2 density '
        f'{twos}/{n} = {float(realized):.6f}'
    )
    print(f'  (M2) required floor at n={n}, m0={m0}: {float(floor_n):.6f}')
    print(
        f'  (X)  headroom above the Archimedean floor at extinction: '
        f'{float(realized - floor_n):+.6f}'
    )

    # the contrapositive length bound, evaluated at the realized density
    eps = P_STAR_LO - realized
    bound = Fraction(m0 + 2) / ((LOG2_3_HI - 1) * eps)
    if n > bound:
        raise AssertionError((n, bound))
    print(
        f'  (M2) length bound at that density: n <= {float(bound):.1f}; '
        f'observed {n} -- binds, tight to '
        f'{100 * (1 - n / float(bound)):.1f}%'
    )


def main() -> int:
    """Run checks (M1), (M2), and (X) for the all-odd Archimedean budget."""
    print('all_odd_archimedean_budget -- runnable check (Tier 0, author-recorded)')
    print('\n(M1) exact mod-16 carrier split:')
    check_m1()
    print('\n(M2)/(X) Archimedean density floor and extinction:')
    check_m2_and_extinction()
    print('\nALL CHECKS PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
