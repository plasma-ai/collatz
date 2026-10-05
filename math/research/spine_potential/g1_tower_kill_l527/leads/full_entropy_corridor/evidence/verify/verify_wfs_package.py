#!/usr/bin/env python3
"""Independent exact verifier for the pinned w_FS package.

No author module is imported.  The zero tail is rebuilt from the prose by an
exact monotone binary search.  On a separate hostile prefix every pd verdict is
computed by a fresh quadratic scan of the entire future score sequence.

Baseline:
    python3 verify_wfs_package.py

Firing input (must exit nonzero at gap domination):
    python3 verify_wfs_package.py --shallow
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import random


SEED = 5_272_061


@dataclass(frozen=True)
class Block:
    q: int
    rank: int
    start: int
    end: int
    d: int
    ones: int
    z: int


def bits(rank: int, q: int) -> tuple[int, ...]:
    return tuple((rank >> (q - 1 - j)) & 1 for j in range(q))


def last_true(predicate) -> int:
    if not predicate(0):
        raise AssertionError("tail inequality false at z=0")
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


def build(qmax: int, *, shallow: bool = False):
    word: list[int] = []
    blocks: list[Block] = []
    ends: dict[int, int] = {}
    n = 0
    power3 = 1
    for q in range(1, qmax + 1):
        d = 2 * q + 2 if shallow else 6 * q + 24
        for rank in range(1 << q):
            u = bits(rank, q)
            a = sum(u)
            start = n
            before_tail_n = n + d + 1 + q
            before_tail_power3 = power3 * pow(3, d + a)
            z = last_true(
                lambda candidate: before_tail_power3.bit_length()
                > before_tail_n + candidate
            )
            word.extend([1] * d)
            word.append(0)
            word.extend(u)
            word.extend([0] * z)
            n = len(word)
            power3 = before_tail_power3
            blocks.append(Block(q, rank, start, n, d, a, z))
            if z < 1 and not shallow:
                raise AssertionError(("tail-positive", q, rank, z))
            # End of one block is the next block start: 1 <= P < 2.
            if power3.bit_length() - 1 != n:
                raise AssertionError(("start-band", q, rank, n, power3.bit_length()))

            # Exact form of z < lambda(d+q): 2^{z+d+q} < 3^{d+q}.
            span = d + q
            if not ((1 << (z + span)) < pow(3, span)):
                raise AssertionError(("tail-bound", q, rank, z, span))
        ends[q] = n
    return tuple(word), tuple(blocks), ends


def depths_scores(word: tuple[int, ...]):
    depth = [0] * len(word)
    run = 0
    for i in range(len(word) - 1, -1, -1):
        run = run + 1 if word[i] else 0
        depth[i] = run
    return depth, [3 * depth[i] - 2 * i for i in range(len(word))]


def gap_and_closed_form(word, blocks):
    depth, score = depths_scores(word)
    minimum_margin = None
    gap_positions = 0
    minima: dict[int, int] = {}
    predicted: set[int] = set()
    for block, nxt in zip(blocks, blocks[1:]):
        g = block.end - (block.start + block.d)
        delta = 5 * block.d + 2 * g - 3 * nxt.d
        if delta <= 0:
            raise AssertionError(("anchor-descent", block.q, block.rank, delta))
        jmax = min(block.d - 1, delta // 5)
        predicted.update(block.start + j for j in range(jmax + 1))
        dep = block.d - jmax
        minima[block.q] = min(minima.get(block.q, 10**9), dep)
        nxt_score = score[nxt.start]
        for t in range(block.start + block.d, block.end):
            margin = nxt_score - score[t]
            minimum_margin = margin if minimum_margin is None else min(minimum_margin, margin)
            gap_positions += 1
            if margin <= 0:
                raise AssertionError(("gap-domination", block.q, block.rank, t, margin))
    for q, dep in minima.items():
        if 25 * dep < 38 * q + 206:
            raise AssertionError(("strong-H1-floor", q, dep))
    return depth, score, predicted, minima, minimum_margin, gap_positions


def quadratic_pd_check():
    # Complete plateaus through q=4, with the last block acting as future.
    word, blocks, _ = build(4)
    depth, score, predicted, minima, margin, gaps = gap_and_closed_form(word, blocks)
    stop = blocks[-1].start
    direct = set()
    for n in range(stop):
        if score[n] == max(score[n:]):
            direct.add(n)
    expected = {n for n in predicted if n < stop}
    if direct != expected:
        raise AssertionError(("quadratic-pd-mismatch", sorted(direct ^ expected)[:20]))
    if any(depth[n] == 0 for n in direct):
        raise AssertionError("zero-depth pd")
    return stop, len(direct), margin, gaps, tuple(sorted(minima.items()))


def factor_and_appearance_check():
    word, blocks, ends = build(10)
    rows = []
    for k in range(1, 11):
        first: dict[tuple[int, ...], int] = {}
        for s in range(len(word) - k + 1):
            f = word[s : s + k]
            if f not in first:
                first[f] = s
        p = len(first)
        r = 1 + max(first.values())
        if p != 1 << k:
            raise AssertionError(("full-language", k, p, 1 << k))
        if r > ends[k]:
            raise AssertionError(("appearance-EK", k, r, ends[k]))
        if r >= (23 * k + 80) * (1 << k):
            raise AssertionError(("appearance-display", k, r))
        rows.append((k, p, r, ends[k]))

    # Exact block-sum attack, including every Q rather than only K sampled
    # above.  This checks the displayed coefficient 23 rather than the coarser
    # 24 used later for the integer-slice corollary.
    for q, e in ends.items():
        if e >= (23 * q + 80) * (1 << q):
            raise AssertionError(("block-sum", q, e, (23 * q + 80) * (1 << q)))
    return len(word), len(blocks), tuple(rows)


def p_height_divergence_check():
    word, blocks, ends = build(7)
    stop = ends[7]
    power3 = 1
    carry = 0
    block_starts = {b.start for b in blocks}
    blocks_seen = 0
    for n in range(stop + 1):
        if power3.bit_length() - 1 < n:
            raise AssertionError(("P-below-one", n))
        if power3 + carry > ((n + 2) ** 6) << (n + 16):
            raise AssertionError(("height-polynomial", n))
        if n in block_starts:
            if power3.bit_length() - 1 != n:
                raise AssertionError(("block-start-band", n))
            blocks_seen += 1
        if n == stop:
            break
        if word[n]:
            carry = 3 * carry + (1 << n)
            power3 *= 3
    # Each block-start 1 contributes strictly more than 1/6 to S.
    if 6 * carry <= blocks_seen * power3:
        raise AssertionError(("S-growth", blocks_seen))
    return stop, blocks_seen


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
        depth = 6 * q + 24
        upper = 2 * (1 + Fraction((24 * q + 80) * (1 << q), 3))
        lower = Fraction((1 << depth) - 1, 1) / upper
        rows.append((q, floor_log2_positive(lower)))
    if not all(a[1] < b[1] for a, b in zip(rows, rows[1:])):
        raise AssertionError(("exclusion-not-rising", rows))
    return tuple(rows)


def frequency_probe():
    # This does not attack full language; it attacks only a possible frequency
    # reading of the prose phrase “factor statistics of any kind”.
    word, _, ends = build(10)
    ones = sum(word[: ends[10]])
    density = Fraction(ones, ends[10])
    return density.numerator, density.denominator, 2 * ones - ends[10]


def seeded_gap_probe():
    rng = random.Random(SEED)
    word, blocks, _ = build(8)
    _, score = depths_scores(word)
    checked = 0
    for _ in range(500):
        i = rng.randrange(len(blocks) - 1)
        b, nxt = blocks[i], blocks[i + 1]
        # Draw from the containing block itself; never break before it.
        t = rng.randrange(b.start + b.d, b.end)
        if score[t] >= score[nxt.start]:
            raise AssertionError(("seeded-gap", i, t))
        checked += 1
    return SEED, checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shallow", action="store_true")
    args = parser.parse_args()
    # The shallow input is supposed to violate the baseline claim and hence
    # must die in one of the exact checks, normally gap-domination.
    if args.shallow:
        word, blocks, _ = build(7, shallow=True)
        gap_and_closed_form(word, blocks)
        raise AssertionError("shallow mutation unexpectedly survived")

    pd_stop, pd_count, margin, gap_count, minima = quadratic_pd_check()
    word_len, block_count, factor_rows = factor_and_appearance_check()
    height_stop, blocks_seen = p_height_divergence_check()
    exclusions = exclusion_rows()
    freq = frequency_probe()
    seed, seeded_checks = seeded_gap_probe()
    print(
        "PASS wfs_package_disjoint "
        f"seed={seed} word_length={word_len} blocks={block_count} "
        f"quadratic_pd_positions={pd_count} pd_horizon={pd_stop} "
        f"min_gap_margin={margin} gap_positions={gap_count} "
        f"seeded_gap_checks={seeded_checks}"
    )
    print(f"PD_MINIMA={minima}")
    print(f"FACTOR_ROWS={factor_rows}")
    print(f"HEIGHT_HORIZON={height_stop} BLOCK_STARTS={blocks_seen}")
    print(f"EXCLUSION_ROWS={exclusions}")
    print(f"ONE_DENSITY_NUM_DEN_AND_BIAS={freq}")
    print("CHECKS=10 FAILURES=0")


if __name__ == "__main__":
    main()
