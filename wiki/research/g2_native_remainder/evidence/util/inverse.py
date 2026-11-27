"""Exact variable-clock inverse splices of finite actual source prefixes.

Exhaustion at odd budget K uses the proved necessary height bound
current_z * 2**remaining < source_z * 3**remaining.  All preimages stay
positive, every even/odd inverse branch is checked, and every hit is replayed.
"""

from collections import deque

from .native import word_data
from .obligations import require


def splice(endpoint, ceiling, odd_budget, state_cap=250000):
    queue = deque([(endpoint, 0, '')])
    seen = set()
    while queue:
        z, used, word = queue.popleft()
        if (z, used) in seen:
            continue
        seen.add((z, used))
        if len(seen) > state_cap:
            return dict(status='cap', visited=len(seen), odd_budget=odd_budget)
        if 2 <= z < ceiling:
            end, actual, count, _ = word_data(z, len(word))
            require(
                actual == word and end == endpoint and (count == used),
                'actual == word and end == endpoint and (count == used)',
            )
            return dict(
                status='hit',
                visited=len(seen),
                odd_budget=odd_budget,
                source=z,
                word=word,
                odds=used,
                length=len(word),
            )
        rem = odd_budget - used
        if rem == 0:
            continue
        while z * 2**rem < ceiling * 3**rem:
            if z % 3 == 0:
                z1 = 2 * z // 3
                if z1 >= 2:
                    queue.append((z1, used + 1, '1' + word))
            z = 2 * z - 1
            word = '0' + word
    return dict(status='exhausted', visited=len(seen), odd_budget=odd_budget)
