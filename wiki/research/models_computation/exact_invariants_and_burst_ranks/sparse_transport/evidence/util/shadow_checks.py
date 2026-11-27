"""Finite later-endpoint padding and integer-shadow checks, including the fractional boundary.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import deque
from util.literal import walk

def minus_walk(n, word):
    for bit in word:
        require(n > 0 and n % 2 == int(bit), 'shadow_checks: n > 0 and n % 2 == int(bit)')
        n = n // 2 if bit == '0' else (3 * n - 1) // 2
    return n

def main():
    count = 0
    branches = []
    boundary = None
    for r in (3, 5, 7, 11):
        for v in (1, 5):
            h = (1 << r) * v - 1
            z = (3 ** (r + 1) * v - 1) // 4
            require(walk(h, '1' * r + '01') == z, "shadow_checks: walk(h, '1' * r + '01') == z")
            for b in range(0, 13, 2):
                p = ((1 << b + 1) * z - 1) // 3
                require(p % 2 and walk(p, '1' + '0' * b) == z, "shadow_checks: p % 2 and walk(p, '1' + '0' * b) == z")
                if b == 0:
                    require(p == (3 ** r * v - 1) // 2, 'shadow_checks: p == (3 ** r * v - 1) // 2')
                    continue
                c = ((1 << b - 1) + 1) // 3
                require(p == (1 << b - 1) * 3 ** r * v - c, 'shadow_checks: p == (1 << b - 1) * 3 ** r * v - c')
                require(minus_walk(c, '1' + '0' * (b - 2)) == 1, "shadow_checks: minus_walk(c, '1' + '0' * (b - 2)) == 1")
                branches.append({'r': r, 'v': v, 'padding': b, 'shadow_endpoint': c, 'dead_multiple_of_three': p % 3 == 0})
                if b == 2:
                    continue
                queue = deque([(p, '')])
                seen = {p}
                while queue:
                    y, word = queue.popleft()
                    a, q = (len(word), word.count('1'))
                    if q <= r:
                        shadow = (1 << a + b - 1) * 3 ** (r - q) * v - y
                        require(shadow > 0 and minus_walk(shadow, word) == c, 'shadow_checks: shadow > 0 and minus_walk(shadow, word) == c')
                        evens = a - q
                        require(4 ** q <= 3 ** q * (1 << evens) * c, 'shadow_checks: 4 ** q <= 3 ** q * (1 << evens) * c')
                        require(shadow <= (1 << evens) * c, 'shadow_checks: shadow <= (1 << evens) * c')
                        require(y >= h, 'shadow_checks: y >= h')
                        count += 1
                    elif q == r + 1 and boundary is None:
                        numerator = (1 << a + b - 1) * v - 3 * y
                        require(numerator % 3 != 0, 'shadow_checks: numerator % 3 != 0')
                        boundary = {'r': r, 'v': v, 'padding': b, 'ancestor': y, 'word': word, 'shadow_numerator': numerator, 'shadow_denominator': 3}
                    if a == 12:
                        continue
                    candidates = [(2 * y, '0')]
                    if y % 3 == 2:
                        candidates.append(((2 * y - 1) // 3, '1'))
                    for source, bit in candidates:
                        if source not in seen:
                            queue.append((source, bit + word))
                            seen.add(source)
    require(boundary is not None, 'shadow_checks: boundary is not None')
    print(json.dumps({'exact_shadow_checks': count, 'padding_cases': len(branches), 'rational_boundary_witness': boundary}, indent=2))
