"""Exact complete signed-score maximum via suffix intervals.

The accompanying evidence page proves coverage of both signs and all
finite comparison intervals. Standard Python only; no file writes.
"""

from __future__ import annotations


def suffix_array(text: bytes, progress: bool = False) -> tuple[list[int], list[int]]:
    """Sort suffixes by exact doubling and compute adjacent common prefixes."""
    size = len(text)
    sa = list(range(size))
    rank = list(text)
    step = 1
    while True:
        base = max(rank) + 2
        sa.sort(
            key=lambda i: (
                base * rank[i] + (rank[i + step] + 1 if i + step < size else 0)
            )
        )
        new = [0] * size
        count = 0
        previous = sa[0]
        for current in sa[1:]:
            if rank[current] != rank[previous] or (
                rank[current + step] if current + step < size else -1
            ) != (rank[previous + step] if previous + step < size else -1):
                count += 1
            new[current] = count
            previous = current
        rank = new
        if progress:
            print('suffix stage', step, 'classes', count + 1, flush=True)
        if count == size - 1:
            break
        step *= 2
    lcp = [0] * size
    length = 0
    for start in range(size):
        place = rank[start]
        if place == 0:
            length = 0
            continue
        other = sa[place - 1]
        while (
            start + length < size
            and other + length < size
            and text[start + length] == text[other + length]
        ):
            length += 1
        lcp[place] = length
        if length:
            length -= 1
    return sa, lcp


def scan(signs: list[int], progress: bool = False) -> tuple[dict[str, int], int]:
    """Maximize the complete rational upper score over both signs and all starts."""
    size = len(signs)
    if size < 2 or any(sign not in (-1, 1) for sign in signs):
        raise ValueError('at least two literal signs are required')
    # Unique separators prevent matches running across either finite boundary.
    text = bytes(
        [int(a == 1) for a in signs] + [2] + [int(a == -1) for a in signs] + [3]
    )
    sa, lcp = suffix_array(text, progress)
    count = len(sa)
    edges = [i for i in range(1, count) if lcp[i]]
    edges.sort(key=lcp.__getitem__, reverse=True)
    parent = list(range(count))
    lengths = [1] * count
    infinity = size + 1
    first = [
        ((s + 1, 0) if s < size else (s - size, 1))
        if s != size and s != count - 1
        else (infinity, 0)
        for s in sa
    ]
    second = [(infinity, 0)] * count
    best = None
    maximum_length = 0

    def root(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for edge in edges:
        left, right = root(edge - 1), root(edge)
        if left == right:
            continue
        if lengths[left] < lengths[right]:
            left, right = right, left
        parent[right] = left
        lengths[left] += lengths[right]
        items = sorted((first[left], second[left], first[right], second[right]))
        first[left] = items[0]
        second[left] = next(
            (item for item in items[1:] if item[0] != items[0][0]), (infinity, 0)
        )
        i, orientation_i = first[left]
        j, orientation_j = second[left]
        if j <= size:
            length = lcp[edge]
            score = 1750 * length - 231 * j
            maximum_length = max(maximum_length, length)
            if best is None or score > best['bound']:
                best = {
                    'bound': score,
                    'i': i,
                    'k': j - i,
                    'R': length,
                    'sigma': 1 if orientation_i == orientation_j else -1,
                }
    if best is None:
        raise ArithmeticError('the nonempty signed comparison domain was lost')
    return best, maximum_length


def brute(signs: list[int]) -> int:
    """Enumerate every pair of starts directly for small calibration words."""
    best = -(10**30)
    size = len(signs)
    for i in range(size):
        for j in range(i + 1, size):
            sigma = signs[i] * signs[j]
            length = 0
            while j + length < size and signs[i + length] == sigma * signs[j + length]:
                length += 1
            best = max(best, 1750 * length - 231 * (j + 1))
    return best
