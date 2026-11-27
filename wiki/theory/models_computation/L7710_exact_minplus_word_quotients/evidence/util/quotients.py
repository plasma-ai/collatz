"""Exact arithmetic for the specified min-plus word presentations."""
from collections import deque


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digits(n, base=3):
    require(type(n) is int and n > 0, 'Positive ordinary integer')
    result = []
    while n:
        n, d = divmod(n, base)
        result.append(d)
    return result[::-1]


def mv(matrix, vector):
    # A negative stored entry denotes absence, never an ordinary cost.
    return [min((x + w for x, w in zip(vector, row) if x >= 0 and w >= 0),
                default=-1) for row in matrix]


def vector(parameters, word):
    seed, matrices, _ = parameters
    value = seed[word[0] - 1]
    for d in word[1:]:
        value = mv(matrices[d], value)
    return value


def value(parameters, n):
    v = vector(parameters, digits(n))
    return min((x + w for x, w in zip(v, parameters[2]) if x >= 0 and w >= 0),
               default=-1)


def sequential(machine, n):
    q, total = 0, 0
    for d in digits(n):
        total += machine['weights'][q][d]
        q = machine['transitions'][q][d]
    return total + machine['ends'][q]


def product(machines):
    start = (0,) * len(machines)
    states, index, table = [start], {start: 0}, []
    for state in states:
        row = []
        for d in range(3):
            target = tuple(m['transitions'][q][d] for m, q in zip(machines, state))
            if target not in index:
                index[target] = len(states)
                states.append(target)
            row.append(index[target])
        table.append(row)
    return table


def clip(v, coordinate):
    require(min(v) >= 0, 'Finite natural reachable vector')
    v = list(v)
    if coordinate == 0:
        require(-1 <= v[1] - v[0] <= 4 and v[2] >= v[0], 'Reachable vector invariant')
        v[2] = min(v[2], max(v[0], v[1] - 1) + 4)
    else:
        lo = min(v)
        v = [min(x, lo + 4) for x in v]
    shift = min(v)
    return tuple(x - shift for x in v), shift


def clipped_machine(parameters, coordinate):
    seed, matrices, out = parameters
    require(out == [0, 0, 0], 'Zero final row for clipping proof')
    states, index, table, weights = [None], {None: 0}, [], []
    for number, state in enumerate(states):
        row, costs = [], []
        for d in range(3):
            if number == 0 and d == 0:
                row.append(0)
                costs.append(0)
                continue
            v = seed[d - 1] if number == 0 else mv(matrices[d], state)
            target, shift = clip(v, coordinate)
            if target not in index:
                index[target] = len(states)
                states.append(target)
            row.append(index[target])
            costs.append(shift)
        table.append(row)
        weights.append(costs)
        require(len(states) <= 300, 'Derived finite clipping bound')
    return dict(base=3, transitions=table, weights=weights, ends=[0] * len(states),
                normalized_states=[None if v is None else list(v) for v in states],
                coordinate=coordinate)


def sparse_invariants(parameters):
    import z3

    def zmin(xs):
        result = xs[0]
        for x in xs[1:]:
            result = z3.If(x < result, x, result)
        return result

    def zmv(matrix, v):
        return [zmin([x + w for x, w in zip(v, row) if w >= 0]) for row in matrix]

    seed, matrices, out = parameters[0]
    require(seed == [[1, 1, 4], [2, 4, 3]] and out == [0, 0, 0], 'First seeds and end')
    require(matrices == [[[3, 3, 1], [3, 2, -1], [4, -1, 1]],
                         [[4, 1, 2], [-1, 2, 3], [-1, -1, 4]],
                         [[4, -1, 0], [-1, 4, 4], [4, -1, 2]]], 'First literal matrices')
    a, h = z3.Ints('gap high')
    forward = z3.And(a >= -1, a <= 4, h >= 0)
    suffix = z3.And(a >= 0, h >= -1, z3.Or(a <= 4, h <= 3))
    for d, matrix in enumerate(matrices):
        v = zmv(matrix, [0, a, h])
        p, q = v[1] - v[0], v[2] - v[0]
        s = z3.SolverFor('QF_LIA')
        s.set(timeout=10000)
        s.add(forward, z3.Not(z3.And(p >= -1, p <= 4, q >= 0)))
        require(s.check() == z3.unsat, f'Whole forward invariant, digit {d}')
        r = zmv(list(zip(*matrix)), [a, h, 0])
        x, y = r[0] - r[2], r[1] - r[2]
        s = z3.SolverFor('QF_LIA')
        s.set(timeout=10000)
        s.add(suffix, z3.Not(z3.And(x >= 0, y >= -1, z3.Or(x <= 4, y <= 3))))
        require(s.check() == z3.unsat, f'Whole suffix invariant, digit {d}')
    for v in seed:
        require(-1 <= v[1] - v[0] <= 4 and v[2] >= v[0], 'Initial forward invariant')
    bounds = [[0, 1, 1], [4, 0, 4], [3, 2, 0]]
    require(parameters[1][2] == [0, 0, 0], 'Second zero final row')
    for matrix in parameters[1][1]:
        for i in range(3):
            for j in range(3):
                for jp in range(3):
                    if matrix[jp][j] < 0:
                        continue
                    choices = [matrix[ip][i] - matrix[jp][j] + bounds[ip][jp]
                               for ip in range(3) if matrix[ip][i] >= 0]
                    require(choices and min(choices) <= bounds[i][j], 'Suffix matching inequality')
    for k in (1, 2, 7, 20, 100, 1000):
        require(vector(parameters[0], [1] * (k + 1)) == [2*k, 2*k+1, 4*k+4],
                'First unbounded raw family')
        require(vector(parameters[1], [1] + [0] * k) == [2*k, 4+4*k, k],
                'Second unbounded raw family')


def dense_presentation(parameters, old, new, certificate):
    seed, matrices, out = parameters
    require(all(type(x) is int and x >= 0 for row in seed for x in row), 'Dense natural seeds')
    require(all(type(x) is int and x >= 0 for a in matrices for row in a for x in row),
            'Dense natural matrices')
    states, table, weights, ends = (old[k] for k in ('projective_states', 'transitions', 'weights', 'ends'))
    require(states[0] is None and ends[0] == 0, 'Canonical start')
    reached, queue = {0}, deque([0])
    while queue:
        for target in table[queue.popleft()]:
            if target not in reached:
                reached.add(target)
                queue.append(target)
    require(reached == set(range(len(states))), 'Entire reachable closure')
    for q, v in enumerate(states):
        if q:
            require(min(v) == 0 and ends[q] == min(x + w for x, w in zip(v, out)), 'Exact final row')
        for d in range(3):
            if q == 0 and d == 0:
                require(table[q][d] == 0 and weights[q][d] == 0, 'Start zero loop')
                continue
            nxt = seed[d - 1] if q == 0 else mv(matrices[d], v)
            shift = min(nxt)
            require(states[table[q][d]] == [x - shift for x in nxt] and weights[q][d] == shift,
                    'Exact projective transition')
    classes, potential = certificate['old_to_new'], certificate['potentials']
    require(len(classes) == len(potential) == len(states) and classes[0] == potential[0] == 0,
            'Complete state correspondence')
    require(set(classes) == set(range(len(new['transitions']))), 'Every quotient state represented')
    for q in range(len(states)):
        b = classes[q]
        require(ends[q] == potential[q] + new['ends'][b], 'Final potential identity')
        for d in range(3):
            require(classes[table[q][d]] == new['transitions'][b][d], 'Successor correspondence')
            require(weights[q][d] + potential[table[q][d]] == potential[q] + new['weights'][b][d],
                    'Transition potential identity')
    require(all(x >= 0 for row in new['weights'] for x in row) and min(new['ends']) >= 0,
            'Natural quotient weights and ends')
