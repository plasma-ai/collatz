#!/usr/bin/env python3
"""Exhaustive bounded-letter coverage of unit classes mod 3^K for K <= 4.

From the repository root: uv run --no-sync python <this path> [--quick].
The default run checks K = 1, 2, 3, 4; --quick checks K = 1, 2, 3 and the
growth identity at K = 2 only. Measured cost: under ten seconds and under
2 GB of memory for the default run, under a second for --quick.

Objects. A letter is an integer a in {1, ..., 6}. For a 3-adic unit t, a word
w = (a_1, ..., a_L) is valid at t when the inverse trajectory x_0 = t,
x_i = (2^{a_i} x_{i-1} - 1)/3 stays in Z_3; its source is x_L. Validity forces
every x_i with i < L to be a unit (a multiple of 3 has no valid next letter).
At a unit y exactly three letters of the valid parity are at most 6, and
exactly two of their values (2^a y - 1)/3 are units: the live children.

Checked clauses.
(a) Coverage. For (K, L) in (1, 1), (2, 7), (3, 8), (4, 11): for every unit t
    and every unit class s mod 3^K there is a valid word of length exactly L
    with letters at most 6 whose source is a unit congruent to s mod 3^K.
(b) Minimality. For (K, L) in (2, 6), (3, 7), (4, 10) clause (a) fails for
    some pair (t, s).
(c) Growth identity, target side. In w = 3y + 1 coordinates the forward maps
    are P_a(w) = 1 + 3 2^{-a} w. For a unit class s mod 3^K put
    C_0 = {3s + 1 mod 3^{K+1}} and C_L = union over a of P_a(C_{L-1}), a set
    of classes mod 3^{K+1+L}. Then |C_L| = 2 |C u 4^{-1}C u 4^{-2}C| with
    C = C_{L-1}, and C_L is every class w = 1 mod 3, w != 1 mod 9 exactly
    from L_K on (target-side form of (a) and (b)), for every unit class s
    mod 3^K, K = 2, 3 (K = 2 only under --quick).

Reduction to a finite check. x_L mod 3^K is determined by t mod 3^{K+L}
(each inverse step consumes one more 3-adic digit), so (a) over all unit
residues t mod 3^{K+L} covers every 3-adic unit target, in particular every
positive integer t prime to 3, whose sources are then positive odd integers.

Arithmetic: exact int64 numpy arrays (all products stay below 2^60) and
Python integers; tools.Checker for the exit protocol. Limits: finite K only;
nothing here proves the clause for any K >= 5.
"""

from __future__ import annotations

import numpy as np

from tools import Checker, evidence_parser


COVERAGE = ((1, 1), (2, 7), (3, 8), (4, 11))
FAILING = ((2, 6), (3, 7), (4, 10))


def reach_tables(K: int, L: int) -> list[int]:
    """Return, for depth 0..L, the minimum over unit targets of the reach count.

    Reach sets are bitsets over Z/3^K built from the source side: at depth 0 a
    unit residue y mod 3^K reaches its own class; a unit y mod 3^{K+i+1}
    reaches the union of what its live children mod 3^{K+i} reach.
    """
    words = (3**K + 63) // 64
    modulus = 3**K
    y = np.arange(modulus, dtype=np.int64)
    unit = (y % 3) != 0
    reach = np.zeros((modulus, words), dtype=np.uint64)
    idx = y[unit]
    reach[idx, idx // 64] = np.left_shift(np.uint64(1), (idx % 64).astype(np.uint64))
    minima = [int(popcount(reach[unit]).min())]
    for _ in range(L):
        child_modulus = modulus
        modulus *= 3
        y = np.arange(modulus, dtype=np.int64)
        unit = (y % 3) != 0
        new = np.zeros((modulus, words), dtype=np.uint64)
        for a in range(1, 7):
            power = pow(2, a, modulus)
            valid = unit & ((power * y) % 3 == 1)
            child = ((power * y[valid] - 1) // 3) % child_modulus
            new[valid] |= reach[child]
        reach = new
        minima.append(int(popcount(reach[unit]).min()))
    return minima


BYTE_WEIGHT = np.array([bin(b).count('1') for b in range(256)], dtype=np.uint16)


def popcount(rows: np.ndarray) -> np.ndarray:
    """Return the number of set bits in each row of a uint64 bitset array."""
    octets = np.ascontiguousarray(rows).view(np.uint8)
    return BYTE_WEIGHT[octets].sum(axis=1, dtype=np.int64)


def growth_run(K: int, s: int, depth: int) -> tuple[bool, int | None]:
    """Run the target-side recursion from the class s; return (identity holds, first full L)."""
    level = K + 1
    current = np.zeros(3**level, dtype=bool)
    current[(3 * s + 1) % 3**level] = True
    identity = True
    first_full = None
    for L in range(1, depth + 1):
        modulus = 3**level
        members = np.nonzero(current)[0].astype(np.int64)
        tilde = np.zeros(modulus, dtype=bool)
        tilde[members] = True
        for k in (1, 2):
            tilde[(pow(4, -k, modulus) * members) % modulus] = True
        nxt = np.zeros(3 * modulus, dtype=bool)
        for a in range(1, 7):
            nxt[(1 + 3 * pow(2, -a, 3 * modulus) * members) % (3 * modulus)] = True
        identity &= int(nxt.sum()) == 2 * int(tilde.sum())
        level += 1
        w = np.arange(3**level, dtype=np.int64)
        alive = ((w % 3) == 1) & ((w % 9) != 1)
        if first_full is None and bool(nxt[alive].all()) and not bool(nxt[~alive].any()):
            first_full = L
        current = nxt
    return identity, first_full


def main() -> int:
    """Run the declared checks and return the exit code."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    kmax = 3 if args.quick else 4
    print('Bounded-letter coverage of unit classes mod 3^K (letters <= 6)')
    for K, L in COVERAGE:
        if K > kmax:
            continue
        minima = reach_tables(K, L)
        units = 2 * 3 ** (K - 1)
        checker.check(f'(a) K={K}: every unit target reaches all {units} unit classes at depth {L}',
                      int(minima[L]) == units, f'minimum {int(minima[L])}')
        for Kf, Lf in FAILING:
            if Kf == K:
                checker.check(f'(b) K={K}: some unit target misses a unit class at depth {Lf}',
                              int(minima[Lf]) < units, f'minimum {int(minima[Lf])}')
    print('Target-side growth identity and coverage depth')
    for K in ((2,) if args.quick else (2, 3)):
        depth = dict(COVERAGE)[K]
        identities, firsts = [], []
        for s in range(3**K):
            if s % 3 == 0:
                continue
            identity, first_full = growth_run(K, s, depth)
            identities.append(identity)
            firsts.append(first_full)
        checker.check(f'(c) K={K}: |C_L| = 2|C u C/4 u C/16| at every step, every unit class', all(identities))
        checker.check(f'(c) K={K}: C_L is full for every class from L={depth} on, and not for some class at L={depth - 1}',
                      None not in firsts and max(firsts) == depth, f'first full depths {sorted(set(map(str, firsts)))}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
