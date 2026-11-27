"""Exact finite-machine, projective-closure and feature-balance arithmetic."""
from collections import Counter


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digits(n, base):
    require(type(n) is int and n > 0, 'Positive integer input')
    result = []
    while n:
        n, digit = divmod(n, base)
        result.append(digit)
    return result[::-1]


def native(n, base=3, offset=1):
    carry, quotient = 0, 0
    for digit in digits(n, base):
        emitted, carry = divmod(base * carry + digit, 2)
        quotient = base * quotient + emitted
    result = base * quotient + (base + offset) // 2 if carry else quotient
    require(result == ((base * n + offset) // 2 if n % 2 else n // 2),
            'Native quotient and odd suffix')
    return result


def product(machines):
    base = machines[0]['base']
    require(base == 3 and all(m['base'] == base for m in machines), 'Ternary tables')
    for machine in machines:
        table = machine['transitions']
        require(table and all(len(row) == base for row in table), 'Complete digit table')
        require(all(type(q) is int and 0 <= q < len(table) for row in table for q in row),
                'Transition target domain')
    states = [(0,) * len(machines)]
    indices = {states[0]: 0}
    table = []
    for state in states:
        row = []
        for digit in range(base):
            target = tuple(m['transitions'][q][digit] for m, q in zip(machines, state))
            if target not in indices:
                indices[target] = len(states)
                states.append(target)
            row.append(indices[target])
        table.append(row)
    return table


def feature(n, table):
    result = Counter()
    if n == 1:
        return result
    q = 0
    for digit in digits(n, 3):
        result[3 * q + digit] += 1
        q = table[q][digit]
    result[3 * len(table) + q] += 1
    return result


def balance(data, machines):
    require(data['base'] == 3 and data['offset'] == 1, 'Target map')
    table = product(machines)
    require(len(table) == data['word_states'] == 230, '230 reachable word states')
    require(4 * len(table) == data['feature_count'] == 920, '920 feature coordinates')
    witness = data['witness']
    require(len(witness) == 228, 'All 228 witness edges')
    require(len({n for n, _, _ in witness}) == 228, 'Distinct literal sources')
    total = [0] * (4 * len(table))
    for n, target, coefficient in witness:
        require(type(n) is int and n > 1 and n % 3 != 0, 'Halted positive unit source')
        require(type(target) is int and target == native(n), 'Literal target')
        require(type(coefficient) is int and coefficient > 0, 'Positive integer coefficient')
        for index, count in feature(n, table).items():
            total[index] += coefficient * count
        for index, count in feature(target, table).items():
            total[index] -= coefficient * count
    require(all(value == 0 for value in total), 'Exact zero in every feature coordinate')
    require({n % 2 for n, _, _ in witness} == {0, 1}, 'Both parity kinds in positive support')
    require(max(n for n, _, _ in witness) == 1990, 'Maximum source 1990')
    require(max(t for _, t, _ in witness) == 2963, 'Maximum target 2963')
    require(max(a for _, _, a in witness) == 1237117200138479, 'Displayed coefficient bound')
    require(len(product(machines[:2])) == 44, '44-state joint projection')


def normalized(vector):
    finite = [x for x in vector if x is not None]
    require(bool(finite), 'Nonempty projective support')
    maximum = max(finite)
    return [None if x is None else x - maximum for x in vector], maximum


def apply_matrix(matrix, vector):
    return [max((weight + x for weight, x in zip(row, vector)
                 if weight >= 0 and x is not None), default=None) for row in matrix]


def output_value(output, vector):
    terms = [weight + x for weight, x in zip(output, vector)
             if weight >= 0 and x is not None]
    require(bool(terms), 'Finite output')
    return max(terms)


def tropical(n, parameters):
    if n == 1:
        return 0
    seeds, matrices, output = parameters
    word = digits(n, 3)
    vector = [None if x < 0 else x for x in seeds[word[0] - 1]]
    for digit in word[1:]:
        vector = apply_matrix(matrices[digit], vector)
    return output_value(output, vector)


def sequential(n, machine):
    if n == 1:
        return 0
    q, value = 0, 0
    for digit in digits(n, 3):
        value += machine['weights'][q][digit]
        q = machine['transitions'][q][digit]
    return value + machine['ends'][q]


def closure(parameters, machine, expected_count):
    seeds, matrices, output = parameters
    width = len(output)
    require(width == 3 and len(seeds) == 2 and len(matrices) == 3, 'Three-state model shape')
    require(all(len(seed) == width for seed in seeds), 'Leading seed dimensions')
    require(all(len(matrix) == width and all(len(row) == width for row in matrix)
                for matrix in matrices), 'Matrix dimensions')
    flat = output + [v for s in seeds for v in s] + [v for m in matrices for r in m for v in r]
    require(all(type(v) is int and -1 <= v <= 2 for v in flat), 'Absent or weight zero through two')
    states, table = machine['projective_states'], machine['transitions']
    count = len(table)
    require(count == expected_count and len(states) == count and states[0] is None,
            'Complete projective state count')
    require(len({tuple(s) for s in states[1:]}) == count - 1, 'Distinct normalized states')
    require(all(len(s) == width and normalized(s)[0] == s for s in states[1:]),
            'Normalized projective states')
    require(table[0][0] == 0, 'Separate start and unused zero loop')
    increments = [[0] * 3 for _ in range(count)]
    for digit in (1, 2):
        state, shift = normalized([None if v < 0 else v for v in seeds[digit - 1]])
        require(states[table[0][digit]] == state, 'Exact leading projective seed')
        increments[0][digit] = shift
    for q in range(1, count):
        for digit in range(3):
            state, shift = normalized(apply_matrix(matrices[digit], states[q]))
            require(states[table[q][digit]] == state, 'Full projective transition closure')
            increments[q][digit] = shift
    for q, word in enumerate(machine['witnesses']):
        require((q == 0 and word == '') or (word and word[0] in '12'), 'Canonical state witness')
        state = 0
        for digit in word:
            state = table[state][int(digit)]
        require(state == q, 'Every projective state is reachable')
    require(len(machine['witnesses']) == count, 'Full reachability coverage')
    distance = [None] * count
    distance[0] = 0
    changed = False
    for _ in range(count):
        changed = False
        for q in range(count):
            if distance[q] is None:
                continue
            for digit in range(1 if q == 0 else 0, 3):
                target = table[q][digit]
                candidate = distance[q] + increments[q][digit]
                if distance[target] is None or candidate < distance[target]:
                    distance[target] = candidate
                    changed = True
        if not changed:
            break
    require(not changed and all(x is not None for x in distance), 'Exact shortest-prefix potentials')
    weights = [[increments[q][d] + distance[q] - distance[t] for d, t in enumerate(row)]
               for q, row in enumerate(table)]
    ends = [0] + [output_value(output, state) + distance[q]
                  for q, state in enumerate(states[1:], 1)]
    require(weights == machine['weights'] and ends == machine['ends'], 'Exact nonnegative reweighting')
    require(all(x >= 0 for row in weights for x in row) and min(ends) >= 0,
            'Natural transition and final weights')


def models(data, machines):
    require(data['base'] == 3 and data['offset'] == 1, 'Model map')
    require(data['coordinates'] == 2 and len(data['parameters']) == 2, 'Two coordinates')
    require(data['states'] == 3 and data['weight_bound'] == 2, 'Model template')
    for parameters, machine, size in zip(data['parameters'], machines, (15, 21)):
        closure(parameters, machine, size)
        for n in range(2, 10000):
            require(tropical(n, parameters) == sequential(n, machine), 'Finite evaluation cross-check')

    def value(n):
        return tuple(tropical(n, parameters) for parameters in data['parameters'])

    expected = [n for n in range(2, 40) if n % 3]
    require(data['training_sources'] == expected, 'All 25 training edges')
    require(all(value(n) > value(native(n)) for n in expected), 'Training tuple descent')
    require(len(data['counterexamples']) == 8, 'Eight retained failures')
    for n, target, before, after in data['counterexamples']:
        require(n > 1 and n % 3 and target == native(n), 'Literal model counterexample')
        require(list(value(n)) == before and list(value(target)) == after,
                'Exact counterexample tuples')
        require(tuple(before) <= tuple(after), 'Failure of strict tuple descent')
    failures = [n for n in range(2, 44) if n % 3 and value(n) <= value(native(n))]
    require(failures == [43] and value(43) == (7, 3) and value(65) == (8, 7),
            'First failure 43 to 65')


def controls():
    cycles = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for base, offset, cycle in cycles:
        tally = Counter()
        for i, n in enumerate(cycle):
            target = cycle[(i + 1) % len(cycle)]
            require(n > 1 and n % base and native(n, base, offset) == target,
                    'Literal native control edge')
            tally[n] += 1
            tally[target] -= 1
        require(not any(tally.values()), 'Control cycle telescoping')


def sparse_scope():
    matrices = [
        [[1, -1], [-1, 0]], [[0, -1], [-1, 1]], [[0, -1], [-1, 0]],
    ]
    parameters = [[[0, 0], [0, 0]], matrices, [0, 0]]
    for k in range(9):
        vector = [0, 0]
        for digit in [0] * k + [2]:
            vector = apply_matrix(matrices[digit], vector)
        require(normalized(vector)[0] == [0, -k], 'Sparse infinite-projective family')
    require(tropical(5, parameters) == tropical(8, parameters) == 0,
            'Sparse scope example is not a strict rank')


def stopping_calibration():
    n, odd, even = 1564063, 0, 0
    for _ in range(334):
        if n == 1:
            break
        if n % 2:
            odd += 1
        else:
            even += 1
        n = native(n)
    require(n == 1 and (odd, even) == (197, 136), 'Resolved parity-count calibration')
    require(len(digits(1564063, 3)) == 13, 'Calibration ternary length')
