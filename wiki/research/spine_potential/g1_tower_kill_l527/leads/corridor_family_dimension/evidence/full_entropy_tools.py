#!/usr/bin/env python3
"""Exact tools for the full-entropy balanced-corridor candidate.

No floating-point value decides a check.  Binary words are byte strings whose
letters are the integers 0 and 1.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable


CELL = {0: b"\x01\x00\x00", 1: b"\x00\x01\x00"}
L3_LO = Fraction(84, 53)
L3_HI = Fraction(485, 306)


@dataclass(frozen=True)
class Block:
    q: int
    rank: int
    start: int
    end: int
    depth: int
    cells: int
    control: tuple[int, ...]
    ones_before: int


@dataclass(frozen=True)
class CorridorPrefix:
    word: bytes
    blocks: tuple[Block, ...]
    plateau_end: dict[int, int]


def rank_word(rank: int, width: int) -> tuple[int, ...]:
    return tuple((rank >> (width - 1 - j)) & 1 for j in range(width))


def append_block(
    letters: bytearray,
    blocks: list[Block],
    *,
    q: int,
    rank: int,
    pow3_ones: int,
    n: int,
    ones: int,
) -> tuple[int, int, int]:
    """Append one block and return (3^new_ones, new_n, new_ones).

    The comparison y >= 2^e is exactly y.bit_length() > e, so the greedy
    cell count uses integer arithmetic without ever materializing 2^e.
    """

    d = 6 * q + 24
    y = pow3_ones * pow(3, d)
    e = n + d + 1
    if y.bit_length() <= e:
        raise AssertionError(("m=0 inadmissible", q, rank, d, y.bit_length(), e))
    m = 0
    while True:
        y_next = y * 3
        e_next = e + 3
        if y_next.bit_length() > e_next:
            y, e = y_next, e_next
            m += 1
        else:
            break

    # Exact maximality and the analytic cell-count band.
    if y.bit_length() <= e:
        raise AssertionError(("boundary below one", q, rank, m))
    if (y * 3).bit_length() > e + 3:
        raise AssertionError(("greedy count not maximal", q, rank, m))
    if not (5 * m > 2 * d - 10):
        raise AssertionError(("lower m bound", q, rank, d, m))
    if not (12 * m < 5 * d + 12):
        raise AssertionError(("upper m bound", q, rank, d, m))
    if m < 2 * q + 9:
        raise AssertionError(("control tail too short", q, rank, m))

    u = rank_word(rank, q)
    controls = u + (0,) * (m - q)
    start = n
    letters.extend(b"\x01" * d)
    letters.append(0)
    for bit in controls:
        letters.extend(CELL[bit])
    end = len(letters)
    if end != e:
        raise AssertionError(("length/exponent mismatch", end, e))

    blocks.append(
        Block(
            q=q,
            rank=rank,
            start=start,
            end=end,
            depth=d,
            cells=m,
            control=controls,
            ones_before=ones,
        )
    )
    new_ones = ones + d + m
    # y is exactly 3^new_ones.
    if y != pow3_ones * pow(3, d + m):
        raise AssertionError("power-of-three state mismatch")
    # 1 <= P < 8/3 at the new boundary, in exact integer form.
    if y.bit_length() <= end:
        raise AssertionError(("boundary P<1", q, rank))
    if 3 * y >= (1 << (end + 3)):
        raise AssertionError(("boundary P>=8/3", q, rank))
    return y, end, new_ones


def generate_corridor(max_q: int, extra_next_blocks: int = 1) -> CorridorPrefix:
    """Generate complete plateaus 1..max_q and a few blocks of max_q+1."""

    if max_q < 1:
        raise ValueError("max_q must be positive")
    letters = bytearray()
    blocks: list[Block] = []
    plateau_end: dict[int, int] = {}
    pow3_ones = 1
    n = 0
    ones = 0
    for q in range(1, max_q + 1):
        for rank in range(1 << q):
            pow3_ones, n, ones = append_block(
                letters,
                blocks,
                q=q,
                rank=rank,
                pow3_ones=pow3_ones,
                n=n,
                ones=ones,
            )
        plateau_end[q] = n
    for rank in range(extra_next_blocks):
        pow3_ones, n, ones = append_block(
            letters,
            blocks,
            q=max_q + 1,
            rank=rank,
            pow3_ones=pow3_ones,
            n=n,
            ones=ones,
        )
    return CorridorPrefix(bytes(letters), tuple(blocks), plateau_end)


def run_depths(word: bytes) -> list[int]:
    depths = [0] * len(word)
    run = 0
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            run += 1
        else:
            run = 0
        depths[i] = run
    return depths


def predicted_pd(prefix: CorridorPrefix) -> tuple[bytearray, list[int]]:
    """Prediction from the anchor-drop formula, excluding the last block."""

    pred = bytearray(len(prefix.word))
    minimum_depths: list[int] = []
    for block, nxt in zip(prefix.blocks, prefix.blocks[1:]):
        d, dp, m = block.depth, nxt.depth, block.cells
        delta = 5 * d + 2 + 6 * m - 3 * dp
        if delta <= 0:
            raise AssertionError(("anchor scores not decreasing", block, nxt, delta))
        jmax = min(d - 1, delta // 5)
        for j in range(jmax + 1):
            pred[block.start + j] = 1
        minimum_depths.append(d - jmax)
    return pred, minimum_depths


def direct_pd_audit(prefix: CorridorPrefix) -> dict[str, object]:
    """Direct finite D3 audit against the analytic prediction.

    The last block is only a future witness; positions before its start are
    audited.  The proof that still-later blocks cannot change these verdicts is
    the strict anchor-score descent plus the gap domination inequality.
    """

    depths = run_depths(prefix.word)
    pred, minimum_depths = predicted_pd(prefix)
    audit_stop = prefix.blocks[-1].start
    suffix_max = -(10**30)
    suffix_scores = [0] * len(prefix.word)
    mismatches: list[tuple[int, int, int, int]] = []
    direct_pd_count = 0
    anchor_checks = 0
    for n in range(len(prefix.word) - 1, -1, -1):
        score = 3 * depths[n] - 2 * n
        if score > suffix_max:
            suffix_max = score
        suffix_scores[n] = suffix_max
        if n < audit_stop:
            direct = int(score >= suffix_max)
            if direct:
                direct_pd_count += 1
            if direct != pred[n] and len(mismatches) < 20:
                mismatches.append((n, direct, int(pred[n]), depths[n]))
    for block in prefix.blocks[:-1]:
        n = block.start
        best = 2 * n + suffix_scores[n]
        if best != 3 * block.depth:
            raise AssertionError(("anchor D3 failure", block.q, block.rank, best, 3 * block.depth))
        anchor_checks += 1
    if mismatches:
        raise AssertionError(("pd prediction mismatch", mismatches))
    return {
        "audited_positions": audit_stop,
        "direct_pd_count": direct_pd_count,
        "anchor_D3_checks": anchor_checks,
        "minimum_predicted_pd_depth": min(minimum_depths),
        "last_predicted_pd_depth": minimum_depths[-1],
        "mismatches": 0,
    }


def factor_first_occurrences(
    word: bytes, k: int, *, start_limit: int | None = None
) -> dict[int, int]:
    if k < 1:
        raise ValueError("k must be positive")
    if start_limit is None:
        start_limit = len(word) - k + 1
    start_limit = min(start_limit, len(word) - k + 1)
    if start_limit <= 0:
        return {}
    mask = (1 << k) - 1
    value = 0
    for bit in word[:k]:
        value = (value << 1) | bit
    first: dict[int, int] = {value: 0}
    for start in range(1, start_limit):
        value = ((value << 1) & mask) | word[start + k - 1]
        first.setdefault(value, start)
    return first


def max_excess_at_slope(word: bytes, stop: int, slope: Fraction) -> Fraction:
    """Maximum a*slope-b over all windows in word[:stop]."""

    stop = min(stop, len(word))
    ones = 0
    min_score = Fraction(0)
    best = Fraction(0)
    for j, bit in enumerate(word[:stop], start=1):
        ones += bit
        score = ones * slope - j
        cand = score - min_score
        if cand > best:
            best = cand
        if score < min_score:
            min_score = score
    return best


def ceil_log2_positive(n: int) -> int:
    if n < 1:
        raise ValueError("positive integer required")
    return (n - 1).bit_length()


def log_height_interval(word: bytes, stop: int) -> tuple[Fraction, Fraction]:
    """Certified interval for log2 H*(stop), via THEOREM D'.

    L261's exact enclosure 84/53 < log2(3) < 485/306 is used.  The lower
    endpoint is max(0,E_lo-1); the upper is E_hi+ceil(log2(1+O_stop)).
    """

    stop = min(stop, len(word))
    e_lo = max_excess_at_slope(word, stop, L3_LO)
    e_hi = max_excess_at_slope(word, stop, L3_HI)
    ones = sum(word[:stop])
    lower = max(Fraction(0), e_lo - 1)
    upper = e_hi + ceil_log2_positive(1 + ones)
    return lower, upper


def frac_text(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def de_bruijn_cycle(order: int) -> tuple[int, ...]:
    """Canonical binary de Bruijn cycle (FKM algorithm)."""

    if order < 1:
        raise ValueError("order must be positive")
    a = [0] * (2 * order + 1)
    sequence: list[int] = []

    def db(t: int, p: int) -> None:
        if t > order:
            if order % p == 0:
                sequence.extend(a[1 : p + 1])
            return
        a[t] = a[t - p]
        db(t + 1, p)
        for value in range(a[t - p] + 1, 2):
            a[t] = value
            db(t + 1, t)

    db(1, 1)
    if len(sequence) != 1 << order:
        raise AssertionError("de Bruijn construction length")
    return tuple(sequence)


def plateau_control(k: int, delay: int | None = None) -> tuple[bytes, list[tuple[int, int]]]:
    """Finite prefix of the regenerated presentation-delay plateau control.

    It begins with (10)^delay, then a linear de Bruijn word of order k, then
    fifty blocks 1^d 0 with d increasing.  The latter are the H1 skeleton.
    """

    if delay is None:
        delay = k * (1 << k)
    cycle = bytes(de_bruijn_cycle(k))
    rich = cycle + cycle[: k - 1]
    letters = bytearray(b"\x01\x00" * delay + rich)
    anchors: list[tuple[int, int]] = []
    d = max(8, k + 8)
    for _ in range(50):
        anchors.append((len(letters), d))
        letters.extend(b"\x01" * d)
        letters.append(0)
        d += 1
    return bytes(letters), anchors


def plateau_pd_audit(word: bytes, anchors: list[tuple[int, int]]) -> dict[str, int]:
    depths = run_depths(word)
    suffix_max = [0] * len(word)
    current = -(10**30)
    for n in range(len(word) - 1, -1, -1):
        current = max(current, 3 * depths[n] - 2 * n)
        suffix_max[n] = current
    checks = 0
    min_depth = 10**9
    for (start, d), (next_start, dp) in zip(anchors, anchors[1:]):
        delta = 5 * d + 2 - 3 * dp
        jmax = delta // 5
        if jmax < 0:
            raise AssertionError(("control anchor not pd", start, d, dp))
        for j in range(d):
            direct = 3 * depths[start + j] - 2 * (start + j) >= suffix_max[start + j]
            predicted = j <= jmax
            if direct != predicted:
                raise AssertionError(("control pd mismatch", start, d, j))
        min_depth = min(min_depth, d - jmax)
        checks += 1
    return {"anchor_blocks": checks, "minimum_pd_depth": min_depth}
