from collections import deque

def automaton(k, multiplier, initial_carry, initial_input):
    mask = (1 << k) - 1
    initial = (initial_carry, initial_input, 0)
    states, todo, edges = ({initial: 0}, deque([initial]), [])
    while todo:
        cur = todo.popleft()
        c, sn, sz = cur
        for b in (0, 1):
            v = multiplier * b + c
            out = v & 1
            nxt = (v // 2, (sn << 1 | b) & mask, (sz << 1 | out) & mask)
            if nxt not in states:
                states[nxt] = len(states)
                todo.append(nxt)
            edges.append((states[cur], states[nxt], sn, b, sz, out))
    return (initial, states, edges)

def system(k):
    size, mask = (1 << k, (1 << k) - 1)
    var_names, index = ([], {})

    def var(name):
        if name not in index:
            index[name] = len(var_names)
            var_names.append(name)
        return index[name]

    def W(s, b):
        return var(('w', s, b))

    def E(s):
        return var(('e', s))

    def U(s):
        return var(('upper', s))

    def V(s):
        return var(('lower', s))
    a = var(('a',))
    rows, bounds, labels = ([], [], [])

    def add(terms, rhs, label):
        row = {}
        for i, v in terms:
            row[i] = row.get(i, 0) + v
        rows.append({i: v for i, v in row.items() if v})
        bounds.append(rhs)
        labels.append(label)
    for s in range(size):
        for b in (0, 1):
            nxt = (s << 1 | b) & mask
            add([(W(s, b), 1), (U(nxt), -1), (U(s), 1), (a, -1)], 0, ['upper', s, b])
            add([(W(s, b), -1), (V(nxt), 1), (V(s), -1)], 0, ['lower', s, b])
    auto_sizes = {}
    for name, mul, carry, prefix in [('A', 3, 0, [0]), ('B', 9, 8, [1, 1, 1])]:
        sin = 0
        prefix_weights = []
        for b in prefix:
            prefix_weights.append(W(sin, b))
            sin = (sin << 1 | b) & mask
        initial, states, edges = automaton(k, mul, carry, sin)

        def H(j):
            return var((name, j))
        init = H(0)
        for cur, nxt, sn, b, sz, out in edges:
            add([(W(sz, out), -1), (W(sn, b), 1), (H(nxt), 1), (H(cur), -1)], 0, [name, 'edge', cur, b])
        terminals = 0
        for (c, sn, sz), sid in states.items():
            if sn & 1 == 0:
                continue
            terms = [(H(sid), -1), (init, 1), (E(sn), 1)]
            while c:
                b = c & 1
                terms.append((W(sz, b), -1))
                sz = (sz << 1 | b) & mask
                c //= 2
            terms.append((E(sz), -1))
            terms.extend(((w, 1) for w in prefix_weights))
            add(terms, -1, [name, 'terminal', sid])
            terminals += 1
        auto_sizes[name] = {'states': len(states), 'edges': len(edges), 'terminals': terminals}
    return {'variables': [list(x) for x in var_names], 'rows': [[[j, v] for j, v in row.items()] for row in rows], 'rhs': bounds, 'labels': labels, 'objective_index': a}
