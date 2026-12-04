"""Exact first tests, not an all-source payer or density theorem."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
OUTDIR = Path(__file__).resolve().parents[1] / 'output'
OUTDIR.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
OUT = OUTDIR / 'attack_tests.json'

def oddpart(n):
    return n // (n & -n)

def step(n, a=3, c=1):
    require(n > 1 and n % 2, 'n > 1 and n % 2')
    return oddpart(a * n + c)

def inverse(n):
    for a in range(1, 5):
        z = (1 << a) * n - 1
        if z % 3 == 0 and z // 3 > 1 and z // 3 % 3:
            m = z // 3
            require(step(m) == n, 'step(m) == n')
            return (m, a)
    raise AssertionError(n)

def rigid_tables(d, max_width=8):
    tables = {}
    for b in range(1, max_width + 1):
        products = []
        for value in range(1 << b):
            states = list(range(d))
            for j in range(b):
                states = [(q + 1) % d if value >> j & 1 else 0 for q in states]
            products.append(tuple(states))
        counts = Counter(products)
        tables[b] = [counts[v] > 1 for v in products]
        if b > d:
            require([v for v, good in enumerate(tables[b]) if not good] == [(1 << b) - 1], '[v for v, good in enumerate(tables[b]) if not good] == [(1 << b) - 1]')
    return tables

def density(n, b, editable):
    count = max(0, (n.bit_length() - 2) // b)
    val = sum((editable[n >> 1 + b * j & (1 << b) - 1] for j in range(count)))
    return Fraction(val, count) if count else None
tables = {d: rigid_tables(d) for d in (2, 3, 4)}
power_tests = []
for d in tables:
    for b in range(1, 9):
        samples = []
        for t in range(1, 2001):
            n = 3 ** t
            if (n.bit_length() - 2) // b < 16:
                continue
            samples.append((density(n, b, tables[d][b]), t))
        val, t = min(samples)
        power_tests.append({'states': d, 'width': b, 'min_density': str(val), 'at_t': t, 'sample_count': len(samples), 'rigid_count': tables[d][b].count(False)})

def value(bits):
    return sum((int(bit) << i for i, bit in enumerate(bits)))

def v3(q):
    if isinstance(q, Fraction):
        return v3(q.numerator) - v3(q.denominator)
    q = abs(q)
    require(q, 'q')
    ans = 0
    while q % 3 == 0:
        q //= 3
        ans += 1
    return ans

def order2(q):
    require(q % 2, 'q % 2')
    if q == 1:
        return 1
    r, k = (2 % q, 1)
    while r != 1:
        r = 2 * r % q
        k += 1
    return k
inverse_tests = []
for p in range(1, 4):
    for bits in product('01', repeat=p):
        block = ''.join(bits)
        x, y = ('1', '1')
        q = (1 << p) - 1
        c = 2 * (Fraction(1) + Fraction(value(block), q))
        r = 1 - Fraction(2 * value(block), q)
        depth = max(1, v3(c) + 4)
        results = []
        for t in range(24, 81):
            n = value(x + block * t + y)
            require(n == c * (1 << p * t) + r, 'n == c * (1 << p * t) + r')
            if n % 3 == 0:
                continue
            m, aa, offset = (n, 0, 0)
            for _ in range(depth):
                m, a = inverse(m)
                aa += a
            cp = (1 << aa) * c / 3 ** depth
            rp = Fraction(m) - cp * (1 << p * t)
            require(v3(rp.denominator) == depth - v3(c), 'v3(rp.denominator) == depth - v3(c)')
            period = order2(rp.denominator)
            require(period >= 2 * 3 ** (depth - v3(c) - 1), 'period >= 2 * 3 ** (depth - v3(c) - 1)')
            require(m.bit_length() <= n.bit_length() + 4 * depth, 'm.bit_length() <= n.bit_length() + 4 * depth')
            results.append({'t': t, 'source': n, 'ancestor': m, 'total_valuation': aa, 'period': period, 'length_overhead': m.bit_length() - n.bit_length(), 'density_width_5': str(density(m, 5, tables[3][5]))})
        inverse_tests.append({'block_lsb': block, 'depth': depth, 'C': str(c), 'r': str(r), 'samples': results})

def ones(n):
    return (n + 1 & -(n + 1)).bit_length() - 1
forward = []
for t in (3, 5, 9, 17):
    n = (1 << t) - 1
    chain = [n]
    for _ in range(t - 1):
        chain.append(step(chain[-1]))
    vals = [ones(v) ** 2 for v in chain]
    require(vals == [j ** 2 for j in range(t, 0, -1)], 'vals == [j ** 2 for j in range(t, 0, -1)]')
    require(all((a >= b + 1 for a, b in zip(vals, vals[1:]))), 'all((a >= b + 1 for a, b in zip(vals, vals[1:])))')
    forward.append({'t': t, 'chain': chain, 'readouts': vals})
controls = []
for a, c, starts in ((3, -1, (5, 17)), (5, 1, (13, 17))):
    for start in starts:
        cycle, n = ([], start)
        while n not in cycle:
            cycle.append(n)
            n = (a * n + c) // 2 if n % 2 else n // 2
        require(n == start, 'n == start')
        require(all((((a * n + c) // 2 if n % 2 else n // 2) == cycle[(i + 1) % len(cycle)] for i, n in enumerate(cycle))), 'all((((a * n + c) // 2 if n % 2 else n // 2) == cycle[(i + 1) % len(cycle)] for i, n in enumerate(cycle)))')
        controls.append({'multiplier': a, 'offset': c, 'cycle': cycle, 'odd_margin': sum((n % 2 for n in cycle))})
require([r['odd_margin'] for r in controls] == [2, 7, 3, 3], "[r['odd_margin'] for r in controls] == [2, 7, 3, 3]")
result = {'scope': 'Finite exact tests only; no hypothetical payer or asymptotic density is tested', 'power_density': power_tests, 'periodic_inverse': inverse_tests, 'forward_fragment_countermodels': forward, 'complete_native_controls': controls}
OUT.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'power_density': power_tests, 'periodic_families': len(inverse_tests), 'ordinary_inverse_samples': sum((len(r['samples']) for r in inverse_tests)), 'complete_controls': [r['cycle'] for r in controls]}, indent=2))


require(sum(len(r['samples']) for r in inverse_tests) == 300, '300 fixed-family sources')
require(sum(bool(r['samples']) for r in inverse_tests) == 10, 'ten unit-admitting templates')
require([r['odd_margin'] for r in controls] == [2, 7, 3, 3], 'complete native control margins')
require(next(r for r in power_tests if r['states'] == 3 and r['width'] == 4)['min_density'] == '13/16', 'width-four finite density')
require(all(r['min_density'] == '6/7' for r in power_tests if r['width'] == 5), 'width-five finite density')
# The parity-gated zero-count counterexample preserves the ordinary unit guard.
parity_values = []
for t in (10, 11):
    n = 3 * (1 << t) + 1
    require(n % 2 and n % 3, 'parity example is an odd unit')
    zeroes = n.bit_length() - n.bit_count()
    parity_values.append(zeroes ** 2 if n.bit_length() % 2 == 0 else 0)
require(parity_values == [81, 0], 'bounded shift changes the leading term')
require(step(17) == 13 and ones(17) ** 2 == ones(13) ** 2 == 1, 'fragment reader is not a full payer')
