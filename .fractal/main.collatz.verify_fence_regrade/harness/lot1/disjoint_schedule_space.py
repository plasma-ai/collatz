#!/usr/bin/env python3
"""Disjoint finite-state attack on the schedule-family theorem.

This leg imports no author evidence.  Instead of sampling the five logarithmic
parameter rays used by ``family_certificate.py``, it exhausts every
nondecreasing five-block prefix with depths in {21,...,25}, appends a fixed
eventual-unit-step tail, constructs each greedy word with integer power tests,
and then reads the schedule *backwards* from maximal runs.  It also enumerates
the complete factor sets of each finite word and compares them with the claimed
uniform quadratic ceiling.

The computation is a bounded falsification search, not a proof of the infinite
theorem.  ``--mutate-head`` flips the first word bit and must fail at reverse
schedule recovery; it is the named red input for this leg.
"""

from __future__ import annotations

import argparse
import itertools


DEPTHS = tuple(range(21, 26))
PREFIX_BLOCKS = 5
TAIL_OFFSETS = (0, 0, 1, 1, 1)
MAX_K = 32


def greedy_m(length: int, ones: int, depth: int) -> int:
    """Largest m by a monotone exact integer scan."""
    m = 0
    while 3 ** (ones + depth + m + 1) >= 2 ** (
        length + depth + 1 + 3 * (m + 1)
    ):
        m += 1
    assert 3 ** (ones + depth + m) >= 2 ** (length + depth + 1 + 3 * m)
    assert 3 ** (ones + depth + m + 1) < 2 ** (
        length + depth + 1 + 3 * (m + 1)
    )
    return m


def build(depths: tuple[int, ...]) -> tuple[str, tuple[int, ...]]:
    length = ones = 0
    parts: list[str] = []
    ms: list[int] = []
    for depth in depths:
        # Boundary band before the block.
        assert 3**ones >= 2**length
        assert 3 ** (ones + 1) < 2 ** (length + 3)
        m = greedy_m(length, ones, depth)
        block = "1" * depth + "0" + "100" * m
        # P >= 1 at every position, checked without logarithms.
        n, o = length, ones
        for bit in block:
            assert 3**o >= 2**n
            n += 1
            o += bit == "1"
        parts.append(block)
        ms.append(m)
        length, ones = n, o
    assert 3**ones >= 2**length
    assert 3 ** (ones + 1) < 2 ** (length + 3)
    return "".join(parts), tuple(ms)


def recover_long_runs(word: str) -> tuple[int, ...]:
    runs: list[int] = []
    i = 0
    while i < len(word):
        if word[i] == "0":
            i += 1
            continue
        j = i + 1
        while j < len(word) and word[j] == "1":
            j += 1
        if j - i >= 2:
            runs.append(j - i)
        i = j
    return tuple(runs)


def scores(word: str) -> list[int]:
    run = [0] * len(word)
    r = 0
    for k in range(len(word) - 1, -1, -1):
        r = r + 1 if word[k] == "1" else 0
        run[k] = r
    return [3 * run[k] - 2 * k for k in range(len(word))]


def block_starts(depths: tuple[int, ...], ms: tuple[int, ...]) -> list[int]:
    starts: list[int] = []
    n = 0
    for d, m in zip(depths, ms):
        starts.append(n)
        n += d + 1 + 3 * m
    return starts


def check_tail_pd(word: str, depths: tuple[int, ...], ms: tuple[int, ...]) -> int:
    """Compare the displayed pd formula with literal finite suffix maxima."""
    starts = block_starts(depths, ms)
    A = scores(word)
    suffix = [-(10**30)] * (len(word) + 1)
    for k in range(len(word) - 1, -1, -1):
        suffix[k] = max(A[k], suffix[k + 1])

    # Our appended tail has increments 0/1.  Its anchors decrease, and every
    # still-later extension by 0/1 would keep decreasing, so finite suffix
    # maxima are the relevant infinite ones except at the last block.
    tail0 = PREFIX_BLOCKS
    checked = 0
    for i in range(tail0, len(depths) - 1):
        d, dn, m, s = depths[i], depths[i + 1], ms[i], starts[i]
        assert dn - d in (0, 1)
        q = 5 * d - 3 * dn + 6 * m + 2
        h = 3 * dn - 6 * m - 2
        direct_pd_depths: list[int] = []
        for j in range(d):
            direct = A[s + j] == suffix[s + j]
            formula = 5 * j <= q
            assert direct == formula
            if direct:
                direct_pd_depths.append(d - j)
            checked += 1
        assert min(direct_pd_depths) == (h + 4) // 5
        gap_start = s + d
        gap_end = starts[i + 1]
        for k in range(gap_start, gap_end):
            if word[k] == "1":
                assert A[k] < suffix[k + 1]
                checked += 1
    return checked


def factors(word: str, k: int) -> set[str]:
    return {word[i : i + k] for i in range(len(word) - k + 1)}


def prefixes() -> list[tuple[int, ...]]:
    return list(itertools.combinations_with_replacement(DEPTHS, PREFIX_BLOCKS))


def run(mutate_head: bool) -> None:
    cases = prefixes()
    seen_words: dict[str, tuple[int, ...]] = {}
    total_pd = 0
    factor_checks = 0
    max_count = (-1, (), -1)
    for case_no, prefix in enumerate(cases):
        d = prefix[-1]
        tail = tuple(d + x for x in TAIL_OFFSETS)
        depths = prefix + tail
        word, ms = build(depths)
        if mutate_head and case_no == 0:
            word = "0" + word[1:]
        recovered = recover_long_runs(word)
        assert recovered == depths, (prefix, recovered, depths)
        assert word not in seen_words, (prefix, seen_words[word])
        seen_words[word] = prefix
        total_pd += check_tail_pd(word, depths, ms)
        for k in range(1, MAX_K + 1):
            count = len(factors(word, k))
            assert count <= 256 * (k + 1) ** 2
            factor_checks += 1
            max_count = max(max_count, (count, prefix, k))

    # The page's symbolic final comparison is independently checked from its
    # coefficient polynomial, including the smallest K rather than a grid.
    assert 223 * 1 * 1 + 219 * 1 - 377 == 65
    for k in range(1, MAX_K + 1):
        assert 33 * k * k + 293 * k + 633 <= 256 * (k + 1) ** 2
    print(f"SCHEDULE_PREFIXES={len(cases)}")
    print(f"DISTINCT_REVERSE_RECOVERED_WORDS={len(seen_words)}")
    print(f"TAIL_PD_INTEGER_COMPARISONS={total_pd}")
    print(f"EXACT_FACTOR_SET_CHECKS={factor_checks}")
    print(f"MAX_FINITE_FACTOR_COUNT={max_count[0]} AT_PREFIX={max_count[1]} K={max_count[2]}")
    print("SYMBOLIC_BOUND_DIFFERENCE_AT_K1=65; FORWARD_DIFFERENCE=446K+442>0")
    print("OVERALL=PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-head", action="store_true")
    args = parser.parse_args()
    try:
        run(args.mutate_head)
    except AssertionError as exc:
        print(f"OVERALL=FAIL {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

