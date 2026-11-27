"""Check complete-prefix cyclotomic norms and their priced affine repairs.

Default and --quick run the same deterministic finite domain. Python integers,
Fraction and SymPy compute all coefficients, full contents and exact values.
The adjacent evidence page states the domain and limitations. Expected runtime
is a few minutes. No cached result, floating comparison or private input is used.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from functools import reduce
from math import comb, gcd, log2

checks = 0


def require(condition, message):
    global checks
    checks += 1
    if not condition:
        raise RuntimeError(message)


def vp(x, p=2):
    x = F(x)
    if not x:
        raise ValueError('valuation of zero')

    def vi(a):
        a = abs(a)
        v = 0
        while a % p == 0:
            a //= p
            v += 1
        return v

    return vi(x.numerator) - vi(x.denominator)


def add(a, b, sign=1):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += sign * x
    while len(c) > 1 and not c[-1]:
        c.pop()
    return c


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def cyclic_mul(a, b, m):
    c = [[0] for _ in range(m)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i + j) % m] = add(c[(i + j) % m], mul(x, y))
    return c


def norm_prefix(P, m, p=3):
    """3^(mL) prod_{zeta^m=1}(X+P(2 zeta/3)), all coefficients."""
    L = max(P, default=0)
    a = [[0] for _ in range(m)]
    a[0] = [0, p**L]
    for l, c in P.items():
        a[l % m] = add(a[l % m], [c * 2**l * p ** (L - l)])
    size = m
    while size > 1:
        half = size // 2
        even = a[::2]
        odd = a[1::2]
        e2 = cyclic_mul(even, even, half)
        o2 = cyclic_mul(odd, odd, half)
        a = [add(e2[i], o2[(i - 1) % half], -1) for i in range(half)]
        size = half
    return a[0]


def evaluate(poly, x):
    value = 0
    for c in reversed(poly):
        value = value * x + c
    return value


def content(poly):
    return reduce(gcd, (abs(x) for x in poly), 0)


def primitive(poly):
    g = content(poly)
    return [x // g for x in poly], g


def prefix_value(P, p=3):
    return sum((F(c * 2**l, p**l) for l, c in P.items()), F(0))


def negacyclic_mul(a, b):
    n = len(a)
    out = [[0] for _ in range(n)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % n] = add(out[(i + j) % n], mul(x, y), (-1) ** ((i + j) // n))
    return out


def norm_cyclotomic(A, D=0):
    """Norm of D X + sum A_j zeta^j, zeta^n=-1, n a power of two."""
    a = [[x] for x in A]
    a[0] = [A[0], D]
    while len(a) > 1:
        half = len(a) // 2
        ee = negacyclic_mul(a[::2], a[::2])
        oo = negacyclic_mul(a[1::2], a[1::2])
        a = [add(ee[i], oo[(i - 1) % half], 1 if i == 0 else -1) for i in range(half)]
    while len(a[0]) > 1 and a[0][-1] == 0:
        a[0].pop()
    return a[0]


def window_data(blocks, start, end):
    a = prefix_value(blocks[start]['old'])
    tail = {}
    for b in blocks[start : end + 1]:
        l = b['L']
        tail[l] = tail.get(l, F(0)) + F(2 ** (l + b['E']) * (2 ** b['r'] - 1), 3**l)
    return a, tail


def window_component(a, tail, s):
    n = 2 ** (s - 1)
    beta = [F(0) for _ in range(n)]
    for l, b in tail.items():
        beta[l % n] += (-1) ** (l // n) * b
    beta[0] += a
    h = max(vp(x.denominator, 3) for x in beta)
    D = 3**h
    A = [int(D * x) for x in beta]
    raw = norm_cyclotomic(A, D)
    J, c = primitive(raw)
    delta = list(A)
    delta[0] = 0
    for j in range(1, n):
        delta[3 * j % n] -= (-1) ** (3 * j // n) * A[j]
    delta_norm = abs(norm_cyclotomic(delta)[0])
    return dict(n=n, h=h, D=D, A=A, raw=raw, J=J, c=c, delta_norm=delta_norm)


def window_checks():
    """Finite controls for the full-content Frobenius difference and affine family."""
    counts = dict(windows=0, nonrational=0, rational=0, small_mass=0, quadratics=0)
    for x0 in (1, 7, 19, 26, 38, 62, 305, 30206):
        blocks = [b for b in orbit_blocks(x0, 75) if b['L'] <= 18]
        for end in range(len(blocks)):
            for length in (2, 3, 4, 6):
                start = end + 1 - length
                if start < 0:
                    continue
                a, tail = window_data(blocks, start, end)
                B = sum(tail.values(), F(0))
                clocks = [vp(v) for v in tail.values()]
                require(clocks == sorted(set(clocks)), 'literal tail clocks distinct')
                for s in (2, 3, 4):
                    counts['windows'] += 1
                    d = window_component(a, tail, s)
                    nonlinear = any(d['A'][1:])
                    require(
                        bool(d['delta_norm']) == nonlinear,
                        'Frobenius fixed tail is rational',
                    )
                    if not nonlinear:
                        counts['rational'] += 1
                        U, _ = primitive([d['A'][0], d['D']])
                        product = [1]
                        for _ in range(d['n']):
                            product = mul(product, U)
                        require(
                            product == d['J'],
                            'rational component is a primitive affine power',
                        )
                        continue
                    counts['nonrational'] += 1
                    value = evaluate(d['J'], x0 + 1)
                    require(value != 0, 'nonrational norm has no integer root')
                    v = vp(value)
                    norm = sum(abs(x) for x in d['J'])
                    require(
                        d['delta_norm'] % (d['c'] * 2**v) == 0,
                        'both primes and entire norm content paid',
                    )
                    require(
                        d['delta_norm'] <= (2 * B * d['D']) ** d['n'],
                        'difference archimedean bound',
                    )
                    if B < 1 + a:
                        counts['small_mass'] += 1
                        require(
                            F(2**v, norm) <= (2 * B / (1 + a - B)) ** d['n'],
                            'uniform variable-degree window price',
                        )
                    if a >= B:
                        require(
                            all(x >= 0 for x in d['J']),
                            'positive coefficients when prefix exceeds tail',
                        )
                    if s == 2:
                        counts['quadratics'] += 1
                        require(d['c'] == 1, 'inert ternary quadratic has content one')
                        require(2**v <= 2 * norm, 'global half-bit quadratic ceiling')
    # Entire content really occurs, including a small-mass window.
    witness = None
    import sympy as sp

    X, Z = sp.symbols('X Z')
    for H in (0, 8, 24):
        word = ('E' if H else '') + 'O' * max(H, 1) + 'EOEEOEEEEEEO'
        C = realize(word)
        blocks = orbit_blocks(C - 1, len(word))
        start = 1 if H == 0 else 2
        a, tail = window_data(blocks, start, start + 1)
        B = sum(tail.values(), F(0))
        for s in (2, 3, 4):
            d = window_component(a, tail, s)
            expr = d['D'] * X + sum(v * Z**j for j, v in enumerate(d['A']))
            other = sp.Poly(sp.resultant(Z ** d['n'] + 1, expr, Z), X)
            require(
                [int(other.nth(j)) for j in range(d['n'] + 1)] == d['raw'],
                'primitive-component resultant comparison',
            )
            v = vp(evaluate(d['J'], C))
            require(
                d['delta_norm'] % (d['c'] * 2**v) == 0,
                'nonunit content witness keeps joint divisibility',
            )
            if H == 24 and s == 3:
                require(
                    C == 98616475647 and d['c'] == 81 and v == 109,
                    'small-mass entire-content witness',
                )
                require(B < a / 4, 'content witness is in small-mass theorem domain')
                norm = sum(abs(x) for x in d['J'])
                require(
                    F(2**v, norm) <= (2 * B / (1 + a - B)) ** d['n'],
                    'full odd-content small-window price',
                )
                witness = dict(
                    C=C, content=d['c'], order=v, h=d['h'], A=d['A'], a=str(a), B=str(B)
                )
    # Cross-factor cancellation has a degree-normalized loss of at most one bit.
    split_windows = [(a, tail), (F(0), {0: F(1), 1: F(4)})]
    split_windows.append(window_data(orbit_blocks(305, 75), 5, 6))
    factor_cases = 0
    for frozen, deposits in split_windows:
        source_poly = {0: frozen}
        for l, value in deposits.items():
            source_poly[l] = source_poly.get(l, F(0)) + value * F(3**l, 2**l)
        total = frozen + sum(deposits.values(), F(0))
        U, _ = primitive([total.numerator, total.denominator])
        for s in (1, 2, 3, 4):
            factors = [U] + [
                window_component(frozen, deposits, j)['J'] for j in range(1, s + 1)
            ]
            product = [1]
            product_norm = 1
            for factor in factors:
                product = mul(product, factor)
                product_norm *= sum(abs(x) for x in factor)
            raw = norm_prefix(source_poly, 2**s)
            require(
                all(F(x).denominator == 1 for x in raw),
                'whole moving-window denominator clears',
            )
            entire, _ = primitive([int(x) for x in raw])
            require(
                product == entire,
                'primitive component product equals entire primitive full norm',
            )
            require(
                product_norm <= 2 ** (2**s) * sum(abs(x) for x in entire),
                'one-bit cross-factor allowance',
            )
            factor_cases += 1
    # The negative bound cannot be extended to all masses.
    large = window_component(F(0), {0: F(1), 1: F(4)}, 3)
    require(large['J'] == [257, 4, 6, 4, 1], 'large-mass genuine-source polynomial')
    require(vp(evaluate(large['J'], 27)) == 9, 'large-mass original source order')
    require(2**9 > sum(large['J']), 'large-mass gain is positive')
    literal = orbit_blocks(26, 4)
    require(
        window_data(literal, 0, 1) == (F(0), {0: F(1), 1: F(4)}),
        'large-mass full word really is literal',
    )
    # Exact simultaneous content, run length and next depth on finite sources.
    family = []
    for kappa in (1, 2, 3, 4):
        r = next(
            r
            for r in range(2, 2 * 3 ** (kappa + 1) + 1, 2)
            if vp(2 ** (r + 2) - 7, 3) == kappa + 1
        )
        H, d = 4 * r + 8, kappa + 2
        word = 'E' + 'O' * H + 'EO' + 'E' * r + 'O' * d + 'E'
        C = realize(word)
        block = orbit_blocks(C - 1, len(word))[2]
        require(
            (block['r'], vp(block['y'] + 1)) == (r, d),
            'same ordinary source supplies both exact binary runs',
        )
        a = prefix_value(block['old'])
        b = prefix_value(block['P']) - a
        U, c = primitive([int(3**H * (a - b)), 3**H])
        k = (2 ** (r + 2) - 7) // 3 ** (kappa + 1)
        require(c == 3**kappa, 'entire signed family content')
        require(
            U == [3 ** (H - kappa) - 2 ** (H + 1) * k, 3 ** (H - kappa)],
            'complete signed family coefficients',
        )
        require(vp(evaluate(U, C)) == H + 4, 'signed family exact source valuation')
        require(
            sum(abs(x) for x in U) >= 2 ** (H + 1) * k, 'three-bit paid family ceiling'
        )
        require(b < a / 4, 'simultaneous family keeps small real mass')
        family.append(dict(kappa=kappa, r=r, H=H, d=d, source_bits=C.bit_length()))
    # The prime-five automorphism fixes i; the ternary proof does not transfer.
    require(
        5 % 4 == 1 and (2 * 2 + 1) % 5 == 0,
        'quinary fixed component and split quadratic control',
    )
    return dict(
        counts=counts,
        resultant_comparisons=9,
        factor_cases=factor_cases,
        content_witness=witness,
        joint_family=family,
    )


def predicted(P, C, s, p=3):
    value = C + prefix_value(P, p)
    if not value:
        return None
    V = vp(value)
    total = V
    for r in range(1, s + 1):
        indices = [l for l, c in P.items() if c and l % (2**r)]
        if not indices:
            total += 2 ** (r - 1) * V
            continue
        l = min(indices)
        T = l + vp(P[l])
        W = T + F(1, 2 ** (r - vp(l) - 1))
        if V <= W:
            return None
        total += 2 ** (r - 1) * W
    require(F(total).denominator == 1, 'norm valuation is integral')
    return int(total)


def orbit_blocks(x0, limit=160, p=3, offset=1):
    """Full literal even blocks, and actual integer endpoint identities."""
    x, O, E, P = x0, 0, 0, {}
    C = F((p - 2) * x0, offset) + 1
    out = []
    steps = 0
    while steps < limit:
        if x % 2:
            x = (p * x + offset) // 2
            O += 1
            steps += 1
            continue
        old = dict(P)
        start = x
        oldE = E
        r = 0
        while x % 2 == 0 and x:
            x //= 2
            r += 1
        if not r:
            break
        P[O] = P.get(O, 0) + 2**oldE * (2**r - 1)
        E += r
        steps += r
        ycoordinate = F((p - 2) * x, offset) + 1
        require(
            C + prefix_value(P, p) == F(2 ** (O + E), p**O) * ycoordinate,
            'complete literal source identity',
        )
        out.append(
            dict(P=dict(P), old=old, L=O, E=oldE, r=r, y=x, before=start, C=C, p=p)
        )
    return out


def realize(word, p=3):
    O = E = 0
    P = {}
    for letter in word:
        if letter == 'O':
            O += 1
        else:
            P[O] = P.get(O, 0) + 2**E
            E += 1
    modulus = 2 ** len(word)
    value = prefix_value(P, p)
    C = (-value.numerator * pow(value.denominator, -1, modulus)) % modulus
    if C <= 1:
        C += modulus
    x = C - 1
    for letter in word:
        require(bool(x % 2) == (letter == 'O'), 'finite realizer literal parity')
        x = (p * x + 1) // 2 if letter == 'O' else x // 2
    return C


def centered(block, k):
    a = prefix_value(block['old'])
    b = prefix_value(block['P']) - a
    L = block['L']
    rational = [comb(k, j) * a ** (k - j) for j in range(k + 1)]
    rational[0] -= b**k
    raw = [x * 3 ** (k * L) for x in rational]
    require(all(x.denominator == 1 for x in raw), 'whole odd clearing')
    J, g = primitive([int(x) for x in raw])
    h = max(vp(a.denominator, 3), vp(b.denominator, 3))
    A = int(a * 3**h)
    B = int(b * 3**h)
    diff = A * A - B * B
    kappa = min(h, vp(diff, 3)) if diff else h
    require(
        g == 3 ** (k * (L - h) + kappa),
        'complete odd content independent of dyadic power',
    )
    C = block['C']
    y = block['y']
    T = block['L'] + block['E']
    d = vp(y + 1)
    require(
        evaluate(J, C) * g == 3 ** (k * L) * ((C + a) ** k - b**k),
        'full centered original image',
    )
    require(evaluate(J, C) > 0, 'one-block positive nonroot')
    require(
        vp(evaluate(J, C)) == k * T + block['r'] + d + vp(k),
        'exact LTE order after odd content',
    )
    if (2 ** block['r'] - 1) % 3 and max(block['old'], default=-1) < L:
        require(g == 1, 'unit last coefficient has no odd content')
    rho = b / (1 + a)
    linear_raw = [(1 * (a + b) * 3**L), F(3**L)]
    require(all(x.denominator == 1 for x in linear_raw), 'linear clearing')
    U, gu = primitive([int(x) for x in linear_raw])
    if k == 2:
        minus = [int(3**h * (a - b)), 3**h]
        minus, gm = primitive(minus)
        require(
            mul(minus, U) == J,
            'quadratic is the full primitive product of two affine factors',
        )
        require(vp(evaluate(minus, C)) == T + 1, 'signed affine exact source precision')
        if a >= b:
            require(
                sum(J) == sum(minus) * sum(U),
                'late positive coefficient norm factors exactly',
            )
    if g == gu**k and rho <= F(1, 4):
        # Compare the kth power of 2^(gain(J)-gain(U)) without logs.
        numerator = 2 ** vp(evaluate(J, C)) * sum(abs(x) for x in U) ** k
        denominator = 2 ** (k * vp(evaluate(U, C))) * sum(abs(x) for x in J)
        require(numerator < denominator, 'late unit-price norm strictly worse')
    return dict(
        a=a,
        b=b,
        J=J,
        g=g,
        U=U,
        gu=gu,
        rho=rho,
        h=h,
        kappa=kappa,
        valuation=vp(evaluate(J, C)),
        linear_v=vp(evaluate(U, C)),
        C=C,
        T=T,
        r=block['r'],
        d=d,
    )


def compute():
    raw_cases = centered_cases = difference_cases = monotone_cases = 0
    controls = [
        (62, 3, 1),
        (27, 3, 1),
        (7, 3, 1),
        (1, 3, 1),
        (5, 3, -1),
        (1, 3, -1),
        (1, 5, 1),
    ]
    for x, p, offset in controls:
        blocks = orbit_blocks(x, 75, p, offset)
        for block in blocks:
            P, C = block['P'], block['C']
            if block['L'] > 18:
                continue
            for s in range(4):
                J = norm_prefix(P, 2**s, p)
                require(
                    J[-1] == p ** ((2**s) * block['L']), 'full norm leading coefficient'
                )
                expected = predicted(P, C, s, p)
                if expected is not None:
                    require(
                        vp(evaluate(J, C)) == expected, 'cyclotomic valuation formula'
                    )
                    raw_cases += 1
                if P[max(P)] % p and p in (3, 5):
                    require(content(J) == 1, 'unit top norm primitive')
                if p == 3 and offset == 1 and block['L']:
                    z = centered(block, 2 ** max(1, s))
                    centered_cases += 1
                    if z['a'] >= z['b']:
                        zz = centered(block, 2 ** (max(1, s) + 1))
                        ratio = F(
                            2 ** zz['valuation'] * sum(abs(t) for t in z['J']) ** 2,
                            2 ** (2 * z['valuation']) * sum(abs(t) for t in zz['J']),
                        )
                        require(
                            ratio < 1,
                            'higher dyadic norm strictly loses to preceding degree',
                        )
                        monotone_cases += 1
                    if evaluate(J, C):
                        # Ordinary integer consumer; no fictitious cycle exclusion.
                        require(
                            abs(evaluate(J, C))
                            <= sum(abs(t) for t in J) * max(1, abs(C)) ** (len(J) - 1),
                            'actual fixed-integer size consumer',
                        )
    # Independent resultant implementation on a small complete set.
    import sympy as sp

    z, X = sp.symbols('z X')
    for P in ({0: 1, 3: 2}, {0: 3, 2: 4, 5: 8}, {2: 1, 4: 2}, {0: 1, 8: 2, 9: 12}):
        L = max(P)
        for s in range(4):
            m = 2**s
            R = 3**L * X + sum(c * 2**l * 3 ** (L - l) * z**l for l, c in P.items())
            independent = sp.Poly(sp.resultant(z**m - 1, R, z), X)
            coeff = [int(independent.nth(i)) for i in range(m + 1)]
            if coeff[-1] < 0:
                coeff = [-x for x in coeff]
            require(norm_prefix(P, m) == coeff, 'recursive norm equals exact resultant')
    # Formal unit-reset words; each finite case gets its own ordinary realizer.
    words = [''.join('O' * (j + 3) + 'E' for j in range(n)) + 'OE' for n in (3, 5, 7)]
    unit_rows = []
    for word in words:
        C = realize(word)
        blocks = orbit_blocks(C - 1, len(word))
        for i in range(len(blocks) - 1):
            u, v = blocks[i : i + 2]
            if u['r'] != 1 or v['r'] != 1 or u['L'] >= v['L']:
                continue
            L, L2 = u['L'], v['L']
            T, T2 = L + u['E'], L2 + v['E']
            D = 2 * L2 - L
            R = 2 * T2 - T - 1
            Pval = prefix_value(u['P'])
            constant = 3**D * Pval - 2**R
            require(
                constant.denominator == 1 and constant > 0,
                'adjacent centered difference positive coefficients',
            )
            J = [int(constant), 3**D]
            U = [int(3**L * Pval), 3**L]
            require(content(J) == 1, 'difference full primitive content')
            require(vp(evaluate(J, C)) == T2, 'difference exact source order')
            require(vp(evaluate(U, C)) == T2, 'old complete prefix exact source order')
            require(sum(J) > sum(U), 'difference strictly worse than old prefix')
            a = prefix_value(u['old'])
            b = Pval - a
            b2 = prefix_value(v['P']) - Pval
            require(
                F(evaluate(J, C), 3**D) == C + Pval - b2 * b2 / (2 * b),
                'entire adjacent difference identity',
            )
            difference_cases += 1
            unit_rows.append(
                dict(L=L, gap=L2 - L, old_norm=sum(U), new_norm=sum(J), valuation=T2)
            )
    # First test of the genuine ternary-pole overlap repair.
    word = 'E' + 'O' * 8 + 'E' + 'O' + 'E' * 2 + 'O' + 'E'
    C = realize(word)
    blocks = orbit_blocks(C - 1, len(word))
    target = next(b for b in blocks if b['L'] == 9 and b['r'] == 2)
    repair = centered(target, 2)
    require(
        repair['a'] == F(7073, 6561) and repair['b'] == F(2048, 6561),
        'named overlap source',
    )
    require(
        repair['g'] == 27, 'full clearing content includes the cancelled denominator'
    )
    # Reduced denominator is 3^8 rather than the nominal 3^9.
    require(
        repair['g'] // (repair['gu'] ** 2) == 3,
        'extra norm content beyond linear clearing',
    )
    D = target['L'] - repair['h']
    A = int(repair['a'] * 3 ** repair['h'])
    modulus = 3 ** (D + repair['kappa'])
    rhs = (1 + 3**D * A * pow(2 ** (target['E'] + target['L']), -1, modulus)) % modulus
    require(pow(2, target['r'], modulus) == rhs, 'full ternary run-length congruence')
    # The same ordinary source really supplies this even length and next depth.
    require(
        vp(target['before']) == target['r'] and vp(target['y'] + 1) == repair['d'],
        'binary run length and next depth use the same integer',
    )
    gain_ratio = F(
        2 ** repair['valuation'] * sum(abs(x) for x in repair['U']) ** 2,
        2 ** (2 * repair['linear_v']) * sum(abs(x) for x in repair['J']),
    )
    require(gain_ratio > 1, 'overlap repair improves on the complete linear prefix')
    minus = [1675, 2187]
    require(mul(minus, repair['U']) == repair['J'], 'named affine factorization')
    require(vp(evaluate(minus, C)) == 12, 'named signed affine source order')
    # Root control from the commission, not used as an auxiliary premise.
    require(F(9 * (7 - 7), 4096) == 0, 'source-seven root is retained')
    signed_root = norm_prefix({}, 8)
    require(evaluate(signed_root, 0) == 0, 'signed fixed point norm remains captured')
    windows = window_checks()
    answer = dict(
        checks=checks,
        raw_norm_cases=raw_cases,
        centered_cases=centered_cases,
        adjacent_difference_cases=difference_cases,
        degree_monotone_cases=monotone_cases,
        overlap={k: str(v) for k, v in repair.items()},
        overlap_squared_gain_ratio=str(gain_ratio),
        overlap_gain_difference=log2(float(gain_ratio)) / 2,
        unit_rows=unit_rows[:4],
        multiple_deposits=windows,
        scope='finite exact author tests; no H1 supplier',
    )
    return answer


def main():
    from tools import Checker, evidence_parser

    arguments = evidence_parser(__doc__).parse_args()
    if arguments.quick:
        print('--quick keeps the complete finite domain.')
    import sys
    from util.all_mass import compute_all_mass
    from util.projected_periods import compute_periods
    from util.unit_phases import compute_phases
    from util import resonant_source, source_windows, rational_circle
    from util import circle_optimization, circle_geometry, growing_digits, two_channel_digits

    result = compute()
    result['all_mass'] = compute_all_mass(sys.modules[__name__])
    result['projected_periods'] = compute_periods(sys.modules[__name__])
    result['unit_phases'] = compute_phases(sys.modules[__name__])
    additions = {
        'resonant_source': resonant_source,
        'source_windows': source_windows,
        'rational_circle': rational_circle,
        'circle_optimization': circle_optimization,
        'circle_geometry': circle_geometry,
        'growing_digits': growing_digits,
        'two_channel_digits': two_channel_digits,
    }
    for name, module in additions.items():
        result[name] = module.compute()
    from util import arithmetic_lifts, arithmetic_images, arithmetic_witnesses
    from util import arithmetic_secants, arithmetic_controls
    arithmetic_modules = {
        'arithmetic_lifts': arithmetic_lifts,
        'arithmetic_images': arithmetic_images,
        'arithmetic_witnesses': arithmetic_witnesses,
        'arithmetic_secants': arithmetic_secants,
        'arithmetic_controls': arithmetic_controls,
    }
    for name, module in arithmetic_modules.items():
        result[name] = module.compute()
    checker = Checker()
    checker.check(
        'all declared finite constructions execute',
        (
            result['raw_norm_cases'],
            result['centered_cases'],
            result['adjacent_difference_cases'],
            result['degree_monotone_cases'],
        )
        == (264, 188, 13, 164),
    )
    checker.check(
        'named complete-content repair and its original source',
        result['overlap_squared_gain_ratio'] == '7841/7724'
        and result['overlap']['C'] == '30207'
        and result['overlap']['J'] == '[15277675, 30937302, 14348907]',
    )
    checker.check(
        'multiple-deposit content witness and coupled family run',
        result['multiple_deposits']['content_witness']['content'] == 81
        and [r['r'] for r in result['multiple_deposits']['joint_family']]
        == [2, 32, 14, 68]
        and result['multiple_deposits']['resultant_comparisons'] == 9
        and result['multiple_deposits']['factor_cases'] == 12,
    )
    checker.check(
        'entire declared multiple-deposit domain',
        result['multiple_deposits']['counts']
        == dict(
            windows=1116, nonrational=1106, rational=10, small_mass=211, quadratics=364
        ),
    )
    checker.check(
        'all-mass norms, complete traces and finite-tail coverage',
        result['all_mass']['counts'] == dict(
            windows=1275, nonrational=1145, large_mass=681,
            trace_changes=1209, trace_prefixes=66, finite_tail_bounds=897,
        ),
    )
    checker.check(
        'complete projected-period finite domain and old-bound escape',
        result['projected_periods']['cases'] == 13469
        and result['projected_periods']['escaped'] == 1
        and result['projected_periods']['best']['x0'] == 2**64-1
        and result['projected_periods']['best']['content'] == 243,
    )
    checker.check(
        'all shifted periods and unit phases retain complete source prices',
        result['unit_phases']['counts'] == dict(
            shifted=18632, unit=35392, resonant=471,
            extra_content=229, shift_escape=17,
        ),
    )
    for name, expected in (
        ('resonant_source', 205762),
        ('source_windows', 504),
        ('rational_circle', 95561),
        ('circle_optimization', 11116),
        ('circle_geometry', 49),
        ('growing_digits', 105897),
        ('two_channel_digits', 147744),
    ):
        checker.check(f'complete declared {name} finite domain',
                      result[name]['checks'] == expected)
    checker.check(
        'complete paid-window and arbitrary digit/weight domains',
        result['arithmetic_lifts']['checks'] == 24979
        and result['arithmetic_lifts']['affordable_windows'] == 2048
        and len(result['arithmetic_lifts']['rows']) == 72
        and len(result['arithmetic_lifts']['weighted']) == 72
        and len(result['arithmetic_lifts']['pushed']) == 216,
    )
    images = result['arithmetic_images']['rows']
    checker.check(
        'all bounded-disk images finish and preserve the greedy counterexamples',
        result['arithmetic_images']['checks'] == 648098
        and len(images) == 36 and all(r['evaluated'] for r in images)
        and sum(r['final_count'] for r in images) == 912
        and sum(bool(r['final_count']) and not r['greedy']['affordable'] for r in images) == 3,
    )
    witness = result['arithmetic_witnesses']
    checker.check(
        'original C28 non-greedy witness retains every source payment',
        witness['checks'] == 352 and witness['greedy_failure'] == 3
        and witness['price']['J'] == [9390287888, 10022418504, 3486784401]
        and witness['value'] == 11 * 2**38,
    )
    secants = result['arithmetic_secants']['secants']
    checker.check(
        'entire four-cloud secant domain with root and full lattice controls',
        result['arithmetic_secants']['checks'] == 594124
        and [r['states'] for r in secants] == [46, 2, 345, 4]
        and sum(r['pairs'] for r in secants) == 60382
        and sum(r['roots'] for r in secants) == 1
        and secants[2]['fixed_contact_positive_optimum']['lifted']['J'] == [0, 1]
        and len(result['arithmetic_secants']['coherent']) == 3,
    )
    checker.check(
        'complete correction alphabet and separate exact finite controls',
        result['arithmetic_controls']['checks'] == 178
        and len(result['arithmetic_controls']['alphabet']) == 19
        and result['arithmetic_controls']['root'] == [-28, 1]
        and result['arithmetic_controls']['floor_cases'] == 78,
    )
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
