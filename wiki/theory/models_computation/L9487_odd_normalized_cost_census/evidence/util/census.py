"""All reachable normalized tables, with exact finite-word contradictions."""

from collections import Counter

from .automata import digits, oddpart, require, run
from .linear import solve


EXPECTED = {1: 1, 2: 12, 3: 216, 4: 5248, 5: 160675}


def tables(k):
    """First-discovery numbering of a complete reachable binary DFA table."""
    prefix = []

    def dfs(seen):
        i = len(prefix)
        if i == 2 * k:
            if seen == k:
                yield [prefix[2*q:2*q+2] for q in range(k)]
            return
        if i // 2 >= seen:
            return
        for q in range(min(seen + 1, k)):
            prefix.append(q)
            yield from dfs(max(seen, q + 1))
            prefix.pop()

    yield from dfs(1)


def count_word(dt, bits):
    q, counts = 0, Counter()
    for b in bits:
        counts[2*q+b] += 1
        q = dt[q][b]
    counts[2*len(dt)+q] += 1
    return counts


def literal_edges(ud, uf, units=False):
    sample = list(range(3, 513, 2))
    n = 51978239
    for _ in range(8):
        sample.append(n)
        n = (3*n+1)//2
    words = []
    for n in sample:
        target = (3*n+1)//2
        m = oddpart(target)
        if units and n % 3 == 0:
            continue
        if not uf[run(ud, n)] and not uf[run(ud, target)]:
            require(not units or m % 3 != 0, 'Unit source left the unit domain')
            words.append((n, m, digits(n)[1:], digits(m)[1:], int(n % 4 == 3)))
    return words


def sample_problem(dt, words):
    rows = [{i: -1} for i in range(3*len(dt))]
    rhs = [0]*len(rows)
    unique = {}
    for n, m, ns, ms, strict in words:
        delta = count_word(dt, ms)
        delta.subtract(count_word(dt, ns))
        row = {i: c for i, c in delta.items() if c}
        if strict and all(v >= 0 for v in row.values()):
            # The edge inequality plus c_i times -w_i <= 0 gives 0 <= -1.
            combined = Counter(row)
            for i, c in row.items():
                require(c >= 0 and rows[i] == {i: -1}, 'Invalid one-edge dual')
                combined[i] -= c
            require(not any(combined.values()), 'Nonzero one-edge dual residual')
            return None, None, (n, m)
        key = tuple(sorted(row.items()))
        if key not in unique or strict > unique[key]:
            unique[key] = strict
    for row, strict in sorted(unique.items()):
        rows.append(dict(row))
        rhs.append(-strict)
    return rows, rhs, None


def census(k, words):
    count, one_edge, duals = 0, 0, 0
    for table in tables(k):
        rows, rhs, witness = sample_problem(table, words)
        if witness is not None:
            one_edge += 1
        else:
            answer = solve(rows, rhs, 3*k, 5)
            require(answer['verdict'] == 'UNSAT_CERTIFIED',
                    f'Unexcluded table {table}: {answer}')
            duals += 1
        count += 1
        if count % 40000 == 0:
            print(f'  k={k}: {count} tables exactly excluded', flush=True)
    require(count == EXPECTED[k], f'Enumeration size mismatch for {k}: {count}')
    return count, one_edge, duals
