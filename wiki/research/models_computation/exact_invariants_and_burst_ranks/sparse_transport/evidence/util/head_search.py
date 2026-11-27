"""Lazy exact odd-ancestor search with explicit height and node bounds.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import heapq
from util.literal import walk

def search(root, h, factor=256, budget=100000, root_scale=False):
    heap = []
    parents = {root: None}
    visited = 0
    ceiling = factor * (max(root, h) if root_scale else h)

    def children(n, peak):
        if n % 3 == 0:
            return
        e = 1 if n % 3 == 2 else 2
        p = ((1 << e) * n - 1) // 3
        if p <= ceiling:
            heapq.heappush(heap, (max(peak, p), p, n, e, peak))
    children(root, root)
    while heap and visited < budget:
        peak, p, n, e, parent_peak = heapq.heappop(heap)
        sibling = 4 * p + 1
        if sibling <= ceiling:
            heapq.heappush(heap, (max(parent_peak, sibling), sibling, n, e + 2, parent_peak))
        if p in parents:
            continue
        require(((1 << e) * n - 1) % 3 == 0 and p % 2, 'head_search: ((1 << e) * n - 1) % 3 == 0 and p % 2')
        visited += 1
        parents[p] = (n, e)
        if p < h:
            word, z = ('', p)
            while z != root:
                next_z, power = parents[z]
                word += '1' + '0' * (power - 1)
                z = next_z
            require(walk(p, word) == root, 'head_search: walk(p, word) == root')
            return {'found': True, 'partner': p, 'word': word, 'word_length': len(word), 'visited': visited, 'odd_peak': peak, 'complete_for_height_bound': False, 'frontier_remaining': len(heap)}
        children(p, peak)
    return {'found': False, 'visited': visited, 'complete_for_height_bound': not heap, 'frontier_remaining': len(heap)}
