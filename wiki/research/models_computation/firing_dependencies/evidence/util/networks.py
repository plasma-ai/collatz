"""Exact finite cyclic firing constructions used by the local evidence.

No helper treats a proposed stable endpoint as a legal execution.
Exceptions on exhausted guards are failures, including with python -O.
"""

from collections import deque
from fractions import Fraction as F
from itertools import product
from math import prod


def thresholds(a):
    return tuple(1 << a[i - 1] for i in range(len(a)))


def apply_l(q, m, v):
    return tuple(q[i] * v[i] - m * v[i - 1] for i in range(len(q)))


def inverse(q, m, c):
    slope, offset = F(1), F(0)
    for qi, ci in zip(q, c):
        slope, offset = m * slope / qi, (m * offset + ci) / qi
    if slope >= 1:
        raise ValueError("positive-conductor hypothesis fails")
    previous = offset / (1 - slope)
    result = []
    for qi, ci in zip(q, c):
        previous = (m * previous + ci) / qi
        result.append(previous)
    return tuple(result)


def stabilize(initial, q, m, reverse_order=False):
    if prod(q) <= m ** len(q) or any(ci < 0 for ci in initial):
        raise ValueError("invalid forward stabilization input")
    c, u = list(initial), [0] * len(q)
    order = list(range(len(q)))
    if reverse_order:
        order.reverse()
    for _ in range(1000000):
        changed = False
        for i in order:
            n = c[i] // q[i]
            if n:
                changed = True
                c[i] -= n * q[i]
                c[(i + 1) % len(q)] += n * m
                u[i] += n
        if not changed:
            return tuple(c), tuple(u)
    raise RuntimeError("stabilization exhausted its guard")


def reachable(initial, q, m, cap, reverse=False):
    zero = (0,) * len(q)
    seen, todo = {zero}, deque([zero])
    while todo:
        v = todo.popleft()
        delta = apply_l(q, m, v)
        c = tuple(si + li if reverse else si - li for si, li in zip(initial, delta))
        for i in range(len(q)):
            if v[i] >= cap[i]:
                continue
            source, threshold = ((i + 1) % len(q), m) if reverse else (i, q[i])
            if c[source] < threshold:
                continue
            new = list(v)
            new[i] += 1
            new = tuple(new)
            if new not in seen:
                if len(seen) >= 1000000:
                    raise RuntimeError("prefix enumeration exhausted its guard")
                seen.add(new)
                todo.append(new)
    return seen


def script_region(source, q, m, cap=None):
    """Enumerate the balance region with cyclic inequalities, not a full box."""
    bounds = [v.numerator // v.denominator for v in inverse(q, m, source)]
    if cap is not None:
        bounds = [min(a, b) for a, b in zip(bounds, cap)]
    if min(bounds) < 0:
        return set()
    answer = set()

    def visit(prefix):
        i = len(prefix)
        if i == len(q):
            if q[0] * prefix[0] - m * prefix[-1] <= source[0]:
                answer.add(tuple(prefix))
            return
        upper = bounds[i]
        if i:
            upper = min(upper, (source[i] + m * prefix[-1]) // q[i])
        for value in range(upper + 1):
            visit(prefix + [value])

    visit([])
    return answer


def fifo_execution(q, m, k, reverse_order=False, input_first=False, lifo=False):
    """Return every consumed token, preserving present/input/native identities."""
    queues = []
    for i, qi in enumerate(q):
        old = [("P", i, n) for n in range(qi - 1)]
        new = [("U", i, n) for n in range(k)]
        queues.append(deque(new + old if input_first else old + new))
    u, graph, heights, times = [0] * len(q), {}, {}, {}
    for tick in range(1000000):
        enabled = [i for i in range(len(q)) if len(queues[i]) >= q[i]]
        if not enabled:
            return graph, tuple(u), tuple(map(len, queues)), heights, times
        i = enabled[-1] if reverse_order else enabled[0]
        taken = tuple(queues[i].pop() if lifo else queues[i].popleft()
                      for _ in range(q[i]))
        u[i] += 1
        event = (i, u[i])
        graph[event] = taken
        parents = [(token[1], token[2]) for token in taken if token[0] == "E"]
        if u[i] > 1:
            parents.append((i, u[i] - 1))
        heights[event] = 1 + max((heights[parent] for parent in parents), default=0)
        times[event] = tick
        for slot in range(m):
            queues[(i + 1) % len(q)].append(("E", i, u[i], slot))
    raise RuntimeError("FIFO execution exhausted its guard")


def reverse_height(final, q, m, quota):
    queues = [deque(("R", i, n) for n in range(ci)) for i, ci in enumerate(final)]
    counts, heights = [0] * len(q), {}
    for _ in range(sum(quota)):
        enabled = [i for i in range(len(q))
                   if counts[i] < quota[i] and len(queues[(i + 1) % len(q)]) >= m]
        if not enabled:
            raise RuntimeError("reverse quota cannot be completed")
        i = enabled[0]
        taken = [queues[(i + 1) % len(q)].popleft() for _ in range(m)]
        counts[i] += 1
        event = i, counts[i]
        parents = [(t[1], t[2]) for t in taken if t[0] == "E"]
        if counts[i] > 1:
            parents.append((i, counts[i] - 1))
        heights[event] = 1 + max((heights[p] for p in parents), default=0)
        for slot in range(q[i]):
            queues[i].append(("E", i, counts[i], slot))
    if tuple(counts) != tuple(quota):
        raise RuntimeError("reverse quota mismatch")
    return max(heights.values(), default=0)


def native_data(q, m):
    by_state, by_input = {}, {}
    for r in product(range(m), repeat=len(q)):
        c, h = stabilize(r, q, m)
        if c in by_state:
            raise RuntimeError("native cube collision")
        by_state[c] = r, h
        by_input[r] = c, h
    return by_state, by_input


def successor(c, q, m, native, by_input):
    d = tuple(qi - 1 - ci for qi, ci in zip(q, c))
    if d not in native:
        return None
    r, h = native[d]
    other, hp = by_input[tuple(m - 1 - ri for ri in r)]
    return other, tuple(1 + hi + hpi for hi, hpi in zip(h, hp))


def fiber_label(q, m):
    determinant = prod(q) - m ** len(q)
    weights = [1 % determinant]
    for qi in q[:-1]:
        weights.append(qi * pow(m, -1, determinant) * weights[-1] % determinant)
    return determinant, tuple(weights)


def periodic_states(q, m):
    states = list(product(*(range(qi) for qi in q)))
    tau = {c: stabilize(tuple(ci + 1 for ci in c), q, m)[0] for c in states}
    rec, done = set(), set()
    for c in states:
        if c in done:
            continue
        path, positions = [], {}
        while c not in done and c not in positions:
            positions[c] = len(path)
            path.append(c)
            c = tau[c]
        if c in positions:
            rec.update(path[positions[c]:])
        done.update(path)
    return set(states), tau, rec


def colored(q, m, k, upper):
    if k % 2 != 1 or any(qi % 2 for qi in q):
        raise ValueError("two-color input is not even")
    c, v = [(qi + k - 1) // 2 for qi in q], [0] * len(q)
    for _ in range(1000000):
        enabled = [i for i in range(len(q)) if c[i] >= q[i] // 2]
        if not enabled:
            return tuple(c), tuple(v)
        i = enabled[0]
        c[i] -= q[i] // 2
        v[i] += 1
        high = (v[i] % 2 == 1) == upper
        c[(i + 1) % len(q)] += (m + 1) // 2 if high else (m - 1) // 2
    raise RuntimeError("colored stabilization exhausted its guard")


def binary_layout(q, m):
    lengths = [qi.bit_length() - 1 for qi in q]
    if any(2 ** a != qi for a, qi in zip(lengths, q)):
        raise ValueError("threshold is not dyadic")
    offsets = [sum(lengths[:i]) for i in range(len(q))]
    production = [1] * sum(lengths)
    for start, length in zip(offsets, lengths):
        production[start + length - 1] = m
    return lengths, offsets, tuple(production)


def binary_stabilize(initial, production, reverse_order=False):
    chips, counts = list(initial), [0] * len(initial)
    last = [None] * len(initial)
    for tick in range(1000000):
        enabled = [i for i, ci in enumerate(chips) if ci >= 2]
        if not enabled:
            return tuple(chips), tuple(counts), tuple(last)
        i = enabled[-1] if reverse_order else enabled[0]
        chips[i] -= 2
        chips[(i + 1) % len(chips)] += production[i]
        counts[i] += 1
        last[i] = tick
    raise RuntimeError("binary stabilization exhausted its guard")


def decode(bits, lengths, offsets):
    return tuple(sum(bits[start + j] * 2 ** j for j in range(length))
                 for start, length in zip(offsets, lengths))


def count_two(q, m, k, bound):
    total = 0
    for n in range(bound[0] + 1):
        lo = max(0, -(-(q[0] * n - q[0] - k + 1) // m))
        hi = min(bound[1], (q[1] + k - 1 + m * n) // q[1])
        total += max(0, hi - lo + 1)
    return total


def finite_period(values, maximum):
    for period in range(1, maximum + 1):
        out = values
        for _ in range(3):
            out = [out[i + period] - out[i] for i in range(len(out) - period)]
        if len(out) >= 3 * period and not any(out):
            return period
    return None
