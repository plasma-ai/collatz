"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

from collections import deque
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def transition(mask, edges):
    out = 0
    for i in range(2):
        if mask >> i & 1:
            for j in range(2):
                if edges >> 2 * i + j & 1:
                    out |= 1 << j
    return out


def subsets(start, edge_pair):
    seen = {start: ''}
    todo = deque([start])
    while todo:
        state = todo.popleft()
        for digit, edges in enumerate(edge_pair):
            nxt = transition(state, edges)
            if nxt not in seen:
                seen[nxt] = seen[state] + str(digit)
                todo.append(nxt)
    return seen


def zero_cover_checks():
    universal_count = 0
    max_prefix = 0
    needing_prefix = None
    for edges in product(range(16), repeat=2):
        is_universal = {s: 0 not in subsets(s, edges) for s in range(4)}
        if not is_universal[3]:
            continue
        universal_count += 1
        found = []
        for i in range(2):
            for s, p in subsets(1 << i, edges).items():
                if is_universal[s]:
                    found.append((len(p), i, p, s))
        require(found, 'found')
        chosen = min(found)
        max_prefix = max(max_prefix, chosen[0])
        if chosen[0]:
            needing_prefix = {
                'edge_masks': edges,
                'vertex': chosen[1],
                'prefix': chosen[2],
                'universal_subset': chosen[3],
            }
    return {
        'graphs_checked': 256,
        'universal_graphs': universal_count,
        'max_shortest_prefix_length': max_prefix,
        'nonempty_prefix_example': needing_prefix,
    }


def return_word_checks():
    rows = []
    for u, v in (('00', '11'), ('0011', '1100')):
        length = len(u)
        base = 2**length
        delta = int(v, 2) - int(u, 2)
        a = 0
        stripped = delta
        while stripped % 3 == 0:
            a += 1
            stripped //= 3
        require(
            (base + int(u, 2) - 1) % 3**a == 0, '(base + int(u, 2) - 1) % 3 ** a == 0'
        )
        padding = next(j for j in range(2 * 3 ** (a - 1)) if (2**j + 1) % 3**a == 0)
        for depth in range(a, 7):
            mod = 3 ** (depth + 1)
            q = 3 ** (depth + 1 - a)
            order = 1
            while pow(base, order, q) != 1:
                order += 1
            loops = max(1, (q - 1) * order)
            baseline = base**loops + int(u, 2) * (base**loops - 1) // (base - 1)
            target = -pow(pow(2, padding, mod), -1, mod) % mod
            require(
                (target - baseline) % 3**a == 0, '(target - baseline) % 3 ** a == 0'
            )
            replacements = (target - baseline) // 3**a * pow(stripped, -1, q) % q
            image = baseline + delta * sum(
                base ** (j * order) for j in range(replacements)
            )
            require(
                image % mod == target and image % 3,
                'image % mod == target and image % 3',
            )
            source = 2**depth * (2**padding * image + 1) // 3**depth - 1
            require(source % 3 == 2, 'source % 3 == 2')
            x = source
            for _ in range(depth):
                require(x % 2 == 1 and x % 3, 'x % 2 == 1 and x % 3')
                x = step(x)
            for _ in range(padding):
                require(x % 2 == 0, 'x % 2 == 0')
                x = step(x)
            require(x == image, 'x == image')
            rows.append(
                {
                    'u': u,
                    'v': v,
                    'v3_difference': a,
                    'odd_depth': depth,
                    'fixed_even_padding': padding,
                    'loops': loops,
                    'replacements': replacements,
                    'source_bits': source.bit_length(),
                    'image_bits': image.bit_length(),
                    'length_gain': image.bit_length() - source.bit_length(),
                }
            )
    return rows


def sparse_value(n):
    word = bin(n)[3:]
    first = word.find('1')
    return Q(len(word), 2) if first < 0 else Q(first, 2) + len(word) - first


def run():
    cover = zero_cover_checks()
    require(
        cover['universal_graphs'] == 147 and cover['max_shortest_prefix_length'] == 1,
        'two-vertex graph census and required nonempty access prefix',
    )
    return_word_checks()
    require(sparse_value(3) < sparse_value(5), 'sparse negative control 3 to 5')
    require(
        all(sparse_value(2**n) == Q(n, 2) for n in range(1, 20)),
        'sparse global lower slope is not maximal slope',
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        run()
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
    ) as error:
        CHECKER.check('well-formed exact inputs', False, str(error))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
