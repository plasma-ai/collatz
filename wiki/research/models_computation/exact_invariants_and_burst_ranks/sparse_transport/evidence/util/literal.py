"""Literal shortcut words and complete bounded-word inverse searches.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

from collections import deque

def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def walk(n, word):
    for bit in word:
        require(n % 2 == int(bit), 'literal: n % 2 == int(bit)')
        n = step(n)
    return n

def first_ancestor(m, bound, cap, stats, node_cap=None):
    if m < bound:
        return (m, '')
    powers2 = [1 << i for i in range(cap + 1)]
    powers3 = [3 ** i for i in range(cap + 1)]
    queue = deque([(m, '')])
    seen = {m}
    while queue:
        n, word = queue.popleft()
        stats['visited'] += 1
        if node_cap is not None and stats['visited'] > node_cap:
            raise RuntimeError('explicit search node cap exceeded')
        remaining = cap - len(word)
        if not remaining:
            continue
        if (n + 1) * powers2[remaining] >= (bound + 1) * powers3[remaining]:
            stats['pruned'] += 1
            continue
        pred = [(2 * n, '0')]
        if n % 3 == 2:
            pred.insert(0, ((2 * n - 1) // 3, '1'))
        for p, letter in pred:
            nextword = letter + word
            if 0 < p < bound:
                require(walk(p, nextword) == m, 'literal: walk(p, nextword) == m')
                return (p, nextword)
            if p not in seen:
                queue.append((p, nextword))
                seen.add(p)
    return None
