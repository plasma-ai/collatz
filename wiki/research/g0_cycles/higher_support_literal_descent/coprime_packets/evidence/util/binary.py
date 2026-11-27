"""The exact finite binary bridge domains; no inference to all charts."""

from collections import defaultdict, deque
from itertools import combinations, product

from arithmetic import Q, T, compose, core6, decode, lines, need


def dominated(source, target, bound):
    """Every target line is below the source maximum for every x>bound."""
    bound = Q(bound)
    cuts = {bound}
    for p, q in combinations(source, 2):
        if p[0] != q[0]:
            x = (q[1]-p[1])/(p[0]-q[0])
            if x > bound:
                cuts.add(x)
    for a, b in target:
        top = max(u for u, _ in source)
        if top < a or (top == a and max(v for u, v in source if u == a) <= b):
            return False
        for x in cuts:
            height = max(u*x+v for u, v in source)
            gap = height-a*x-b
            if gap < 0 or (x > bound and gap == 0):
                return False
            if x == bound and gap == 0:
                derivative = max(u for u, v in source if u*x+v == height)-a
                if derivative <= 0:
                    return False
    return True


def bridge(word, start, end, dk, da):
    k, a = len(word)+dk, sum(word)+da
    if k < 0 or a < k:
        return None
    source_map = lines(word)[-1]
    carry = 2**a*(end[0]*source_map[1]+end[1]) - 3**k*start[1]
    target, _ = decode(carry, k, a)
    if target is not None:
        need(compose(end, source_map) == compose(lines(target)[-1], start),
             'full bridge identity')
    return target


def binary_graph(data):
    states = [(1, -2, T)]
    for h in range(-5, 4):
        for j in range(-3, 2):
            slope = Q(2)**h * Q(3)**j
            if 0 < slope < 1:
                states.append((h, j, (slope, 1-slope)))
    need(len(states) == 35, 'binary graph state domain')
    words = [()] + [w for k in range(1, 8) for w in product((1, 2), repeat=k)]
    edges, adj = [], defaultdict(list)
    for i, (hi, ji, start) in enumerate(states):
        for j, (hj, jj, end) in enumerate(states):
            for word in words:
                target = bridge(word, start, end, jj-ji, hi-hj)
                if target is None or not (word or target):
                    continue
                if not dominated(lines(word), [compose(p, start) for p in lines(target)], 3):
                    continue
                adj[i].append(j)
                edges.append((i, j, word, target))
    one_edges = [edge for edge in edges if 1 in edge[2]]
    need((len(edges), len(one_edges)) == (2712, 1846), 'complete binary edge counts')
    cyclic = []
    for i, j, word, target in one_edges:
        reached, todo = {j}, deque([j])
        while todo and i not in reached:
            at = todo.popleft()
            for nxt in adj[at]:
                if nxt not in reached:
                    reached.add(nxt)
                    todo.append(nxt)
        if i in reached:
            need(i == j and states[i][2] == (Q(3, 4), Q(1, 4)),
                 'only physical exponent-two self-loops survive')
            need(target in [word[r:]+word[:r] for r in range(len(word))],
                 'surviving target is physical rotation')
            cyclic.append(word)
    need(sorted(cyclic) == sorted(tuple(w) for w in data['binary_cycle_words']),
         'six exact cyclic one-edges')
    for word in cyclic:
        need(word.count(1) == 1 and word.count(2) >= 4, 'four twos before each one')
    need(Q(3, 2)*Q(3, 4)**4 < Q(1, 2), 'peak recurrence below 3b')


def other_centre():
    centre = Q(23, 5)
    source_map = lines((1, 2, 2))[-1]
    need(source_map[0]*centre + source_map[1] == centre, '122 centre')
    states = entries = exits = 0
    for h in range(-5, 4):
        for j in range(-3, 3):
            slope = Q(2)**h * Q(3)**j
            if not 0 < slope < 1:
                continue
            chart = (slope, (1-slope)*centre)
            if core6(chart[1].denominator) != 1:
                continue
            states += 1
            hits = [False, False]
            for k in range(1, 8):
                for word in product((1, 2), repeat=k):
                    for way, start, end, dk, da in [
                        (0, T, chart, j+2, 1-h),
                        (1, chart, T, -j-2, h-1),
                    ]:
                        target = bridge(word, start, end, dk, da)
                        if target is None or len(target) == 0:
                            continue
                        target_lines = [compose(p, start) for p in lines(target)]
                        if any(dominated(lines(word), target_lines, b)
                               for b in (1, 3, 10, 100, 1000)):
                            hits[way] = True
            entries += hits[0]
            exits += hits[1]
    need((states, entries, exits) == (8, 2, 0), 'second-centre finite failure')
