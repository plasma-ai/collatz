"""A deterministic finite-depth control for the proposed maximal supplier.

This map is explicitly different from Collatz. It shares the tested short
cell contraction and has a positive-density set of provably escaping integers.
"""

from __future__ import annotations

from .arithmetic_cells import admissible
from .block_transport import root_floor
from .climbers import require


def altered(n, m):
    if n % 2 == 0:
        return n // 2
    ans = (3 * n + 1) // 2
    if (n + 1) % (1 << m) == 0 and ((n + 1) >> m) % 2:
        ans -= 1 << (m - 1)
    return ans


def finite_checks():
    results = []
    for m in (4, 5, 6):
        for z in range(1, 257):
            n = (1 << m) * z - 1
            image = altered(n, m)
            require(image == (1 << m) * (3 * z // 2) - 1, 'explicit spine')
            require(z == 1 or image > n, 'all z>=2 grow forever')
        count = 0
        H = 1 << 24
        for b in range(1, min(m, 4) + 1):
            for a in range(16, 512, 11):
                for M in (1, 3, 9):
                    if not admissible(a, M, b, H):
                        continue
                    words = set()
                    before = after = 0
                    for j in range(1 << b):
                        n = a + M * j
                        x, y, word = n, n, 0
                        before += root_floor(n, 4)
                        for i in range(b):
                            require(x % 2 == y % 2, 'same first m parity bits')
                            word |= (x & 1) << i
                            x = altered(x, m)
                            y = (3 * y + 1) // 2 if y & 1 else y // 2
                        words.add(word)
                        require(x <= y < H, 'upper virtual path comparison')
                        after += root_floor(x, 4) + 1
                    require(len(words) == 1 << b, 'full parity cell')
                    require(after <= before, 'exact real quarter contraction enclosure')
                    count += 1
        # At the very next depth the code is no longer a bijection.
        words = []
        for n in range(1 << (m + 1)):
            x, word = n, 0
            for i in range(m + 1):
                word |= (x & 1) << i
                x = altered(x, m)
            words.append(word)
        require(len(set(words)) < len(words), 'the exact lost hypothesis')
        values = [(1 << m) * 2 - 1]
        for _ in range(10):
            values.append(altered(values[-1], m))
        results.append(
            dict(
                m=m,
                cells=count,
                prefix_spine=values,
                next_depth_words=len(words),
                next_depth_distinct=len(set(words)),
            )
        )
    return results
