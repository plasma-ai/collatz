"""The retained slow and de Bruijn fixture definitions used by the comparisons.

These functions reproduce the fixed_seed_content growing-span fixture.
Only finite words are realized by ordinary integers.
"""

from math import isqrt
from guards import require


def local_stage(depths, even_run):
    t = o = e = 0
    for depth in depths:
        e = 3**depth * e + 2 ** (t + depth)
        t += depth + 1
        o += depth
    r = min(depths) + 1
    e = 9**r * e + 2**t * 4 * (9**r - 8**r)
    t += 3 * r
    o += 2 * r
    e += 2**t * (2**even_run - 1)
    t += even_run
    word = ''.join(('1' * d + '0' for d in depths)) + '110' * r + '0' * even_run
    require(
        len(word) == t and word.count('1') == o,
        "growing_span_probe.py:52: len(word) == t and word.count('1') == o",
    )
    return (t, o, e, word)


def de_bruijn(order):
    """Euler tour of the binary overlap graph; verify the returned cycle."""
    if order == 1:
        return [0, 1]
    mask = (1 << order - 1) - 1
    next_edge = [0] * (mask + 1)
    stack = [(0, None)]
    reversed_labels = []
    while stack:
        vertex, label = stack[-1]
        if next_edge[vertex] < 2:
            bit = next_edge[vertex]
            next_edge[vertex] += 1
            stack.append(((vertex << 1 | bit) & mask, bit))
        else:
            stack.pop()
            if label is not None:
                reversed_labels.append(label)
    cycle = list(reversed(reversed_labels))
    require(
        len(cycle) == 2**order, 'growing_span_probe.py:75: len(cycle) == 2 ** order'
    )
    doubled = cycle + cycle
    require(
        len({tuple(doubled[i : i + order]) for i in range(len(cycle))}) == len(cycle),
        'growing_span_probe.py:77: len({tuple(doubled[i:i + order]) for i in range(len(cycle))}) == len(cycle)',
    )
    return cycle


def make_slow(stages, selector='thue_morse'):
    result = []
    orders = {}
    for j in range(stages):
        m = isqrt(j)
        d = 8 + m
        if selector == 'thue_morse':
            bit = j.bit_count() % 2
        else:
            if m not in orders:
                length = 2 * m + 1
                order = max(1, (length - 1).bit_length())
                orders[m] = de_bruijn(order)[:length]
                require(
                    len(
                        {
                            tuple(orders[m][i : i + order])
                            for i in range(max(0, length - order + 1))
                        }
                    )
                    == max(0, length - order + 1),
                    'growing_span_probe.py:94: len({tuple(orders[m][i:i + order]) for i in range(max(0, length - order + 1))}) == max(0, length - order + 1)',
                )
            bit = orders[m][j - m * m]
        offsets = (0, 2, 1, 3) if bit else (0, 1, 2, 3)
        so = 6 * d + 8
        pre = 7 * d + 13
        maximum = (3 ** (so + 1)).bit_length() - 1 - pre - 2
        even = maximum - (maximum - 2) % 6
        result.append(local_stage([d + x for x in offsets], even))
    return result
