"""Replay literal finite graphs; do not infer infinite source coverage."""

from collections import Counter, deque
from fractions import Fraction as F
from itertools import product

from .checks import require
from .exact import P, Q, XF, ZF, data, escape, read, v2

Z_SEEDS = ((4, 27), (7, 223), (8, 447), (9, 849), (10, 1731), (10, 1761), (11, 3643))
MODELS = (
    ("two_returns", "z", 1, 1, False, Z_SEEDS, (111, 207, 15, -31)),
    ("three_returns", "z", 2, 1, False, Z_SEEDS, (291, 551, 31, -60)),
    ("four_returns", "z", 3, 1, False, Z_SEEDS, (736, 1413, 59, -84)),
    ("neighbors", "x", 2, 1, False, tuple((0, -2 * h) for h in range(1, 17)) + ((-1, F(-1, 2)),), (154, 204, 28, None)),
    ("quarter", "x", 2, 1, False, ((-2, F(9, 4)),), (84, 140, 28, -61)),
    ("residue_five", "x", 2, 5, False, tuple((0, -r) for r in (10, 2, 4, 6, 8)), (584, 1034, 134, -61)),
    ("neighbors_unpruned", "x", 2, 1, True, tuple((0, -2 * h) for h in range(1, 17)) + ((-1, F(-1, 2)),), (198, 368, 28, None)),
)


def state(record):
    word, s, b = record
    return tuple(word) if isinstance(word, list) else (word,), s, F(b)


def cylinder(window, coord):
    if coord == "x":
        word = sum((P * m + Q for m in window), ()) + P
        n, E, N = data(word)
        precision = E + 1
        return (2**E - N) * pow(3**n, -1, 2**precision) % 2**precision, precision
    n = E = N = 0
    for m in window:
        nn, ee = 5 * m + 7, 8 * m + 11
        N = 3**nn * N + 2 ** (E + 8 * m)
        n += nn
        E += ee
    precision = E + 8
    return -N * pow(3**n, -1, 2**precision) % 2**precision, precision


def row(st, next_letter, coord, denominator, unsafe):
    window, s, b = st
    m = window[0]
    n, E = 5 * m + 7, 8 * m + 11
    N = data(P * m + Q)[2] if coord == "x" else 2 ** (8 * m)
    r, precision = cylinder(window + (next_letter,), coord)
    a, c = F(2) ** s, b
    require((a * 2**precision).denominator == (a * r + c).denominator == 1, "graph input dyadic integrality")
    require(v2(a * r + c) == 0, "graph odd input")
    word, productions = [], []
    for j in range(1, n + 1):
        a, c = 3 * a, 3 * c + denominator
        productions.append((a / denominator, c / denominator))
        e = v2(a * r + c)
        if e >= v2(a) + precision:
            return "quotient", None, word, (j, -c / a)
        require(e >= 1, "graph native exponent positive")
        word.append(e)
        a, c = a / 2**e, c / 2**e
    dest = window[1:] + (next_letter,), s + E - sum(word), c - a * F(N, 3**n)
    require(a == F(2) ** dest[1] * F(3**n, 2**E), "graph slope and count identity")
    require(c == F(2) ** dest[1] * F(N, 2**E) + dest[2], "graph offset identity")
    if denominator == 5:
        def mod5(t):
            return t.numerator * pow(t.denominator, -1, 5) % 5

        before = mod5(-b / F(2) ** s)
        after = (pow(3, n, 5) * before + N) * pow(2**E, -1, 5) % 5
        require(after == mod5(-dest[2] / F(2) ** dest[1]), "ordinary residue propagates")
    upper = (F(2**E, 3**n), -F(N, 3**n)) if m == 1 else (F(1), F(0))
    maxline = (F(16, 3), F(-4, 3)) if coord == "x" else (F(497664, 13), F(1684, 13))
    floor = XF if coord == "x" else ZF
    for j, (pa, pc) in enumerate(productions, 1):
        da = maxline[0] - pa * upper[0]
        dc = maxline[1] - pa * upper[1] - pc
        if (da < 0 or da * floor + dc <= 0) and not unsafe:
            return "height", dest, word, (j, (pa, pc))
    lower_z = 2091008 if dest[0][0] == 1 else ZF
    lower = F(93312 * lower_z + 319, 13) if coord == "x" else lower_z
    require(F(2) ** dest[1] * lower + dest[2] > 0, "graph destination positive")
    return "row", dest, word, None


def recurring_components(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, [])
    indices, low, stack, active, components = {}, {}, [], set(), []

    def visit(v):
        indices[v] = low[v] = len(indices)
        stack.append(v)
        active.add(v)
        for w in graph[v]:
            if w not in indices:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in active:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                active.remove(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1 or v in graph[v]:
                components.append(comp)

    for v in graph:
        if v not in indices:
            visit(v)
    return components


def check_model(model):
    name, coord, depth, denominator, unsafe, seeds, expected = model
    bank = read(name + ".json")
    rows = {}
    for item in bank["edges"]:
        key = state(item["state"]), item["next"]
        require(key not in rows, "distinct graph branch")
        rows[key] = "row", item
    for item in bank["boundary"]:
        key = state(item["state"]), item["next"]
        require(key not in rows, "distinct boundary branch")
        rows[key] = item["reason"], item
    states = {key[0] for key in rows}
    require(set(rows) == {(st, l) for st in states for l in (1, 2)}, "every finite-state branch supplied")
    initial = {(w, s, F(b)) for w in product((1, 2), repeat=depth) for s, b in seeds}
    require(initial <= states, "all declared entry states")
    edges, counts, escapes = [], Counter(), []
    for (st, l), (kind, item) in rows.items():
        actual, dest, word, detail = row(st, l, coord, denominator, unsafe)
        require(actual == kind, "independent branch classification")
        counts[kind] += 1
        if kind == "row":
            require(state(item["dest"]) == dest and item["word"] == word, "literal row and overlapping guard")
            require(dest in states, "graph successor present")
            edges.append((st, dest))
        elif kind == "quotient":
            require(item["detail"]["step"] == detail[0] and F(item["detail"]["zero"]) == detail[1], "literal unresolved production")
            require(item["detail"]["prefix"] == word, "literal boundary prefix")
            root = (13 * detail[1] - 319) / 93312 if coord == "x" else detail[1]
            j, total, prefix = escape(root)
            old = item["detail"]["zero_escape"]
            require((j, total, prefix) == (old["step"], old["source_even_count"], old["source_word"]), "boundary finite source escape")
            escapes.append(j)
        else:
            require(kind == "height" and item["detail"]["step"] == detail[0], "literal height rejection")
    adjacency = {}
    for a, b in edges:
        adjacency.setdefault(a, []).append(b)
    reachable, queue = set(initial), deque(sorted(initial))
    while queue:
        for b in adjacency.get(queue.popleft(), ()):
            if b not in reachable:
                reachable.add(b)
                queue.append(b)
    require(reachable == states, "no unexpanded reachable state")
    require((len(states), len(edges), counts["quotient"]) == expected[:3], "declared finite graph scope")
    if expected[3] is not None:
        require(min(s[1] for s in states) == expected[3], "finite least debt")
    if unsafe:
        components = recurring_components(edges)
        require(sorted(map(len, components)) == [1, 1, 4, 8], "all unpruned recurring components")
        for component in components:
            for _, s, b in component:
                require(s >= 1 and b >= -61, "unpruned recurring height lower bound")
        require(XF > 271 and 6 * XF - 182 > (16 * XF - 4) / 3, "actual greatest-cut failure")
    else:
        potential = {state(st): p for st, p in read(name + "_potential.json")["potentials"]}
        for a, b in edges:
            require(a in potential and b in potential, "cycle potential domain")
            weight = 2 if a[0][0] == 2 else -1
            require(potential[b] - potential[a] <= weight, "cycle potential inequality")
    print(f"{name}: {len(states)} states, {len(edges)} rows, {counts['quotient']} quotient boundaries; escape steps {min(escapes)}--{max(escapes)}")


def run():
    require((3 * 71803 + 1) ** 41 < 2**65 * 71803**41, "ordinary-cycle slope bound")
    require(41 * 27 - 65 * 17 == 2 and 41 * 19 - 65 * 12 == -1, "cycle weights")
    for model in MODELS:
        check_model(model)
