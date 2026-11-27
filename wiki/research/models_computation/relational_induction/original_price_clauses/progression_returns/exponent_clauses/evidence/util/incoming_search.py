"""Exact finite checks; infinite scope is supplied by the owning proof."""

import heapq
from .common import require


def search(root, price, cap_ratio=16, odd_limit=80, node_limit=200000):
    pq = [(root, 0, '')]
    seen = {root}
    count = 0
    best = root
    bestw = ''
    cap = cap_ratio * root
    while pq and count < node_limit:
        x, j, w = heapq.heappop(pq)
        count += 1
        if x < best:
            best, bestw = (x, w)
        if 0 < x < price:
            return {
                'found': True,
                'head': str(x),
                'word': w,
                'visited': count,
                'best_ratio_num': str(best),
                'root': str(root),
            }
        if j >= odd_limit or x % 3 == 0:
            continue
        e = 0 if x % 3 == 2 else 1
        while True:
            p = ((x << e + 1) - 1) // 3
            if p > cap:
                break
            require((x << e + 1) - 1 == 3 * p, '(x << e + 1) - 1 == 3 * p')
            if p not in seen:
                seen.add(p)
                heapq.heappush(pq, (p, j + 1, 'O' + 'E' * e + w))
            e += 2
    return {
        'found': False,
        'visited': count,
        'queued': len(pq),
        'best': str(best),
        'best_word': bestw,
        'root': str(root),
        'best_to_root': best / root,
        'cap_ratio': cap_ratio,
        'odd_limit': odd_limit,
        'node_limit': node_limit,
    }


def run():
    N = 527
    c = 35
    price = (512 * 2**N - 1024 - 3 * c) // 729
    rows = []
    for K in [527, 541, 543, 551, 559]:
        root = 2**K - 1
        r = search(root, price, cap_ratio=16384, odd_limit=128)
        r.update({'K': K, 'phase': 0})
        rows.append(r)
    return rows
