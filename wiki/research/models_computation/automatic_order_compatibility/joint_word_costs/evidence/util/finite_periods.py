"""Exact periodic min-plus rates and scope checks for the word-cost construction handoff.

All arithmetic for the periodic rates is integral/rational. The random-word
rates are deterministic seeded diagnostics, not certificates of limiting rates.
Stored negative matrix entries mean infinity. Run from the repository root.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import json
import math
import random
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets'
INF = 10 ** 40


def require(ok, message):
    if not ok:
        raise ValueError(message)


def period3(r):
    m, x, ds = (2 ** r, 1, [])
    while True:
        x *= 3
        d, x = divmod(x, m)
        ds.append(d)
        if x == 1:
            return ds

def period2(j):
    m, x, ds = (3 ** j, -1, [])
    while True:
        d = x % 2
        ds.append(d)
        x = (x - d * m) // 2
        if x == -1:
            return ds

def mv(a, v):
    return [min((w + x for w, x in zip(row, v) if w < INF and x < INF), default=INF) for row in a]

def mm(a, b):
    n = len(a)
    return [[min((a[i][k] + b[k][j] for k in range(n) if a[i][k] < INF and b[k][j] < INF), default=INF) for j in range(n)] for i in range(n)]

def mats(parameters):
    return [[[INF if x < 0 else x for x in row] for row in m] for m in parameters[1]]

def product(ms, word):
    n = len(ms[0])
    p = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for d in word:
        p = mm(ms[d], p)
    return p

def cycle_mean(p, initial, terminal):
    n = len(p)
    reach = {i for i, v in enumerate(initial) if v < INF}
    for _ in range(n):
        reach |= {i for i in range(n) if any((p[i][j] < INF for j in reach))}
    coaccess = {i for i, v in enumerate(terminal) if v >= 0}
    for _ in range(n):
        coaccess |= {j for j in range(n) if any((p[i][j] < INF for i in coaccess))}
    reach &= coaccess
    best = None
    for k in range(1, n + 1):
        for cyc in permutations(sorted(reach), k):
            if cyc[0] != min(cyc):
                continue
            edges = [p[cyc[(i + 1) % k]][cyc[i]] for i in range(k)]
            if max(edges) < INF:
                cost = F(sum(edges), k)
                best = cost if best is None else min(best, cost)
    return best

def phase_rates(p, initial, terminal, word_length):
    """Respect finite final costs and all eventual period-count phases.

    Every simple cycle length divides lcm(1,...,n). Its repetitions become
    a self-loop in that power, so a minimum accessible/coaccessible cycle
    gives the actual asymptotic rate in each fixed length phase.
    """
    phase = math.lcm(*range(1, len(p) + 1))
    q = [[0 if i == j else INF for j in range(len(p))] for i in range(len(p))]
    for _ in range(phase):
        q = mm(p, q)
    rates, v = ([], initial[:])
    for _ in range(phase):
        c = cycle_mean(q, v, terminal)
        require(c is not None, 'c is not None')
        rates.append(c / (phase * word_length))
        v = mv(p, v)
    return sorted(set(rates))

def positive_word(ms, base, max_len=8):
    """Breadth-first exact search in the finite Boolean matrix semigroup."""
    n = len(ms[0])
    start = tuple((1 << i for i in range(n)))
    todo, seen = (deque([(start, ())]), {start})
    while todo:
        cols, w = todo.popleft()
        if all((c == (1 << n) - 1 for c in cols)):
            return list(w)
        if len(w) == max_len:
            continue
        for d in range(base):
            new = tuple((sum((1 << i for i in range(n) if any((c >> k & 1 and ms[d][i][k] < INF for k in range(n))))) for c in cols))
            if new not in seen:
                seen.add(new)
                todo.append((new, w + (d,)))
    return None

def completed(parameters):
    seed, ms, end = parameters
    cap = max((x for row in seed for x in row))
    cap = max(cap, max((x for m in ms for row in m for x in row)), max(end))
    h = 2 * cap + 1
    ns = [row + [h] for row in seed]
    nm = [[row + [-1] for row in m] + [[-1] * len(end) + [h]] for m in ms]
    return [ns, nm, end + [0]]

def main():
    a, length = (2 ** 100, 2 ** 7)
    require(length >= 1 ** 2 * 2 ** (1 + 2 * 3), 'length >= 1 ** 2 * 2 ** (1 + 2 * 3)')
    require({n >> 50 & 1 for n in range(a, a + length)} == {0}, '{n >> 50 & 1 for n in range(a, a + length)} == {0}')
    density_rows = []
    for k in (6, 7, 12, 13):
        count_even = sum((2 * 3 ** (j - 1) for j in range(2, k + 1, 2)))
        density_rows.append([k, str(F(count_even, 3 ** k - 1))])
    result = {'W_counterexample': {'A': a, 'N': length, 'digit': 50, 'total_variation': '1/2'}, 'B_length_parity': density_rows, 'models': []}
    periods = {3: [(r, period3(r)) for r in range(3, 19)], 2: [(j, period2(j)) for j in range(3, 11)]}
    for base, rows in periods.items():
        for parameter, word in rows:
            expected = 2 ** (parameter - 2) if base == 3 else 2 * 3 ** (parameter - 1)
            require(len(word) == expected, 'len(word) == expected')
            for ell in range(1, min(6, parameter - 2) + 1):
                counts = Counter((tuple((word[(i + t) % len(word)] for t in range(ell))) for i in range(len(word))))
                mean = F(len(word), base ** ell)
                require(all((abs(F(counts.get(w, 0)) - mean) <= 2 for w in __import__('itertools').product(range(base), repeat=ell))), "all((abs(F(counts.get(w, 0)) - mean) <= 2 for w in __import__('itertools').product(range(base), repeat=ell)))")
    rng = random.Random(77002152)
    random_words = {b: [rng.randrange(b) for _ in range(120000)] for b in (2, 3)}
    for row in json.loads((ASSETS / 'models.json').read_text()):
        for coord, raw in enumerate(row['parameters']):
            par = completed(raw) if row['name'] == 'sparse' else raw
            ms = mats(par)
            initial = [INF if x < 0 else x for x in par[0][0]]
            record = {'model': row['name'], 'coordinate': coord, 'fallback_completion': row['name'] == 'sparse', 'bases': {}}
            for base, rows in periods.items():
                v = initial[:]
                for d in random_words[base]:
                    v = mv(ms[d], v)
                generic = min((x + y for x, y in zip(v, par[2]) if x < INF and y >= 0))
                per_rows = []
                for parameter, word in rows:
                    p = product(ms, word)
                    rates = phase_rates(p, initial, par[2], len(word))
                    require(len(rates) == 1, ('Nonconstant phase rates', row['name'], coord, base, parameter, rates))
                    rate = rates[0]
                    per_rows.append({'parameter': parameter, 'length': len(word), 'exact_rate': str(rate), 'rate': float(rate), 'all_phase_rates': [str(x) for x in rates]})
                record['bases'][base] = {'positive_word': positive_word(ms, base), 'random_length': len(random_words[base]), 'random_cost': generic, 'random_rate': generic / len(random_words[base]), 'periods': per_rows}
            result['models'].append(record)
            print(row['name'], coord, 'done', flush=True)
    tracker = []
    for exponent in (1, 2, 3, 4):
        m = 2 ** exponent
        for r in (6, 8, 10, 12):
            word = period3(r)
            q, counts = (0, Counter())
            for _ in range(m):
                for i, d in enumerate(word):
                    counts[q, d] += 1
                    q = (3 * q + d) % m
            digits = Counter(word)
            require(q == 0, 'q == 0')
            require(all((counts[s, d] == digits[d] for s in range(m) for d in range(3))), 'all((counts[s, d] == digits[d] for s in range(m) for d in range(3)))')
            tracker.append({'modulus': m, 'r': r, 'uniform_residue_at_each_digit': True})
    result['residue_trackers'] = tracker
    (OUT / 'finite_periods.json').write_text(json.dumps(result, indent=2) + '\n')
    print('All exact checks passed; random rates remain diagnostics.', flush=True)
if __name__ == '__main__':
    main()
