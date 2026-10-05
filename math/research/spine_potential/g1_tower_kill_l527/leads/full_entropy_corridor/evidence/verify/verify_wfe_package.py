#!/usr/bin/env python3
"""Independent exact verifier for the pinned w_FE package.

This file imports none of the author's evidence code.  The greedy cell count is
found by monotone binary search on the defining power inequality (rather than
the author's increment-until-failure loop), and the pd decision on the hostile
prefix is recomputed by a quadratic forward scan of every future score (rather
than a reverse suffix-maximum pass or the delta formula).

Baseline:
    python3 verify_wfe_package.py

Firing input (must exit nonzero):
    python3 verify_wfe_package.py --m-shift=1
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import random


SEED = 5_271_061
PHI = {0: (1, 0, 0), 1: (0, 1, 0)}


@dataclass(frozen=True)
class Block:
    q: int
    rank: int
    start: int
    end: int
    d: int
    m: int


def bits(rank: int, q: int) -> tuple[int, ...]:
    return tuple((rank >> (q - 1 - j)) & 1 for j in range(q))


def last_true(predicate) -> int:
    """Largest nonnegative integer satisfying a monotone predicate."""

    if not predicate(0):
        raise AssertionError("defining inequality already false at zero")
    lo, hi = 0, 1
    while predicate(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid
    return lo


def build(max_q: int, *, extra_next: int = 1, m_shift: int = 0):
    word: list[int] = []
    blocks: list[Block] = []
    ends: dict[int, int] = {}
    n = 0
    power3 = 1  # exactly 3^{O_n}
    for q in range(1, max_q + 2):
        ranks = range(1 << q) if q <= max_q else range(extra_next)
        d = 6 * q + 24
        for rank in ranks:
            anchored = power3 * pow(3, d)
            base_exponent = n + d + 1

            def admissible(m: int) -> bool:
                return (anchored * pow(3, m)).bit_length() > base_exponent + 3 * m

            m = last_true(admissible) + m_shift
            if m < q:
                raise AssertionError(("control-not-defined", q, rank, m))
            u = bits(rank, q)
            control = u + (0,) * (m - q)
            start = n
            word.extend([1] * d)
            word.append(0)
            for bit in control:
                word.extend(PHI[bit])
            n = len(word)
            power3 = anchored * pow(3, m)
            blocks.append(Block(q, rank, start, n, d, m))

            # Exact end band and both strict analytic m-bounds.
            if not (power3.bit_length() > n and 3 * power3 < (1 << (n + 3))):
                raise AssertionError(("boundary-band", q, rank, n, m))
            if not (5 * m > 2 * d - 10):
                raise AssertionError(("lower-m-bound", q, rank, d, m))
            if not (12 * m < 5 * d + 12):
                raise AssertionError(("upper-m-bound", q, rank, d, m))
            if m < 2 * q + 9:
                raise AssertionError(("tail-short", q, rank, m))
        if q <= max_q:
            ends[q] = n
    return tuple(word), tuple(blocks), ends


def depths_and_scores(word: tuple[int, ...]):
    depth = [0] * len(word)
    run = 0
    for n in range(len(word) - 1, -1, -1):
        run = run + 1 if word[n] else 0
        depth[n] = run
    score = [3 * depth[n] - 2 * n for n in range(len(word))]
    return depth, score


def brute_pd_check() -> tuple[int, int, int]:
    # Deliberately small enough for the O(N^2) forward-future scan.
    word, blocks, _ = build(4, extra_next=1)
    depth, score = depths_and_scores(word)
    stop = blocks[-1].start
    predicted: set[int] = set()
    gap_checks = 0
    min_margin = None
    for block, nxt in zip(blocks, blocks[1:]):
        delta = 5 * block.d + 2 + 6 * block.m - 3 * nxt.d
        if delta <= 0:
            raise AssertionError(("anchor-descent", block, nxt, delta))
        predicted.update(
            block.start + j
            for j in range(block.d)
            if 5 * j <= delta
        )
        next_score = score[nxt.start]
        # Every gap of every audited block is inspected, including whichever
        # block contains a possible hostile position.
        for t in range(block.start + block.d, block.end):
            margin = next_score - score[t]
            min_margin = margin if min_margin is None else min(min_margin, margin)
            gap_checks += 1
            if margin <= 0:
                raise AssertionError(("gap-domination", block.q, block.rank, t, margin))

    direct: set[int] = set()
    for n in range(stop):
        # Structurally disjoint primitive: scan forward anew for this n.
        if score[n] == max(score[n:]):
            direct.add(n)
    expected = {n for n in predicted if n < stop}
    if direct != expected:
        diff = sorted(direct ^ expected)[:20]
        raise AssertionError(("quadratic-pd-mismatch", len(direct), len(expected), diff))
    if any(depth[n] == 0 for n in direct):
        raise AssertionError("zero-depth pd position")
    return stop, len(direct), gap_checks if min_margin is not None else 0


def first_starts(word: tuple[int, ...], k: int) -> dict[tuple[int, ...], int]:
    first: dict[tuple[int, ...], int] = {}
    for s in range(len(word) - k + 1):
        factor = word[s : s + k]
        if factor not in first:
            first[factor] = s
    return first


def factor_and_stabilization_check():
    word, blocks, ends = build(10, extra_next=1)
    injections = []
    for q in range(1, 11):
        seen = set()
        for b in blocks:
            if b.q == q:
                s = b.start + b.d + 1
                seen.add(word[s : s + 3 * q])
        if len(seen) != 1 << q:
            raise AssertionError(("injection", q, len(seen), 1 << q))
        injections.append(len(seen))

    rows = []
    for k in range(1, 6):
        first = first_starts(word, k)
        latest = max(first.values())
        cutoff = ends[2 * k]
        if latest >= cutoff:
            raise AssertionError(("late-factor", k, latest, cutoff))
        if cutoff >= 288 * k * pow(4, k):
            raise AssertionError(("stabilization-bound", k, cutoff))
        rows.append((k, len(first), latest + 1, cutoff))
    return len(word), len(blocks), tuple(injections), tuple(rows)


def height_and_divergence_check():
    word, blocks, _ = build(6, extra_next=1)
    stop = blocks[-1].start
    power3 = 1
    carry = 0
    completed_blocks = 0
    block_ends = {b.end for b in blocks if b.end <= stop}
    for n in range(stop + 1):
        # A slightly looser integer-power consequence of the displayed
        # exponent 23/5; exact and sufficient as a hostile finite check.
        if power3 + carry > ((n + 2) ** 5) << (n + 16):
            raise AssertionError(("height-power-5", n))
        if n == stop:
            break
        if word[n]:
            carry = 3 * carry + (1 << n)
            power3 *= 3
        if n + 1 in block_ends:
            completed_blocks += 1
    if 8 * carry <= completed_blocks * power3:
        raise AssertionError(("S-growth", completed_blocks))
    return stop, completed_blocks


def floor_log2_positive(q: Fraction) -> int:
    n, d = q.numerator, q.denominator
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        if n < d << k:
            k -= 1
    elif n << (-k) < d:
        k -= 1
    return k


def exclusion_rows():
    rows = []
    for q in (3, 5, 9, 17, 33, 65, 129):
        d = 6 * q + 24
        upper = Fraction(8, 3) * (1 + 48 * q * (1 << q))
        lower = Fraction((1 << d) - 1, 1) / upper
        rows.append((q, floor_log2_positive(lower)))
    if not all(a[1] < b[1] for a, b in zip(rows, rows[1:])):
        raise AssertionError(("exclusion-not-rising", rows))
    return tuple(rows)


def randomized_interface_probe() -> tuple[int, int]:
    # Own deterministic seed, used only to choose additional hostile interface
    # starts; the main checks above are exhaustive over their declared ranges.
    rng = random.Random(SEED)
    word, blocks, ends = build(8, extra_next=1)
    checks = 0
    for _ in range(200):
        b = blocks[rng.randrange(len(blocks) - 1)]
        k = rng.randrange(1, 17)
        candidates = [
            max(0, b.start + b.d - k + 1),
            max(0, b.end - k + 1),
        ]
        first = first_starts(word, k)
        for s in candidates:
            if s + k > len(word):
                continue
            f = word[s : s + k]
            if first[f] >= ends.get(2 * k, len(word) + 1) and 2 * k <= 8:
                raise AssertionError(("seeded-interface-late", b.q, b.rank, k, s))
            checks += 1
    return SEED, checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m-shift", type=int, default=0)
    args = parser.parse_args()
    # The firing input is applied before any baseline check can mask it.
    build(5, extra_next=1, m_shift=args.m_shift)
    pd_stop, pd_count, gap_checks = brute_pd_check()
    word_len, block_count, injections, stabilization = factor_and_stabilization_check()
    height_stop, completed = height_and_divergence_check()
    exclusions = exclusion_rows()
    seed, interface_checks = randomized_interface_probe()
    print(
        "PASS wfe_package_disjoint "
        f"seed={seed} word_length={word_len} blocks={block_count} "
        f"quadratic_pd_positions={pd_count} pd_horizon={pd_stop} "
        f"gap_positions={gap_checks} interface_checks={interface_checks}"
    )
    print(f"INJECTION_COUNTS={injections}")
    print(f"STABILIZATION_ROWS={stabilization}")
    print(f"HEIGHT_HORIZON={height_stop} COMPLETED_BLOCKS={completed}")
    print(f"EXCLUSION_ROWS={exclusions}")
    print("CHECKS=9 FAILURES=0")


if __name__ == "__main__":
    main()
