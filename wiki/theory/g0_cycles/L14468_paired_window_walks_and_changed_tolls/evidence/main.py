"""Check exact paired graphs and literal witnesses in L14468.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence/main.py

Both modes use the full integer checks with the standard library and
repository harness. The proof gives the coverage of the split search.
No large-depth census is needed for the two long witnesses.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import defaultdict
from itertools import product

from tools import Checker, evidence_parser

P = (16, 32, 64)
Q = (9, 27, 81)
NATIVE = (0, 1, 5)
CONTROLS = (
    (2, (0, 1, 37), '1001002', 67053),
    (3, (0, 7, 31), '2112122201', 489241937),
    (5, (0, 1, 29), '1120200001120110', 38855154541773),
    (5, (0, 17, 37), '01010011201021000', 8063110160720),
)
Word = tuple[int, ...]


def affine(word: Word, toll: Word = NATIVE) -> tuple[int, int, int]:
    """Return denominator, multiplier and translation."""
    p, q, t = 1, 1, 0
    for j in word:
        t = Q[j] * t + p * toll[j]
        p *= P[j]
        q *= Q[j]
    return p, q, t


def representative(word: Word, toll: Word) -> int:
    """Solve both congruences at the middle of a context."""
    depth = len(word) // 2
    p, q, t = affine(word[:depth], toll)
    u, v, w = affine(word[depth:], toll)
    a = -w * pow(v, -1, u) % u
    return a + u * ((t - p * a) * pow(p * u, -1, q) % q)


def witness(word: Word, depth: int, toll: Word) -> int:
    """Return the initial integer for a simple walk, or zero on failure."""
    contexts = [word[i : i + 2 * depth] for i in range(len(word) - 2 * depth + 1)]
    if len(set(contexts)) != len(contexts):
        return 0
    p, q, t = affine(word, toll)
    start = -t * pow(q, -1, p) % p
    states = [start]
    for j in word:
        value, remainder = divmod(Q[j] * states[-1] + toll[j], P[j])
        if remainder:
            return 0
        states.append(value)
    for i, context in enumerate(contexts):
        if not any(context) or states[depth + i] != representative(context, toll):
            return 0
    return start


def maximum(depth: int, toll: Word) -> int:
    """Enumerate every nonbase vertex and every overlapping edge."""
    reps = {
        word: representative(word, toll)
        for word in product(range(3), repeat=2 * depth)
        if any(word)
    }
    live = set(reps)
    steps = 0
    while live:
        following = set()
        for word in live:
            j = word[depth]
            target = Q[j] * reps[word] + toll[j]
            for k in range(3):
                nxt = (*word[1:], k)
                if nxt in reps and P[j] * reps[nxt] == target:
                    following.add(nxt)
        if following == live:
            return -1
        live = following
        steps += 1
    return steps - 1


def native_length(start: int, depth: int, digits: dict[int, int]) -> int:
    """Check consecutive least representatives, stopping at depth + 1."""
    z = start
    states = [z]
    p = q = 1
    past = []
    future = []
    for i in range(3 * depth + 1):
        j = digits.get(z % 64)
        if j is None:
            break
        z = (Q[j] * z + NATIVE[j]) // P[j]
        states.append(z)
        future.append(j)
        p *= P[j]
        if len(future) > depth:
            head = future.pop(0)
            p //= P[head]
            past.append(head)
            q *= Q[head]
        if len(past) > depth:
            q //= Q[past.pop(0)]
        if len(past) == depth and states[i + 1 - depth] >= p * q:
            break
    else:
        return depth + 1
    return i - 2 * depth


def split(depth: int) -> tuple[int, ...]:
    """Count starts supporting at least three edges through depth + 1."""
    digits = {
        r: j for r in range(64) for j in range(3) if (Q[j] * r + NATIVE[j]) % P[j] == 0
    }
    left = defaultdict(list)
    right = defaultdict(list)
    for word in product(range(3), repeat=depth + 1):
        p, q, t = affine(word)
        a = -t * pow(q, -1, p) % p
        left[q].append((a, p, (q * a + t) // p))
    for word in product(range(3), repeat=depth + 2):
        p, q, t = affine(word)
        right[p].append(-t * pow(q, -1, p) % p)

    counts = [0] * (depth - 1)
    for q, prefixes in left.items():
        for modulus, residues in right.items():
            inv = pow(q, -1, modulus)
            keys = sorted(b * inv % modulus for b in residues)
            width = modulus // 16**3
            for a, p, end in prefixes:
                origin = end * inv % modulus
                lo = bisect_left(keys, origin)
                hi = bisect_left(keys, origin + width)
                offsets = [key - origin for key in keys[lo:hi]]
                if origin + width > modulus:
                    stop = bisect_left(keys, origin + width - modulus)
                    offsets.extend(key + modulus - origin for key in keys[:stop])
                for offset in offsets:
                    start = a + p * offset
                    if start:
                        length = native_length(start, depth, digits)
                        for index in range(3, length + 1):
                            counts[index - 3] += 1
    return tuple(counts)


def main() -> int:
    """Verify the exact counts and the listed examples."""
    evidence_parser('Check paired walk counts and toll changes.').parse_args()
    checker = Checker()
    for depth, toll, word, start in CONTROLS:
        length = len(word) - 2 * depth
        checker.check(
            f'{toll} walk', witness(tuple(map(int, word)), depth, toll) == start
        )
        checker.check(f'{toll} maximum', maximum(depth, toll) == length)
    for depth, word in (
        (3, '01111022'),
        (12, '10022201120121120011222212001210020'),
        (13, '01100011012011121022020102102012121000'),
    ):
        checker.check(
            f'native witness at {depth}',
            witness(tuple(map(int, word)), depth, NATIVE) > 0,
        )
    for depth, expected in (
        (7, (2991, 262, 31, 6, 1, 0)),
        (8, (27562, 2605, 271, 34, 9, 2, 0)),
    ):
        actual = split(depth)
        checker.check(f'native counts at {depth}', actual == expected, str(actual))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
