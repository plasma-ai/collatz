"""Complete ordinary-source first-merger banks, with minimum odd cost.

The complete graph is constructed from finite sources until previously
certified cycles, without a trajectory cutoff. A multi-source shortest-path
pass determines the minimum output odd count over EVERY m < n and every
meeting length. These fixtures all converge; no divergent supplier follows.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json

def step(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2

def complete_graph(maximum, q=3, c=1):
    edges = {}
    cycles = []
    for m in range(1, maximum + 1):
        x = m
        path, local = ([], {})
        while x not in edges and x not in local:
            local[x] = len(path)
            path.append(x)
            x = step(x, q, c)
        if x in local:
            cycles.append(path[local[x]:])
        for y in path:
            edges[y] = step(y, q, c)
    require(all((y in edges for y in edges.values())), 'Failed obligation: all((y in edges for y in edges.values()))')
    return (edges, cycles)

def minimum_costs(n, edges):
    cost = {m: 0 for m in range(1, n)}
    previous = {m: None for m in range(1, n)}
    queue = deque(range(1, n))
    while queue:
        x = queue.popleft()
        y, candidate = (edges[x], cost[x] + (x & 1))
        if y not in cost or candidate < cost[y]:
            cost[y], previous[y] = (candidate, x)
            if x & 1:
                queue.append(y)
            else:
                queue.appendleft(y)
    require(all((cost[edges[x]] <= a + (x & 1) for x, a in cost.items())), 'Failed obligation: all((cost[edges[x]] <= a + (x & 1) for x, a in cost.items()))')
    return (cost, previous)

def join_certificate(n, t, r, O, word):
    alpha = Fraction(3 ** O, 2 ** t)
    beta = Fraction(r) - alpha * n
    carry = 2 ** t * r - 3 ** O * n
    require(carry >= 0, 'Failed obligation: carry >= 0')
    y, A = (r, 0)
    guards = []
    pivot = dict(inverse_clock=0, alpha=str(alpha), beta=str(beta), value=y) if O == 0 else None
    for s, bit in enumerate(word[::-1], start=1):
        if bit == '0':
            alpha, beta, y = (2 * alpha, 2 * beta, 2 * y)
        else:
            require(y % 3 == 2, 'Failed obligation: y % 3 == 2')
            before = y
            alpha, beta, y = (2 * alpha / 3, (2 * beta - 1) / 3, (2 * y - 1) // 3)
            A += 1
            guard = dict(inverse_clock=s, odd_count=A, before=before, after=y)
            if A == O:
                pivot = dict(inverse_clock=s, alpha=str(alpha), beta=str(beta), value=y)
            if A > O:
                j = A - O
                modulus = 3 ** j
                ac, bc = (modulus * alpha, modulus * beta)
                require(ac.denominator & ac.denominator - 1 == 0, 'Failed obligation: ac.denominator & ac.denominator - 1 == 0')
                require(bc.denominator & bc.denominator - 1 == 0, 'Failed obligation: bc.denominator & bc.denominator - 1 == 0')
                aa = ac.numerator * pow(ac.denominator, -1, modulus) % modulus
                bb = bc.numerator * pow(bc.denominator, -1, modulus) % modulus
                residue = -bb * pow(aa, -1, modulus) % modulus
                require(n % modulus == residue, 'Failed obligation: n % modulus == residue')
                guard.update(extra=j, source_residue=residue, source_modulus=modulus)
            guards.append(guard)
        require(alpha * n + beta == y and y > 0, 'Failed obligation: alpha * n + beta == y and y > 0')
    require(0 < y < n, 'Failed obligation: 0 < y < n')
    return dict(source_carry=carry, source_binary_residue=n % 2 ** t, slope=str(alpha), offset=str(beta), unit_pivot=pivot, guards=guards)

def minimum_runs(n, edges, endpoint):
    cost = {(m, 0): 0 for m in range(1, n)}
    previous = {(m, 0): None for m in range(1, n)}
    queue = deque(cost)
    while queue:
        state = queue.popleft()
        x, last = state
        bit = x & 1
        nxt = (edges[x], bit)
        increment = int(bit == 1 and last == 0)
        candidate = cost[state] + increment
        if nxt not in cost or candidate < cost[nxt]:
            cost[nxt], previous[nxt] = (candidate, state)
            if increment:
                queue.append(nxt)
            else:
                queue.appendleft(nxt)
    for (x, last), a in cost.items():
        bit = x & 1
        require(cost[edges[x], bit] <= a + int(bit == 1 and last == 0), 'Failed obligation: cost[edges[x], bit] <= a + int(bit == 1 and last == 0)')
    end = min(((endpoint, p) for p in [0, 1] if (endpoint, p) in cost), key=cost.__getitem__)
    out = [end]
    while previous[out[-1]] is not None:
        out.append(previous[out[-1]])
    out.reverse()
    values = [s[0] for s in out]
    word = ''.join((str(x & 1) for x in values[:-1]))
    require(cost[end] == sum((bit == '1' and (i == 0 or word[i - 1] == '0') for i, bit in enumerate(word))), "Failed obligation: cost[end] == sum((bit == '1' and (i == 0 or word[i - 1] == '0') for i, bit in enumerate(word)))")
    require(all((edges[a] == b for a, b in zip(values, values[1:]))), 'Failed obligation: all((edges[a] == b for a, b in zip(values, values[1:])))')
    return dict(minimum_runs=cost[end], m=values[0], L=len(word), A=word.count('1'), word=word, values=values)

def full_endpoint_bank(n, endpoint, edges, reverse):
    require(endpoint not in [1, 2], 'Failed obligation: endpoint not in [1, 2]')
    stack = [(endpoint, '')]
    visited = set()
    rows = []
    while stack:
        x, word = stack.pop()
        require(x not in visited, 'noncyclic endpoint has a tree of ancestors')
        visited.add(x)
        if 0 < x < n:
            A = word.count('1')
            runs = sum((b == '1' and (i == 0 or word[i - 1] == '0') for i, b in enumerate(word)))
            y = x
            for bit in word:
                require(y % 2 == int(bit), 'Failed obligation: y % 2 == int(bit)')
                y = edges[y]
            require(y == endpoint, 'Failed obligation: y == endpoint')
            rows.append(dict(m=x, L=len(word), A=A, runs=runs, word=word))
        for parent in reverse.get(x, []):
            stack.append((parent, str(parent % 2) + word))
    rows.sort(key=lambda r: r['m'])
    costs = sorted({(r['A'], r['runs']) for r in rows})
    pareto = [p for p in costs if not any((a <= p[0] and b <= p[1] and ((a, b) != p) for a, b in costs))]
    return dict(total_ancestor_vertices=len(visited), all_paid_originals=rows, pareto_costs=pareto)

def record(n, source_path, t, cost, previous, q=3, c=1):
    r = source_path[t]
    O = sum((y & 1 for y in source_path[:t]))
    row = dict(n=n, t=t, r=r, source_word=''.join((str(y & 1) for y in source_path[:t])), O=O)
    if (q, c) == (3, 1):
        depth = lambda x: (x + 1 & -(x + 1)).bit_length() - 1
        envelope = max((3 * depth(y) - 2 * (s - t) for s, y in enumerate(source_path) if s >= t))
        row.update(depth=depth(r), complete_envelope=envelope, pd=envelope == 3 * depth(r))
    if r not in cost:
        row['paid'] = False
        return row
    out = [r]
    while previous[out[-1]] is not None:
        out.append(previous[out[-1]])
    out.reverse()
    m, L, A = (out[0], len(out) - 1, cost[r])
    require(0 < m < n and sum((y & 1 for y in out[:-1])) == A, 'Failed obligation: 0 < m < n and sum((y & 1 for y in out[:-1])) == A')
    require(all((step(x, q, c) == y for x, y in zip(out, out[1:]))), 'Failed obligation: all((step(x, q, c) == y for x, y in zip(out, out[1:])))')
    lam = Fraction(2) ** (L - t) * Fraction(q) ** (O - A)
    row.update(paid=True, m=m, L=L, minimum_A=A, minimum_extra=A - O, word=''.join((str(y & 1) for y in out[:-1])), output_values=out, slope=str(lam), offset=str(m - lam * n))
    if (q, c) == (3, 1):
        row['certificate'] = join_certificate(n, t, r, O, row['word'])
    if L and t:
        row.update(source_parent=source_path[t - 1], output_parent=out[-2], parents_distinct=source_path[t - 1] != out[-2])
    return row

def plus_tests():
    sources = [27, 67, 5923, 10459, 13395, 60507, 92583, 247131, 263259]
    edges, cycles = complete_graph(max(sources))
    require(cycles == [[1, 2]], cycles)
    reverse = {}
    for x, y in edges.items():
        reverse.setdefault(y, []).append(x)
    rows = []
    for n in sources:
        cost, previous = minimum_costs(n, edges)
        path, y = ([], n)
        while y not in path:
            path.append(y)
            y = edges[y]
        first = next((t for t, y in enumerate(path) if y in cost))
        first_down = next((t for t, y in enumerate(path) if y < n))
        at = record(n, path, first, cost, previous)
        if 0 < first < first_down:
            require(at['parents_distinct'] and path[first] % 3 == 2, "Failed obligation: at['parents_distinct'] and path[first] % 3 == 2")
        O, last_extra = (0, None)
        profile = []
        for t, r in enumerate(path[:first_down + 1]):
            extra = cost[r] - O if r in cost else None
            if last_extra is not None:
                require(extra is not None and extra <= last_extra, 'Failed obligation: extra is not None and extra <= last_extra')
            if extra != last_extra:
                profile.append(dict(t=t, extra=extra))
            last_extra = extra
            O += r & 1
        cheap = next((t for t, r in enumerate(path) if r in cost and cost[r] - sum((y & 1 for y in path[:t])) <= 1))
        runs = minimum_runs(n, edges, path[first])
        complete = full_endpoint_bank(n, path[first], edges, reverse)
        require(min((r['A'] for r in complete['all_paid_originals'])) == at['minimum_A'], "Failed obligation: min((r['A'] for r in complete['all_paid_originals'])) == at['minimum_A']")
        require(min((r['runs'] for r in complete['all_paid_originals'])) == runs['minimum_runs'], "Failed obligation: min((r['runs'] for r in complete['all_paid_originals'])) == runs['minimum_runs']")
        for candidate in complete['all_paid_originals']:
            candidate['certificate'] = join_certificate(n, first, path[first], at['O'], candidate['word'])
            w = candidate['word']
            extra_word = w
            if at['O']:
                odds = 0
                extra_word = ''
                for i in range(len(w) - 1, -1, -1):
                    odds += w[i] == '1'
                    if odds == at['O']:
                        extra_word = w[:i]
                        break
            candidate['extra_word'] = extra_word
            candidate['extra_runs'] = sum((b == '1' and (i == 0 or extra_word[i - 1] == '0') for i, b in enumerate(extra_word)))
        rows.append(dict(n=n, graph_vertices=len(edges), smaller_union_vertices=len(cost), first_join=first, first_descent=first_down, first_record=at, minimum_run_witness=runs, complete_first_endpoint_bank=complete, minimum_extra_change_points=profile, first_at_most_one_extra=record(n, path, cheap, cost, previous), selected_returns=[record(n, path, t, cost, previous) for t in [4, 7, 8, 10, 12] if t < len(path)]))
    return rows

def control_tests():
    out = []
    for q, c, limit, starts in [(3, -1, 17, [5, 17]), (5, 1, 5, [5])]:
        edges, cycles = complete_graph(limit, q, c)
        for n in starts:
            cost, _ = minimum_costs(n, edges)
            cycle, x = ([], n)
            while x not in cycle:
                cycle.append(x)
                x = edges[x]
            require(not any((y in cost for y in cycle)), 'Failed obligation: not any((y in cost for y in cycle))')
            out.append(dict(q=q, c=c, n=n, cycle=cycle, all_smaller_sources_complete=True, paid_at_any_cycle_position=False))
    for cycle in [[13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]]:
        q, c = (5, 1)
        require(all((step(x, q, c) == cycle[(i + 1) % len(cycle)] for i, x in enumerate(cycle))), 'Failed obligation: all((step(x, q, c) == cycle[(i + 1) % len(cycle)] for i, x in enumerate(cycle)))')
        forks = []
        for i, x in enumerate(cycle):
            r = cycle[(i + 1) % len(cycle)]
            sibling = (2 * r - c) // q if x % 2 == 0 and (2 * r - c) % q == 0 else 2 * r if x % 2 else None
            if sibling is not None:
                require(sibling > 0 and sibling != x and (step(sibling, q, c) == r), 'Failed obligation: sibling > 0 and sibling != x and (step(sibling, q, c) == r)')
                forks.append(dict(source_parent=x, meeting=r, sibling=sibling))
        out.append(dict(q=q, c=c, n=min(cycle), cycle=cycle, forks=forks, all_smaller_sources_complete=False))
    return out

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
