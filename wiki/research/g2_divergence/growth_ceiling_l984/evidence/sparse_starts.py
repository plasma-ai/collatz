"""The least starts of sparse parity words, exactly.

The evidence driver beside this file imports it. It also runs alone, to
recompute a row of the page's table, from the repository root:

    uv run --no-sync python \
        wiki/research/g2_divergence/growth_ceiling_l984/evidence/sparse_starts.py \
        <T> <s> [<s> ...] [--bits f] [--right k] [--parts P]

The map is the shortcut map: x/2 at even x, (3x + 1)/2 at odd x. A word of
length T with even letters exactly at the positions p_0 < ... < p_(s-1) is
followed by one class of starts modulo 2^T. With the offsets u_j = p_j - j,
which are the nondecreasing tuples in [0, T - s], the class is

    n + 1 = - sum_j 2^j (2/3)^(u_j)   (mod 2^T).

For each s the program finds every start n >= 1 that is the least of its
class and is at most 2^f times 2^T / C(T, s), over all C(T, s) words, and
prints the least of them. f is 6 unless --bits is given; it is raised by 4
when no start is found.

Method. The terms are split into the last k = floor(s/2) (or --right k) and
the others. Each term has a key, its 64 highest bits. The key sums of the
last k terms are stored and sorted. The key sums of the others are run
through in pieces. A pair can give a start at most the bound only when its
two key sums add up to a value in a short window below -1 modulo 2^64; the
window is as wide as the key of the bound plus the rounding of s keys. Every
pair in the window is rebuilt with exact integers, kept when its offsets do
not decrease and its start is at most the bound, and replayed for T steps
of the map. So the keys only choose which pairs are examined; no result
rests on them, and no pair that could give a start below the bound is left
out.

--parts P (a power of two) stores the key sums of the last terms one
interval of keys at a time, to hold P times less memory at the price of P
passes.
"""

from __future__ import annotations

import math
import sys
import time

import numpy as np

FULL = (1 << 64) - 1
PIECE = 1 << 22
TAIL = 3


class Terms:
    """The exact terms 2^j (2/3)^u modulo 2^clock, and their keys."""

    def __init__(self, clock: int, count: int) -> None:
        self.clock, self.count, self.span = clock, count, clock - count
        modulus = 1 << clock
        ratio = (2 * pow(3, -1, modulus)) % modulus
        self.exact = []
        for j in range(count):
            value, row = 1 << j, []
            for _ in range(self.span + 1):
                row.append(value)
                value = (value * ratio) % modulus
            self.exact.append(row)
        self.keys = [np.array([self.key(value) for value in row], dtype=np.uint64) for row in self.exact]

    def key(self, value: int) -> int:
        """Return the 64 highest bits of a residue modulo 2^clock."""
        shift = self.clock - 64
        return value >> shift if shift >= 0 else value << -shift


def tail_levels(terms: Terms, first: int, size: int) -> list:
    """Return, for k = 1, ..., size, the key sums of the last k of the terms first, ..., first + size - 1.

    Level k lists the nondecreasing tuples of k offsets in the order of the
    first offset, then of the rest. Its second entry gives, for each v, the
    index of the first tuple whose first offset is at least v.
    """
    span = terms.span
    levels = [(terms.keys[first + size - 1].copy(), np.arange(span + 2, dtype=np.int64))]
    for k in range(1, size):
        row = terms.keys[first + size - 1 - k]
        sums, starts = levels[-1]
        lengths = len(sums) - starts[:span + 1]
        new_starts = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(lengths)))
        new_sums = np.empty(int(new_starts[-1]), dtype=np.uint64)
        for v in range(span + 1):
            new_sums[new_starts[v]:new_starts[v + 1]] = sums[starts[v]:] + row[v]
        levels.append((new_sums, new_starts))
    return levels


class Half:
    """The nondecreasing offset tuples of the terms first, ..., first + size - 1."""

    def __init__(self, terms: Terms, first: int, size: int) -> None:
        self.terms, self.first, self.size = terms, first, size
        self.tail = min(size, TAIL)
        self.head = size - self.tail
        self.levels = tail_levels(terms, first + self.head, self.tail) if size else []
        self.total = math.comb(terms.span + size, size)

    def pieces(self):
        """Yield (head offsets, index of the first tail tuple, key sums) over all tuples."""
        if not self.size:
            yield (), 0, np.zeros(1, dtype=np.uint64)
            return
        yield from self._walk(0, 0, 0, ())

    def _walk(self, depth: int, lower: int, key: int, offsets: tuple):
        if depth == self.head:
            sums, starts = self.levels[-1]
            for at in range(int(starts[lower]), len(sums), PIECE):
                yield offsets, at, sums[at:at + PIECE] + np.uint64(key)
            return
        row = self.terms.keys[self.first + depth]
        for u in range(lower, self.terms.span + 1):
            yield from self._walk(depth + 1, u, (key + int(row[u])) & FULL, offsets + (u,))

    def offsets_of(self, head: tuple, index: int) -> tuple:
        """Return the offsets of the tuple with the given head and tail index."""
        out = list(head)
        for k in range(len(self.levels) - 1, -1, -1):
            starts = self.levels[k][1]
            v = int(np.searchsorted(starts, index, side='right')) - 1
            out.append(v)
            if k:
                index = index - int(starts[v]) + int(self.levels[k - 1][1][v])
        return tuple(out)


def store(right: Half, part: int, parts: int, shift: np.uint64) -> np.ndarray:
    """Return the sorted key sums of the right half whose highest bits are the part."""
    if parts == 1:
        out = np.empty(right.total, dtype=np.uint64)
        at = 0
        for _, _, keys in right.pieces():
            out[at:at + len(keys)] = keys
            at += len(keys)
        if at != right.total:
            raise SystemExit('the count of the stored half is wrong')
    else:
        out = np.concatenate([keys[(keys >> shift) == np.uint64(part)] for _, _, keys in right.pieces()])
    out.sort()
    return out


def replay(start: int, clock: int) -> list[int]:
    """Return the positions of the even letters among the first clock letters of start."""
    out, value = [], start
    for position in range(clock):
        if value % 2 == 0:
            out.append(position)
            value //= 2
        else:
            value = (3 * value + 1) // 2
    return out


def search(clock: int, count: int, bits: int, right_size: int, parts: int):
    """Return (sorted list of (start, positions) with start at most the bound, bound, pairs rebuilt)."""
    terms = Terms(clock, count)
    words = math.comb(clock, count)
    bound = min((1 << clock) - 1, (1 << (clock + bits)) // words)
    left = Half(terms, 0, count - right_size)
    right = Half(terms, count - right_size, right_size)
    slack = count - 1 + ((1 << (64 - clock)) - 1 if clock < 64 else 0)
    width = min(FULL, terms.key(bound) + slack)
    if parts > 1 and width >= (1 << 64) // parts:
        raise SystemExit('the window is wider than a part; use fewer parts')
    shift = np.uint64(64 - (parts.bit_length() - 1))
    window = np.uint64(width)
    zero = np.uint64(0)
    candidates = []
    for part in range(parts):
        stored = store(right, part, parts, shift)
        size = len(stored)
        for head, at, keys in left.pieces():
            goal = ~keys
            under = goal - window
            wrapped = goal < window
            if parts > 1:
                tops = goal >> shift
                lows = under >> shift
                direct = np.nonzero(tops == np.uint64(part))[0]
                spilled = np.nonzero((wrapped | (lows != tops)) & (lows == np.uint64(part)))[0]
                aim = goal[direct]
            else:
                direct = None
                spilled = np.nonzero(wrapped)[0]
                aim = goal
            if size and len(aim):
                # sorted needles keep the binary searches in memory that is already loaded
                ordered = np.sort(aim)
                floor = np.where(ordered < window, zero, ordered - window)
                high = np.searchsorted(stored, ordered, side='right')
                near = stored[np.maximum(high, 1) - 1]
                hits = np.nonzero((high > 0) & (near >= floor))[0]
                seen = set()
                for i in hits:
                    value = int(ordered[i])
                    if value in seen:
                        continue
                    seen.add(value)
                    low = int(np.searchsorted(stored, floor[i], side='left'))
                    keys_here = frozenset(int(key) for key in stored[low:int(high[i])])
                    for position in np.nonzero(aim == ordered[i])[0]:
                        index = int(position) if direct is None else int(direct[position])
                        candidates.append((left.offsets_of(head, at + index), keys_here))
            for i in spilled:
                low = int(np.searchsorted(stored, under[i], side='left'))
                if low < size:
                    candidates.append((left.offsets_of(head, at + int(i)),
                                       frozenset(int(key) for key in stored[low:])))
        del stored
    wanted = np.array(sorted({key for _, keys in candidates for key in keys}), dtype=np.uint64)
    found: dict[int, list] = {}
    if len(wanted):
        for head, at, keys in right.pieces():
            where = np.searchsorted(wanted, keys)
            where[where == len(wanted)] = 0
            for i in np.nonzero(wanted[where] == keys)[0]:
                found.setdefault(int(keys[i]), []).append(right.offsets_of(head, at + int(i)))
    modulus = 1 << clock
    starts = {}
    rebuilt = 0
    for left_offsets, keys in candidates:
        for key in keys:
            for right_offsets in found[key]:
                rebuilt += 1
                if left_offsets and right_offsets and left_offsets[-1] > right_offsets[0]:
                    continue
                offsets = left_offsets + right_offsets
                start = (-1 - sum(terms.exact[j][u] for j, u in enumerate(offsets))) % modulus
                if 1 <= start <= bound:
                    starts[start] = [u + j for j, u in enumerate(offsets)]
    for start, positions in starts.items():
        if replay(start, clock) != positions:
            raise SystemExit(f'the replay of {start} does not give {positions}')
    return sorted(starts.items()), bound, rebuilt


def report(clock: int, count: int, bits: int, right_size: int | None, parts: int) -> None:
    """Print the least start for one pair (T, s) and the counts of starts below the multiples."""
    began = time.time()
    if not 0 <= count < clock:
        raise SystemExit('s must be at least 0 and less than T')
    words = math.comb(clock, count)
    expect = clock - math.log2(words)
    if count == 0:
        print(f'T = {clock}  s = 0  bits = {clock}  positions = []  T - log2 C(T, s) = {expect:.1f}', flush=True)
        return
    stored = count // 2 if right_size is None else right_size
    while True:
        found, bound, rebuilt = search(clock, count, bits, stored, parts)
        if found or bound == (1 << clock) - 1:
            break
        bits += 4
    least, positions = found[0]
    counts = [sum(1 for start, _ in found if start * words <= 1 << (clock + k)) for k in range(bits + 1)]
    # a start that is 2 modulo 3 and whose last letter is odd has the smaller start (2n - 1)/3 before it in a chain
    chains = sum(1 for start, where in found if start % 3 != 2 or clock - 1 in where)
    seconds = time.time() - began
    print(f'T = {clock}  s = {count}  bits = {least.bit_length()}  positions = {positions}'
          f'  T - log2 C(T, s) = {expect:.1f}  log2 of the least start less that = {math.log2(least) - expect:+.2f}'
          f'  pairs rebuilt = {rebuilt}  seconds = {seconds:.0f}', flush=True)
    print(f'   starts at most 2^k 2^T / C(T, s), k = 0..{bits}: {counts}  chains among them: {chains}', flush=True)
    print(f'   least start = {least}', flush=True)


def main() -> None:
    """Print the rows asked for on the command line."""
    arguments = sys.argv[1:]
    options = {'--bits': 6, '--right': None, '--parts': 1}
    values = []
    while arguments:
        argument = arguments.pop(0)
        if argument in options:
            options[argument] = int(arguments.pop(0))
        else:
            values.append(int(argument))
    parts = options['--parts']
    if parts < 1 or parts & (parts - 1):
        raise SystemExit('--parts must be a power of two')
    for count in values[1:]:
        report(values[0], count, options['--bits'], options['--right'], parts)


if __name__ == '__main__':
    main()
