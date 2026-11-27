"""Depth congruences by complete prime-power factorization and exact logs."""
import itertools, json, math
from pathlib import Path
from sympy import factorint, n_order
cache = {}

def table(q):
    if q not in cache:
        order = int(n_order(2, q))
        if order > 10 ** 10:
            return None
        w = math.isqrt(order) + 1
        baby = {}
        x = 1
        for j in range(w):
            baby.setdefault(x, j)
            x = x * 2 % q
        cache[q] = (order, w, baby, pow(pow(2, w, q), -1, q))
    return cache[q]

def log(q, target):
    data = table(q)
    if data is None:
        return ('unknown', 0)
    order, w, baby, factor = data
    x = target
    for i in range(w + 1):
        if x in baby:
            m = (i * w + baby[x]) % order
            if not pow(2, m, q) == target:
                raise ValueError('pow(2, m, q) == target')
            return (m, order)
        x = x * factor % q
    return (None, order)

def crt(a, m, b, n):
    g = math.gcd(m, n)
    if (b - a) % g:
        return None
    n1 = n // g
    k = (b - a) // g * pow(m // g, -1, n1) % n1 if n1 > 1 else 0
    return ((a + m * k) % (m * n1), m * n1)

def solve(E, c, D):
    div = math.gcd(E, D)
    if c % div:
        return dict(obstruction='gcd')
    modulus = abs(D) // div
    target = -c // div * pow(E // div, -1, modulus) % modulus
    factors = {int(p): int(e) for p, e in factorint(modulus).items()}
    current = (0, 1)
    local = []
    for p, e in factors.items():
        q = p ** e
        m, order = log(q, target % q)
        local.append(dict(modulus=q, log=m, order=order))
        if m == 'unknown':
            return dict(undecided='large local order', local=local, factors=factors)
        if m is None:
            return dict(obstruction='local subgroup', local=local, factors=factors)
        current = crt(*current, m, order)
        if current is None:
            return dict(obstruction='incompatible logs', local=local, factors=factors)
    m, period = current
    if not pow(2, m, modulus) == target:
        raise ValueError('pow(2, m, modulus) == target')
    return dict(first_log=m, period=period, local=local, factors=factors, modulus=modulus, target=target)
out = []
for r, s in ((2, 0), (5, 1), (8, 2), (11, 3)):
    a, d = (81 ** r, 2 ** (6 * r + s))
    D = d - a
    for hpos in itertools.combinations(range(r + s), s):
        word = ''.join(('h' if i in hpos else 'g' for i in range(r + s)))
        c = 0
        d0 = 1
        for letter in word:
            if letter == 'g':
                c, d0 = (81 * c + 65 * d0, 64 * d0)
            else:
                d0 *= 2
        E = a - 2 * d
        if not D < E < 0:
            raise ValueError('D < E < 0')
        row = dict(word=word, a=a, d=d, D=D, c=c, E=E, **solve(E, c, D))
        if 'first_log' in row:
            bound = (c // -E + 1).bit_length()
            m = row['first_log']
            if m < bound:
                m += (bound - m + row['period'] - 1) // row['period'] * row['period']
            if not (pow(2, m, abs(D)) * E + c) % abs(D) == 0:
                raise ValueError('(pow(2, m, abs(D)) * E + c) % abs(D) == 0')
            row.update(valid_depth=m, range_sufficient_depth=bound)
            print('HIT', row, flush=True)
        out.append(row)
    print('completed', r, s, flush=True)
(Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
print('words', len(out), 'hits', sum(('valid_depth' in row for row in out)), flush=True)
