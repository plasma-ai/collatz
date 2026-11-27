"""Exact witnesses for reach, transport and phase-gap closure limitations.

All obligations use the shared Checker through require, including under -O.
This is finite author evidence; universal statements have written proofs.
"""

from collections import deque
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm

from .exact import Quad, coordinate, cycle, free, require


LONG = (1,)*12+(2, 3, 7)
SMALL = (2, 2, 1, 2, 1)
SIGNED = (2, 2, 2, 1, 2, 1, 2, 2, 1)
MODE = (3, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 3, 1, 1, 2, 2, 1, 2)


def prefix(word, start, length):
    return sum(word[(start+i) % len(word)] for i in range(length))


def compositions(length, total):
    for cuts in combinations(range(1, total), length-1):
        points = (0,)+cuts+(total,)
        yield tuple(points[i+1]-points[i] for i in range(length))


def primitive(word):
    return not any(len(word) % k == 0 and tuple(word[:k])*(len(word)//k) == tuple(word)
                   for k in range(1, len(word)))


def solve(matrix, rhs):
    size = len(rhs)
    rows = [[F(x) for x in row]+[F(rhs[i])] for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = next((i for i in range(col, size) if rows[i][col]), None)
        require(pivot is not None, 'fixed transport matrix invertible')
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [x/scale for x in rows[col]]
        for i in range(size):
            if i != col and rows[i][col]:
                scale = rows[i][col]
                rows[i] = [a-scale*b for a, b in zip(rows[i], rows[col], strict=True)]
    result = [row[-1] for row in rows]
    require(all(sum(a*b for a, b in zip(row, result, strict=True)) == y
                for row, y in zip(matrix, rhs, strict=True)), 'exact transport residual')
    return result


def coefficients(word, target):
    size = len(word)
    matrix = [[2**prefix(word, j, i) for j in range(size)] for i in range(size)]
    return solve(matrix, [2**prefix(target, 0, i) for i in range(size)])


def module_checks(fixtures):
    rows = [(fixtures['word17'], 3, 1), (LONG, 3, 1), (SMALL, 3, 1),
            ((1, 1, 3), 3, 1)]
    rows += [(c['word'], c['m'], c['b']) for c in fixtures['controls']]
    for word, m, b in rows:
        word = tuple(word)
        for rot in range(len(word)):
            dat = coordinate(word[rot:]+word[:rot], m, b)
            q = dat['xs'][0].denominator
            theta = dat['theta']
            for s in dat['S']:
                require(all(free(z.denominator, (2, m)) == 1
                            for z in (q*s.a, q*s.b, (theta*s).a, (theta*s).b)),
                        'coordinate and full forcing supported on stated denominator')
                if q > 1:
                    def residue(x):
                        return x.numerator*pow(x.denominator, -1, q) % q
                    a, bb = residue(q*s.a), residue(q*s.b)
                    t = residue(-theta.a/theta.b)
                    require((a-t*bb) % q == 0 and gcd(bb, q) == 1,
                            'rank-one residue has exact additive order q')
                    require(t*t % q == dat['d'] % q and gcd(2*t, q) == 1,
                            'two conjugate conductor lines transverse')


def valuation(n, prime):
    if not n:
        return float('inf')
    n, result = abs(n), 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def rho_mod(word, lam, modulus):
    return sum(pow(2, prefix(word, 0, i), modulus)
               *pow(lam, len(word)-1-i, modulus) for i in range(len(word))) % modulus


def remainder(a, b, prime):
    a = [x % prime for x in a]
    while a and not a[-1]:
        a.pop()
    while len(a) >= len(b):
        scale = a[-1]*pow(b[-1], -1, prime) % prime
        offset = len(a)-len(b)
        for i, value in enumerate(b):
            a[i+offset] = (a[i+offset]-scale*value) % prime
        while a and not a[-1]:
            a.pop()
    return a


def transport_checks():
    target = (1, 1, 3)
    c = coefficients(SIGNED, target)
    require(c == [F(n, 10) for n in (-2, -1, 7, -4, -1, 7, -2, -1, 7)],
            'signed periodic transport exact coefficients')
    require(sum(c) == 1 and min(c) < 0 < max(c), 'mass one without positivity')
    for j in range(9):
        require(c[(j+3) % 9] == c[j]*F(2)**(prefix(SIGNED, j, 3)-5),
                'literal target-period coefficient shift')
    xs, ys = cycle(SIGNED)[3], cycle(target)[3]
    require(xs[0].denominator == 2617 and sum(a*x for a, x in zip(c, xs, strict=True)) == ys[0],
            'signed transport reconstructs literal denominator-five target')
    for i in range(27):
        weights = [c[j]*F(2)**(prefix(SIGNED, j, i)-prefix(target, 0, i)) for j in range(9)]
        require(sum(weights) == 1 and sum(weights[j]*xs[(j+i) % 9] for j in range(9)) == ys[i % 3],
                'all target rows and forcing through three source periods')

    prime, precision = 5, 12
    f = [(-2**30) % prime]+[0]*17+[1]
    g = [2**prefix(MODE, 0, 17-i) % prime for i in range(18)]
    while g:
        f, g = g, remainder(f, g, prime)
    require(len(f) == 2 and sum(f[i]*3**i for i in range(2)) % prime == 0,
            'exactly one nonunit mode, at residue three')
    modulus, lam = prime**precision, 3
    for _ in range(6):
        lam = (lam-(pow(lam, 18, modulus)-pow(2, 30, modulus))
               *pow(18*pow(lam, 17, modulus), -1, modulus)) % modulus
    require(pow(lam, 18, modulus) == pow(2, 30, modulus)
            and pow(lam, 6, modulus) == pow(2, 10, modulus), 'lifted common root to full precision')
    source_v = valuation(rho_mod(MODE, lam, modulus), prime)
    require(source_v == 2, 'source nonunit mode has valuation two')
    count = false_positives = 0
    for word in compositions(6, 10):
        if not primitive(word):
            continue
        weights = coefficients(MODE, word)
        target_v = valuation(rho_mod(word, lam, modulus), prime)
        require(target_v < precision, 'target mode valuation resolved by retained precision')
        actual = min(valuation(x.numerator, prime)-valuation(x.denominator, prime) for x in weights)
        require(actual == min(0, target_v-source_v), 'full prime-power coefficient criterion')
        require(all(x.denominator % prime for x in weights) == (target_v >= source_v),
                'integrality iff full target valuation is sufficient')
        if rho_mod(word, 3, prime) == 0 and target_v < source_v:
            false_positives += 1
        count += 1
    require((count, false_positives) == (120, 30), 'complete primitive target cell and naive failures')

    selected = 0
    for word in compositions(9, 15):
        if not primitive(word) or word != min(word[i:]+word[:i] for i in range(9)):
            continue
        masses = []
        for i in range(3):
            levels = [prefix(word, i, j*3)-j*5 for j in range(3)]
            masses.append(sum(2**(v-min(levels)) for v in levels))
        if len(set(map(oddpart, masses))) < 2 or not any(word[i] == word[i+3] == word[i+6] == 1 for i in range(3)):
            continue
        if selected == 0:
            require(word == (1,)*7+(2, 6) and masses == [21, 21, 11], 'first varying-mass fixture')
        for word_target in compositions(3, 5):
            require(min(coefficients(word, word_target)) < 0, 'fixed varying-mass inverse has a negative coefficient')
        selected += 1
        if selected == 8:
            break
    require(selected == 8, 'eight lexicographically selected varying-mass necklaces')


def size_checks(fixtures):
    xs = cycle(fixtures['word41'])[3]
    ys = cycle((1,)*18+(13,))[3]
    low, high, value = min(xs), max(xs), ys[13]
    weight = F(373650880276295338040554328, 41764235687750836389722511011)
    require(low == F(163501538409219679187, 420491770248316829)
            and high == F(1774347281370148593565, 420491770248316829), 'size witness exact source extrema')
    require(low > F(779*27, 56), 'strict size hypothesis using proved rational lower bound on ln 2')
    require(value == F(416854949659, 985222181) and 0 < weight < 1
            and (1-weight)*low+weight*high == value, 'single target phase is a positive source average')


def oddpart(value):
    value = abs(F(value))
    if not value:
        return value
    n, d = value.numerator, value.denominator
    while n % 2 == 0:
        n //= 2
    while d % 2 == 0:
        d //= 2
    return F(n, d)


def step(value, m=3, b=1):
    raw = m*value+b
    require(raw > 0 and raw.denominator % 2, 'positive literal iterate with odd denominator')
    exponent = valuation(raw.numerator, 2)
    require(exponent >= 1, 'actual positive odd-step valuation')
    return raw/F(2)**exponent, exponent


def canonical(values):
    values = tuple(values)
    return min(values[i:]+values[:i] for i in range(len(values)))


def seeds(values):
    return {oddpart(a*x-y) for i, x in enumerate(values) for j, y in enumerate(values)
            for a in (1, 2) if i != j and a*x != y and oddpart(a*x-y) < max(values)}


def outputs(values, m=3, b=1, transient=True, starting=None):
    size, maximum = len(values), max(values)
    total = sum(step(x, m, b)[1] for x in values)
    result = set()
    for seed in seeds(values) if starting is None else starting:
        seen, path, exponents = {}, [], []
        value = seed
        horizon = 2*size if transient else size
        for _ in range(horizon+1):
            if not 0 < value < maximum:
                break
            if value in seen:
                pre = seen[value]
                target = path[pre:]
                word = exponents[pre:]
                require(cycle(word, m, b)[3] == target, 'candidate is a full literal first-return cycle')
                if pre and not transient:
                    break
                if 1 < len(target) < size or (len(target) == size > 1 and sum(word) == total):
                    result.add(canonical(target))
                break
            if len(path) == horizon:
                break
            seen[value] = len(path)
            path.append(value)
            value, exponent = step(value, m, b)
            exponents.append(exponent)
    return result


def closure_checks(fixtures):
    minus = cycle((1, 1, 1, 2, 1, 1, 4), 3, -1)[3]
    five13, five17 = cycle((1, 1, 5), 5)[3], cycle((1, 3, 3), 5)[3]
    require(canonical((5, 7)) in outputs(minus, 3, -1, False), 'ordinary minus descent')
    require(canonical(five17) in outputs(five13, 5, 1, False), 'ordinary same-count maximum reduction')
    require(canonical((1, 3)) in outputs(five17, 5, 1, False), 'ordinary multiplier-five period descent')
    require(not outputs((5, 7), 3, -1) and not outputs((1, 3), 5), 'least controls give no nontrivial output')
    require(seeds(five13) == set(map(F, (5, 7, 17, 25, 35, 53, 57)))
            and step(F(17), 5)[0] == 43 and F(43) not in seeds(five13), 'seed set not forward invariant')
    source17 = cycle(fixtures['word17'])[3]
    require(outputs(source17, transient=False) == {canonical(cycle(w)[3]) for w in ((1, 1, 3), (1, 2, 2))},
            'both literal smaller targets of rational period-seventeen source')
    for values in (minus, five13, five17, source17):
        for i in range(len(values)):
            require(seeds(values[i:]+values[:i]) == seeds(values), 'seed rule independent of source rotation')
    require(cycle((1, 1, 1, 2, 1, 1, 4), 3, 1)[3] == [-x for x in minus],
            'negative control is exact sign conjugate')

    initial = canonical(cycle(LONG)[3])
    queue, seen, edge_count, sinks, depth_max = deque([(initial, 0)]), {initial}, 0, 0, 0
    while queue:
        values, depth = queue.popleft()
        require(len(seen) <= 40, 'bounded certificate graph terminates within its declared cap')
        target_set = outputs(values)
        sinks += not target_set
        depth_max = max(depth_max, depth)
        for target in target_set:
            edge_count += 1
            require(len(target) == 15 and target[0].denominator == 2428309 and max(target) < max(values),
                    'graph edge is same-period full-conductor maximum decrease')
            if target not in seen:
                seen.add(target)
                queue.append((target, depth+1))
    require((len(seen), edge_count, sinks, depth_max) == (14, 13, 8, 4), 'complete transient descent graph')
    require({max(t) for t in outputs(initial)} == {F(n, 2428309) for n in (205971893, 219603221, 1376838233)},
            'three direct transient reductions')
    ternary = {oddpart(x+y-z) for i, x in enumerate(initial)
               for j in range(i, len(initial)) for y in [initial[j]]
               for k, z in enumerate(initial) if k not in (i, j) and x+y != z
               and oddpart(x+y-z) < max(initial)}
    require(len(ternary) == 1412 and all(s.denominator % 186793 == 0 for s in ternary),
            'ternary first test retains the obstruction factor in every seed')
    ternary_targets = outputs(initial, starting=ternary)
    require(len(ternary_targets) == 24 and all(len(t) == 15 for t in ternary_targets),
            'complete two-period ternary first test produces only same-period targets')

    for word, m, b, i, j, u, v, target_word in (
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 2, 0, F(1, 4), F(-1, 4), (1, 2)),
        ((1, 3, 3), 5, 1, 1, 2, F(1, 16), F(-1, 16), (1, 4)),
    ):
        size, total, _, values = cycle(word, m, b)
        k, a, _, ys = cycle(target_word, m, b)
        value, defect = u*values[i]+v*values[j], F(0)
        base, u0, v0 = value, u, v
        joint = lcm(size, k)
        eta = F(2)**(joint//size*total-joint//k*a)
        require(value in ys and eta != 1, 'nonproportional successful affine lift')
        for n in range(3*joint):
            require(value == u*values[(i+n) % size]+v*values[(j+n) % size]+defect,
                    'full affine forcing defect retained')
            next_value, f = step(value, m, b)
            defect = (m*defect+b*(1-u-v))/F(2)**f
            u, v = u*F(2)**(word[(i+n) % size]-f), v*F(2)**(word[(j+n) % size]-f)
            value = next_value
            if (n+1) % joint == 0:
                r = (n+1)//joint
                require((u, v, defect, value) == (eta**r*u0, eta**r*v0, (1-eta**r)*base, base),
                        'exact coefficient growth at joint return')


def conductor_checks():
    p, q, order, exponent = 186793, 2428309, 46698, 6228
    require(q == 13*p == 2**24-3**15, 'full denominator factorization')
    require(all(p % d for d in range(2, isqrt(p)+1)), 'conductor factor prime by complete trial division')
    require(order == 2*3*43*181 and pow(2, order, p) == 1, 'claimed multiplicative order divides exponent')
    require([pow(2, order//r, p) for r in (2, 3, 43, 181)] == [186792, 43048, 2428, 147601],
            'proper prime quotients exclude every smaller order')
    require(pow(2, exponent, p) == 3, 'exact discrete logarithm certificate')
    residues = [exponent*k % order for k in range(1, 15)]
    require(residues == [6228, 12456, 18684, 24912, 31140, 37368, 43596,
                         3126, 9354, 15582, 21810, 28038, 34266, 40494], 'all smaller-period exponent residues')
    require(3+q < 2**22 and all(a > 22*k for k, a in enumerate(residues, 1)),
            'all smaller periods excluded by exact size bound')
    minimum = min(abs(exponent*r % order+t*order-s)
                  for r in range(1, 15) for s in range(r, r+10) for t in (-1, 0, 1))
    require(minimum == 3109, 'all possible proper-arc dyadic cancellation gaps')
    values = cycle(LONG)[3]
    require(len(set(values)) == 15 and all(x > 0 and x.denominator == q for x in values),
            'literal primitive positive rational source')
    require(max(values) == F(2188171493, q) and 2*q*max(values) == 4376342986 < 2**33,
            'real bound excludes necessary cancellation gap')
    require(exponent*15 % order == 24 and 22*15 < 24+order, 'same-period target retains exponent sum')
    ys = cycle(SMALL)[3]
    require(ys == [F(n, 13) for n in (557, 421, 319, 485, 367)] and max(ys) < max(values),
            'smaller positive target after removing obstruction factor')


def alternate_checks():
    dat = coordinate((1, 1, 3))
    theta, ss = dat['theta'], dat['S']*2
    require(theta == Quad(8, -3, 6) and theta*ss[0] == Quad(10, 1, 6), 'norm-branch original forcing')
    altered = [theta*s/theta.conj() for s in ss]
    decoded = [s.b if dat['height'][i] == 1 else s.a for i, s in enumerate(altered)]
    residuals = [2**de*decoded[(i+1) % 8]-3**mu*decoded[i] for i, (mu, de) in enumerate(dat['ticks'])]
    require(decoded == [F(n, 5) for n in (-11, 2, 1, 62, 31, 8, 4, -22)]
            and residuals == [7, 0, F(59, 5), 0, -17, 0, F(-48, 5), 0], 'alternate divisor fails literal mixed-sign rows')
    require(step(F(3))[0]-3 == 2 and step(F(5))[0]-5 == -4, 'opposite integer defects without a fixed integer')
    for n in range(-1, 3):
        value = F(55+64*n)
        end = (27*value+19)/32
        require(end-value == -8-10*n and (end-value) % 10 == 2, 'fixed-cylinder return residue')
    u, v = F(257, 9), F(647, 9)
    require(33+F(5, 2)*(u-13) == v and 83-F(7, 5)*(v-33) == u,
            'continuous interpolation has exact shorter return')
    require(step(u, 5)[0] == v and step(v, 5)[0] == F(811, 9) != u,
            'continuous shorter return is not a literal orbit')
    for word, m, b, expected in (
        ((1, 2), 3, -1, 1), ((1, 1, 1, 2, 1, 1, 4), 3, -1, 139),
        ((1, 4), 5, 1, 7), ((1, 1, 5), 5, 1, 3), ((1, 3, 3), 5, 1, 3),
    ):
        bits = [bit for e in word for bit in [1]+[0]*(e-1)]
        length, ones = len(bits), sum(bits)
        minority = 0 if 2*ones > length else 1
        domain = not any(bits[i] == bits[(i+1) % length] == minority for i in range(length))
        balance = all(max(sum(bits[(i+j) % length] for j in range(r)) for i in range(length))
                      -min(sum(bits[(i+j) % length] for j in range(r)) for i in range(length)) <= 1
                      for r in range(1, length))
        require(domain == balance == (word == (1, 2)), 'desubstitution domain on named ordinary controls')
        mechanical = [((i+1)*ones)//length-(i*ones)//length for i in range(length)]
        start = mechanical.index(1)
        mechanical = mechanical[start:]+mechanical[:start]
        positions = [i for i, digit in enumerate(mechanical) if digit]
        target = tuple((positions[(i+1) % ones]-positions[i]) % length for i in range(ones))
        require(all(x.denominator == expected for x in cycle(target, m, b)[3]),
                'mechanical projection exact denominator')
    require(cycle((2,), 3, -1)[3] == [-1] and cycle((2,), 3, 1)[3] == [1],
            'defined control desubstitution changes sign and gives period one')


def run(fixtures):
    module_checks(fixtures)
    transport_checks()
    size_checks(fixtures)
    closure_checks(fixtures)
    conductor_checks()
    alternate_checks()
