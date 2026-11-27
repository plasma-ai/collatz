"""Rebuild the exact feature maps; no optimizer or floating arithmetic."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
OLD = ROOT / 'wiki/theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/assets'
NEW = ROOT / 'wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/assets'
CENTRES = [Fraction(-1), Fraction(-5), Fraction(-23, 11), Fraction(-73, 49),
           Fraction(-251, 115), Fraction(-10)]


def load(path):
    return json.loads(path.read_text())


def digits(n):
    result = []
    while n:
        n, d = divmod(n, 3)
        result.append(d)
    return result[::-1]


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


def word_features(n, table):
    result, q = Counter(), 0
    for d in digits(n):
        result[3*q+d] += 1
        q = table[q][d]
    result[3*len(table)+q] += 1
    return result


def max_repeat(ds, pattern):
    width, best = len(pattern), 0
    for start in range(len(ds)):
        pos = start
        while tuple(ds[pos:pos+width]) == pattern:
            pos += width
        best = max(best, (pos-start)//width)
    return best


def run_features(n):
    ds = digits(n)
    patterns = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
    result = [len(ds)] + [ds.count(d) for d in range(3)]
    result += [max_repeat(ds, pattern) for pattern in patterns]
    for d in range(3):
        result += [next((j for j, x in enumerate(ds) if x != d), len(ds)),
                   next((j for j, x in enumerate(reversed(ds)) if x != d), len(ds))]
    return result + [n % 2, n % 8]


def make_feature(kind):
    guard = load(OLD / 'mod8.json')
    require(guard['transitions'] == [[(3*r+d) % 8 for d in range(3)] for r in range(8)],
            'Literal modulo-eight transition table')
    if kind == 'run':
        table, width = [], 21
    else:
        home, names = ((OLD, ['projective_0.json', 'projective_1.json']) if kind == 'coupled'
                       else (NEW, ['behavioural_0.json', 'behavioural_1.json']))
        table = product([load(home / name) for name in names] + [guard])
        require(len(table) == (230 if kind == 'coupled' else 312), 'Entire reachable word product')
        width = 4*len(table) + (21 if kind == 'coupled' else 12)

    def feature(n):
        if n == 1:
            return {}
        result = word_features(n, table) if table else Counter()
        offset = 4*len(table)
        if kind in ('run', 'coupled'):
            result.update({offset+j: v for j, v in enumerate(run_features(n)) if v})
        else:
            for j, rho in enumerate(CENTRES):
                require(rho.denominator % 2 and rho.denominator % 3, 'Unit denominators')
                for k, prime in enumerate((2, 3)):
                    x, valuation = n*rho.denominator-rho.numerator, 0
                    require(x > 0, 'Finite positive displacement')
                    while x % prime == 0:
                        x //= prime
                        valuation += 1
                    if valuation:
                        result[offset+2*j+k] = valuation
        return result
    return feature, width


def check(data, kind, size):
    feature, width = make_feature(kind)
    require(data['features'] == width, 'Exact feature width')
    if kind == 'budget':
        require([Fraction(s) for s in data['centres']] == CENTRES and data['primes'] == [2, 3],
                'Exact six centres and two primes')
        require(data['word_states'] == 312, 'Guarded state count')
    witness = data['witness']
    require(len(witness) == len({n for n, _, _ in witness}) == size, 'Complete distinct support')
    require({n % 2 for n, _, _ in witness} == {0, 1}, 'Both parities are represented')
    total, mass = [Fraction(0)] * width, Fraction(0)
    for n, m, weight in witness:
        require(type(n) is int and n > 1 and n % 3, 'Halted positive unit source')
        require(m == ((3*n+1)//2 if n % 2 else n//2), 'Actual image of the same integer')
        coefficient = Fraction(weight)
        require(coefficient > 0, 'Positive exact coefficient')
        mass += coefficient
        a, b = feature(n), feature(m)
        for j in a.keys() | b.keys():
            require(0 <= j < width, 'Feature index domain')
            total[j] += coefficient * (a.get(j, 0)-b.get(j, 0))
    require(mass == 1, 'Exact coefficient normalization')
    require(all(x == 0 for x in total), 'Every exact feature equation')
    return width
