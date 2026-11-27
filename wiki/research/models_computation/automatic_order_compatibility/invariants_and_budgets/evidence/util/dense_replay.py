"""Independent exact replay: integer balances and rational finite candidates."""
import json, math
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
HERE = Path(__file__).resolve().parent.parent / 'assets'
A = ROOT / 'wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/assets'
ms = [json.loads((A / f'dense_minimized_{i}.json').read_text())['transitions'] for i in range(2)]
states = [(0, 0)]
index = {(0, 0): 0}
table = []
for x, y in states:
    row = []
    for d in range(3):
        pair = (ms[0][x][d], ms[1][y][d])
        if pair not in index:
            index[pair] = len(states)
            states.append(pair)
        row.append(index[pair])
    table.append(row)
M = len(table)
if not M == 20916:
    raise ValueError('Exact evidence obligation failed')

def f(n, mode):
    if n == 1:
        return {}
    s = []
    v = n
    while v:
        s.append(v % 3)
        v //= 3
    q = 0
    out = defaultdict(int)
    for d in s[::-1]:
        out[3 * q + d] += 1
        q = table[q][d]
    out[3 * M + q] += 1
    if mode:
        for j, c in enumerate((0, 1, 10)):
            x = n + c
            k = 0
            while x % 2 == 0:
                x //= 2
                k += 1
            out[4 * M + 4 + 3 * q + j if mode == 2 else 4 * M + j] = k
        out[4 * M + 3] = n.bit_length()
    return out

def T(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2
report = {}
for name, mode in [('dense_balance_512.json', 0), ('dense_balance_512_budget_packet.json', 1)]:
    data = json.loads((HERE / name).read_text())
    terms = [(n, Fraction(z)) for n, z in data['terms']]
    scale = math.lcm(*(z.denominator for _, z in terms))
    balance = defaultdict(int)
    for n, z in terms:
        if not (n > 1 and n % 3):
            raise ValueError('Exact evidence obligation failed')
        weight = int(z * scale)
        if not weight > 0:
            raise ValueError('Exact evidence obligation failed')
        for k, c in f(n, mode).items():
            balance[k] += weight * c
        for k, c in f(T(n), mode).items():
            balance[k] -= weight * c
    if not all((c <= 0 for c in balance.values())):
        raise ValueError('Exact evidence obligation failed')
    report[name] = dict(support=len(terms), integer_scale=scale, negative_coefficients={str(k): c for k, c in balance.items() if c}, max_source=max((n for n, _ in terms)))
    if mode == 0:
        if not all((c == 0 for c in balance.values())):
            raise ValueError('Exact evidence obligation failed')
        extra = [sum((int(z * scale) * (f(n, 1).get(4 * M + j, 0) - f(T(n), 1).get(4 * M + j, 0)) for n, z in terms)) for j in range(4)]
        if not extra == [-1008, 901, -612, 5]:
            raise ValueError('Exact evidence obligation failed')
        report[name]['added_budget_integer_balance'] = extra
packet = json.loads((ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets/literal_packet_sources.json').read_text())
sources = {n for n in range(2, 513) if n % 3} | set(packet)
for i, record in enumerate(json.loads((HERE / 'dense_coupled_fit.json').read_text())['records']):
    theta = {int(k): Fraction(v) for k, v in record['parameters'].items()}
    if not min(theta.values()) >= 0:
        raise ValueError('Exact evidence obligation failed')

    def rank(n):
        return sum((theta.get(k, 0) * v for k, v in f(n, 2).items()))
    if not len(sources) == record['sources']:
        raise ValueError('Exact evidence obligation failed')
    if not all((rank(n) > rank(T(n)) for n in sources)):
        raise ValueError('Exact evidence obligation failed')
    first = record['failures'][0][0]
    if not all((rank(n) > rank(T(n)) for n in range(2, first) if n % 3)):
        raise ValueError('Exact evidence obligation failed')
    for n, t, u, v in record['failures']:
        if not (t == T(n) and rank(n) == Fraction(u) and (rank(t) == Fraction(v)) and (rank(n) <= rank(t))):
            raise ValueError('Exact evidence obligation failed')
        sources.add(n)
    report[f'coupled_{i}'] = dict(sources=record['sources'], first_failure=first, verified=True)
for a, b, cycle in [(3, -1, [5, 7, 10]), (5, 1, [13, 33, 83, 208, 104, 52, 26])]:
    if not all((T(n, a, b) == cycle[(i + 1) % len(cycle)] for i, n in enumerate(cycle))):
        raise ValueError('Exact evidence obligation failed')
    bal = defaultdict(int)
    for n in cycle:
        for k, v in f(n, 2).items():
            bal[k] += v
        for k, v in f(T(n, a, b), 2).items():
            bal[k] -= v
    if not not any(bal.values()):
        raise ValueError('Exact evidence obligation failed')
    report[f'control_{a}_{b}'] = dict(cycle=cycle, literal_edges=True, feature_balance_zero=True)
print(json.dumps(report, indent=2))
