"""Finite signed-row extension by prefix filtering, with explicit input delay."""
from collections import deque

from util.cycles import require, valuation


def canonical(pairs):
    return tuple(sorted(set(pairs)))


def transition(state, bit):
    first, pairs = state
    selected = [(x, y) for x, y in pairs if x & 1 == bit]
    if not selected:
        return int(first), (False, ())
    bits = {y & 1 for _, y in selected}
    require(len(bits) == 1, "incompatible output prefix")
    return bits.pop(), (False, canonical((x >> 1, y >> 1) for x, y in selected))


def compile_rows(records):
    require(len({x for x, _ in records}) == len(records), "repeated input row")
    require(all(x % 2 and y % 2 and (x < 0 or y > 0) for x, y in records),
            "invalid signed row")
    delay = max([0] + [valuation(x - u) - valuation(y - v)
                      for i, (x, y) in enumerate(records)
                      for u, v in records[:i] if y != v])
    roots = {}
    for x, y in records:
        roots.setdefault(x % 2**delay, []).append((x >> delay, y))
    roots = {r: (True, canonical(pairs)) for r, pairs in roots.items()}
    states = set(roots.values()) | {(True, ())}
    todo = deque(states)
    while todo:
        state = todo.popleft()
        for bit in (0, 1):
            _, target = transition(state, bit)
            if target not in states:
                states.add(target)
                todo.append(target)
    return delay, roots, states


def evaluate(x, delay, roots):
    """Read the entire eventual signed zero/one input tail, not a bit cutoff."""
    state = roots.get(x % 2**delay, (True, ()))
    x >>= delay
    out, j, seen = 0, 0, {}
    while (state, x) not in seen:
        seen[state, x] = (j, out)
        bit, state = transition(state, x & 1)
        out |= bit << j
        j += 1
        x >>= 1
    start, prefix = seen[state, x]
    period = j - start
    block = (out - prefix) >> start
    require(block in (0, 2**period - 1), "output is not an integer")
    return out if block == 0 else prefix - 2**start
