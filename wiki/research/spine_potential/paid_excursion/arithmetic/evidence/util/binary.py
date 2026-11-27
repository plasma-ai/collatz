"""Exact author checks for fixed-width binary carry rigidity.

The general proof is L9014, independent of these finite checks. These finite checks use
integer arithmetic and Fractions and verify no infinite target claim.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from pathlib import Path
import json

def automaton(k):
    mask = (1 << k) - 1
    initial = (0, 0, 0)
    states, queue, edges = ({initial: 0}, deque([initial]), [])
    while queue:
        cur = queue.popleft()
        carry, sn, sz = cur
        for bit in (0, 1):
            value = 3 * bit + carry
            out = value & 1
            nxt = (value // 2, (sn << 1 | bit) & mask, (sz << 1 | out) & mask)
            if nxt not in states:
                states[nxt] = len(states)
                queue.append(nxt)
            edges.append((states[cur], states[nxt], sn, bit, sz, out))
    return (states, edges)

def rank_mod(rows, prime=65537):
    basis = {}
    for row in rows:
        row = {i: v % prime for i, v in row.items() if v % prime}
        while row:
            pivot = min(row)
            factor = row[pivot]
            if pivot not in basis:
                inverse = pow(factor, -1, prime)
                basis[pivot] = {i: v * inverse % prime for i, v in row.items()}
                break
            for i, v in basis[pivot].items():
                updated = (row.get(i, 0) - factor * v) % prime
                if updated:
                    row[i] = updated
                else:
                    row.pop(i, None)
    return len(basis)

def check_graphs():
    results = []
    for k in range(1, 7):
        size = 1 << k
        states, edges = automaton(k)
        if not len(states) == 3 * size:
            raise AssertionError('Failed exact check: len(states) == 3 * size')
        incoming = Counter((v for u, v, *_ in edges))
        if not set(incoming.values()) == {2}:
            raise AssertionError('Failed exact check: set(incoming.values()) == {2}')
        inputs = Counter(((sn, b) for _, _, sn, b, _, _ in edges))
        outputs = Counter(((sz, out) for _, _, _, _, sz, out in edges))
        if not (inputs == outputs and set(inputs.values()) == {3}):
            raise AssertionError('Failed exact check: inputs == outputs and set(inputs.values()) == {3}')
        reverse = [[] for _ in states]
        for u, v, *_ in edges:
            reverse[v].append(u)
        visited, queue = ({0}, deque([0]))
        while queue:
            for v in reverse[queue.popleft()]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)
        if not len(visited) == len(states):
            raise AssertionError('Failed exact check: len(visited) == len(states)')
        rows = []
        for u, v, sn, b, sz, out in edges:
            row = {}
            for j, value in [(2 * sz + out, 1), (2 * sn + b, -1), (2 * size + v, -1), (2 * size + u, 1)]:
                row[j] = row.get(j, 0) + value
            rows.append(row)
        rank = rank_mod(rows)
        if not rank == 4 * size - 1:
            raise AssertionError('Failed exact check: rank == 4 * size - 1')
        results.append({'k': k, 'states': len(states), 'edges': len(edges), 'exact_rational_rank': rank, 'weight_dimension_after_coboundaries': 1})
    return results

def exact_lp_certificates(directory, build_system):
    results = []
    for k, expected in [(4, Q(8)), (5, Q(7)), (6, Q(19, 3))]:
        data = json.loads((directory / f'binary_certificate_k{k}.json').read_text())
        system = data['system']
        if not system == build_system(k):
            raise AssertionError('Failed exact check: system == build_system(k)')
        variables = [tuple(v) for v in system['variables']]
        vi = {v: j for j, v in enumerate(variables)}
        labels = [tuple(v) for v in system['labels']]
        x = [Q(0)] * len(variables)
        for j, value in data['primal']:
            if not 0 <= j < len(variables):
                raise AssertionError('Failed exact check: 0 <= j < len(variables)')
            x[j] = Q(value)
        for i, (row, rhs) in enumerate(zip(system['rows'], system['rhs'])):
            if not sum((v * x[j] for j, v in row), Q(0)) <= rhs:
                raise AssertionError('Failed exact check: sum((v * x[j] for j, v in row), Q(0)) <= rhs')
        objective = system['objective_index']
        if not (x[objective] == expected and x[objective] >= 0):
            raise AssertionError('Failed exact check: x[objective] == expected and x[objective] >= 0')
        size, mask = (1 << k, (1 << k) - 1)

        def w(s, b):
            return x[vi['w', s, b]]

        def e(s):
            return x[vi['e', s]]
        potential, queue = ({0: Q(0)}, deque([0]))
        while queue:
            s = queue.popleft()
            for b in (0, 1):
                nxt = (s << 1 | b) & mask
                value = potential[s] + w(s, b) - expected
                if nxt not in potential:
                    potential[nxt] = value
                    queue.append(nxt)
                if not potential[nxt] == value:
                    raise AssertionError('Failed exact check: potential[nxt] == value')

        def reversed_bits(p):
            return int(f'{p:0{k}b}'[::-1], 2)
        prefix = {p: potential[reversed_bits(p)] + e(reversed_bits(p)) for p in range(size // 2, size)}
        adjacency = {p: [] for p in prefix}
        for p in prefix:
            for next_p in prefix:
                for shift in (0, 1):
                    for name, ratio, residue, modulus in [('A', Q(3, 2), 0, 2), ('B', Q(9, 8), 7, 8)]:
                        lo = max(Q(p), 2 ** shift * Q(next_p) / ratio)
                        hi = min(Q(p + 1), 2 ** shift * Q(next_p + 1) / ratio)
                        if lo >= hi:
                            continue
                        gain = expected * shift + prefix[next_p] - prefix[p]
                        if not gain >= 1:
                            raise AssertionError('Failed exact check: gain >= 1')
                        if gain != 1:
                            continue
                        scaled = (lo + hi) / 2 * 2 ** 16
                        n = scaled.numerator // scaled.denominator
                        n += (residue - n) % modulus
                        branch_name, z = branch(n)
                        if not branch_name == name:
                            raise AssertionError('Failed exact check: branch_name == name')
                        if not (n.bit_length() == k + 16 and n >> 16 == p):
                            raise AssertionError('Failed exact check: n.bit_length() == k + 16 and n >> 16 == p')
                        if not z.bit_length() == k + 16 + shift:
                            raise AssertionError('Failed exact check: z.bit_length() == k + 16 + shift')
                        if not z >> 16 + shift == next_p:
                            raise AssertionError('Failed exact check: z >> 16 + shift == next_p')
                        adjacency[p].append((next_p, shift, name, n, z))
        color, stack, path, cycle = ({}, [], [], None)

        def dfs(p):
            nonlocal cycle
            color[p] = 1
            stack.append(p)
            for edge in adjacency[p]:
                nxt = edge[0]
                if color.get(nxt, 0) == 0:
                    path.append((p, edge))
                    dfs(nxt)
                    path.pop()
                    if cycle is not None:
                        break
                elif color[nxt] == 1:
                    at = stack.index(nxt)
                    cycle = path[at:] + [(p, edge)]
                    break
            stack.pop()
            color[p] = 2
        for p in adjacency:
            if not color.get(p, 0):
                dfs(p)
            if cycle is not None:
                break
        if not cycle is not None:
            raise AssertionError('Failed exact check: cycle is not None')
        length = len(cycle)
        bit_gain = sum((edge[1] for _, edge in cycle))
        if not (bit_gain > 0 and Q(length, bit_gain) == expected):
            raise AssertionError('Failed exact check: bit_gain > 0 and Q(length, bit_gain) == expected')
        witness = {'k': k, 'optimum_a': str(expected), 'primal': [[j, str(v)] for j, v in enumerate(x) if v], 'prefix_cycle': [[p, *edge] for p, edge in cycle]}
        if not witness['prefix_cycle'] == data['prefix_cycle']:
            raise AssertionError("Failed exact check: witness['prefix_cycle'] == data['prefix_cycle']")
        if not witness['optimum_a'] == data['optimum_a']:
            raise AssertionError("Failed exact check: witness['optimum_a'] == data['optimum_a']")
        results.append({'k': k, 'exact_optimum_a': str(expected), 'primal_constraints': len(labels), 'prefix_cycle_edges': length, 'prefix_cycle_bit_gain': bit_gain})
    return results

def blocks(n, base, width):
    word = ''
    while n:
        n, b = divmod(n, base)
        word = str(b) + word
    word = '^' + (word or '0') + '$'
    return tuple((tuple(sorted(Counter((word[j:j + s] for j in range(len(word) - s + 1))).items())) for s in range(1, width + 1)))

def branch(t):
    if not t % 2:
        return ('A', 3 * t // 2)
    if t % 8 == 7:
        return ('B', (9 * t + 1) // 8)
    return None

def witnesses():
    for t, z, base, width in [(55, 62, 2, 1), (111, 125, 2, 2), (223, 251, 2, 3), (32, 48, 3, 1), (20616, 30924, 3, 2)]:
        if not branch(t)[1] == z:
            raise AssertionError('Failed exact check: branch(t)[1] == z')
        if not blocks(t, base, width) == blocks(z, base, width):
            raise AssertionError('Failed exact check: blocks(t, base, width) == blocks(z, base, width)')
        if not Q(z, t) <= Q(3, 2):
            raise AssertionError('Failed exact check: Q(z, t) <= Q(3, 2)')
    for t, z, width in [(879, 989, 1), (307631, 346085, 2)]:
        if not branch(t) == ('B', z):
            raise AssertionError("Failed exact check: branch(t) == ('B', z)")
        if not all((blocks(t, b, width) == blocks(z, b, width) for b in (2, 3))):
            raise AssertionError('Failed exact check: all((blocks(t, b, width) == blocks(z, b, width) for b in (2, 3)))')
        if not Q(z, t) < Q(3, 2):
            raise AssertionError('Failed exact check: Q(z, t) < Q(3, 2)')
    families = []
    for r in (1, 2, 4, 8, 16, 32, 64, 128):
        t = 8 ** r - 1
        z = t
        original = 4 * t - 1
        x = original
        for _ in range(r):
            name, z = branch(z)
            if not name == 'B':
                raise AssertionError("Failed exact check: name == 'B'")
            for bit in (1, 1, 0):
                if not x % 2 == bit:
                    raise AssertionError('Failed exact check: x % 2 == bit')
                x = (3 * x + 1) // 2 if bit else x // 2
        if not (z == 9 ** r - 1 and x == 4 * z - 1):
            raise AssertionError('Failed exact check: z == 9 ** r - 1 and x == 4 * z - 1')
        families.append({'r': r, 't': str(t), 'z': str(z), 'source': str(original), 'endpoint': str(x)})
    return {'binary_collisions': 3, 'ternary_collisions': 2, 'joint_collisions': 2, 'positive_B_families': families}
