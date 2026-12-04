from support import require
'Exact first tests of sparse strata, arbitrary positive partitions, and signed rows.'
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from counting import affine, literal

def valuation(n, p):
    require(n, 'n')
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v

def free6(n):
    return n // 2 ** valuation(n, 2) // 3 ** valuation(n, 3)

def partitions(n):
    if n == 0:
        yield []
        return
    for parts in partitions(n - 1):
        for j in range(len(parts)):
            yield (parts[:j] + [parts[j] + [n - 1]] + parts[j + 1:])
        yield (parts + [[n - 1]])

def direct_product(coords):
    total = sum(coords)
    ans = Fraction(1)
    for c in coords:
        ans *= Fraction(abs(c), 3 ** valuation(c, 3))
    ans /= 2 ** valuation(total, 2)
    for c in coords[1:]:
        ans /= 2 ** valuation(c, 2)
    return ans

def test_prefix(k0, w):
    require(w.endswith('B'), "w.endswith('B')")
    result = literal(k0, len(w))
    require(result is not None and result[0] == w, 'result is not None and result[0] == w')
    endpoint = result[1]
    n = len(w)
    b = w.count('B')
    r = n + b
    L = n + 2 * b
    a = d = 0
    m = []
    for c in w:
        if c == 'A':
            a += 1
        else:
            m.append(a)
    ell = [m[j] + 3 * j for j in range(b)]
    R = [m[j] + 2 * (j + 1) for j in range(b)]
    coords = [3 ** r * k0] + [2 ** ell[j] * 3 ** (r - R[j]) for j in range(b)]
    require(sum(coords) == 2 ** L * endpoint, 'sum(coords) == 2 ** L * endpoint')
    positive_sum = Fraction(k0) + sum((Fraction(8 ** j, 3 ** (2 * j + 2)) * Fraction(2, 3) ** m[j] for j in range(b)))
    require(positive_sum == Fraction(2 ** L * endpoint, 3 ** r), 'positive_sum == Fraction(2 ** L * endpoint, 3 ** r)')
    require(direct_product(coords) == Fraction(k0, 3 ** valuation(k0, 3) * 2 ** (L + valuation(endpoint, 2))), 'direct_product(coords) == Fraction(k0, 3 ** valuation(k0, 3) * 2 ** (L + valuation(endpoint, 2)))')
    B_before = 0
    A_seen = 0
    shifted = Fraction(k0 + 1)
    for c in w:
        if c == 'B':
            B_before += 1
        else:
            shifted -= Fraction(2 ** A_seen, 3 ** (A_seen + 1)) * Fraction(8, 9) ** B_before
            A_seen += 1
    require(shifted == Fraction(2 ** L * (endpoint + 1), 3 ** r), 'shifted == Fraction(2 ** L * (endpoint + 1), 3 ** r)')
    for j in range(b - 1):
        gap = m[j + 1] - m[j]
        require(9 * 3 ** gap * coords[j + 2] - 8 * 2 ** gap * coords[j + 1] == 0, '9 * 3 ** gap * coords[j + 2] - 8 * 2 ** gap * coords[j + 1] == 0')
    M = max([len(s) for s in w.split('B')] + [valuation(endpoint, 2)])
    tested = 0
    passes = {}
    for parts in partitions(b):
        g = len(parts)
        new = [coords[0]]
        Cs = []
        span = 0
        for group in parts:
            u = min(group)
            v = max(group)
            coeff = sum((2 ** (ell[j] - ell[u]) * 3 ** (R[v] - R[j]) for j in group))
            require(gcd(coeff, 6) == 1 and coeff >= 3 ** (R[v] - R[u]), 'gcd(coeff, 6) == 1 and coeff >= 3 ** (R[v] - R[u])')
            value = sum((coords[j + 1] for j in group))
            require(value == 2 ** ell[u] * 3 ** (r - R[v]) * coeff, 'value == 2 ** ell[u] * 3 ** (r - R[v]) * coeff')
            new.append(value)
            Cs.append(coeff)
            span += R[v] - R[u]
        require(span >= r - (M + 2) * g, 'span >= r - (M + 2) * g')
        formula = Fraction(k0, 3 ** valuation(k0, 3) * 2 ** (L + valuation(endpoint, 2)))
        for coeff in Cs:
            formula *= coeff
        require(direct_product(new) == formula, 'direct_product(new) == formula')
        common = 0
        for x in new:
            common = gcd(common, x)
        q = free6(common)
        require(k0 % q == 0, 'k0 % q == 0')
        primitive = [x // common for x in new]
        pp = direct_product(primitive)
        require(pp == formula / q ** (g + 1), 'pp == formula / q ** (g + 1)')
        lower = Fraction(3 ** r, 2 ** (L + M) * k0 ** (g + 1) * 3 ** ((M + 2) * g))
        require(pp >= lower, 'pp >= lower')
        weaker = Fraction(9 ** n, 8 ** n * 2 ** M * k0 * (k0 * 3 ** (M + 2)) ** g)
        require(lower >= weaker, 'lower >= weaker')
        passed = pp * (g + 1) ** (g + 1) <= 1
        passes[str(g)] = passes.get(str(g), 0) + int(passed)
        tested += 1
    return {'source': k0, 'word': w, 'n': n, 'B': b, 'M': M, 'endpoint': endpoint, 'partitions_checked': tested, 'large_Q_necessary_passes_by_groups': passes}

def main():
    sources = [7, 1148, 2416, 1820, 3112, 6842, 39872]
    for j in range(8):
        M = 2 ** (2 * j) * 3 ** (2 * j + 1)
        factor = [93, 141, 45][j % 3]
        for k in (factor * M, (factor + 1) * M):
            while True:
                if k % 3 == 0:
                    k = 2 * k // 3
                elif k % 9 == 8:
                    k = (8 * k - 1) // 9
                else:
                    break
            sources.append(k)
    rows = []
    seen = set()
    for k0 in sources:
        k = k0
        w = ''
        for _ in range(500):
            if k % 2 == 0:
                k = 3 * k // 2
                w += 'A'
            elif k % 8 == 7:
                k = (9 * k + 1) // 8
                w += 'B'
                if w.count('B') <= 7 and (k0, w) not in seen:
                    rows.append(test_prefix(k0, w))
                    seen.add((k0, w))
            else:
                break
        else:
            raise AssertionError('finite witness replay exceeded cap')
    require(Fraction(-1) + Fraction(1) * Fraction(2, 3) ** 0 == 0, 'Fraction(-1) + Fraction(1) * Fraction(2, 3) ** 0 == 0')
    output = {'prefixes': len(rows), 'partitions_checked': sum((x['partitions_checked'] for x in rows)), 'rows': rows, 'negative_source_zero_sum_counterexample': [-1, 1, 0]}
    return output
