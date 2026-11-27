"""Complete block kernels, retained mixed classes, and exact affine minima.

All sources and integer kernels are rebuilt. The eight minima concern the
declared RAW Euclidean metrics on one affine class, before formal division.
The sphere enumeration is exhaustive; exceeding its branch cap is a failure.
No primitive-price optimum or cofinal H1 estimate is inferred.
"""
from itertools import product
from math import gcd, isqrt

from flint import fmpq_mat
from common import (require, fmpq, fmpq_poly, fmpz_mat, source, contacts,
                    contact, rows, pair, combine, kernel, image, price,
                    v2, same_lattice, dot, orthogonalize)
from boundary import data, prefix, orbit, bezout_boundary
from cross_section import Z, divide, determinant, grade, cross_lattice
from selected_geometry import forms

CONTEXTS = {}


def matrix_rows(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())]


def context(fix, carry=None):
    key = tuple(str(fix[k]) for k in ('start', 'localstart', 'a', 'E', 'n', 'N'))
    key += tuple(carry or [])
    if key in CONTEXTS:
        return CONTEXTS[key]
    n, N, a, E = (fix[k] for k in ('n', 'N', 'a', 'E'))
    start, local = int(fix['start']), int(fix['localstart'])
    F = source(local, N)[0]
    if carry:
        bn, bN = carry
        shift = n-bn
        require(N-bN == shift, 'declared old-carry grade and order shift agree')
        bs = [tuple(Z**shift*p for p in U) for U in contacts(F, bn, bN)]
    else:
        bs = contacts(F, n, N)
    HH, obs = prefix(start, local, a, E, n, N, bs)
    _, _, es, _ = orbit(local, N)
    c = dict(n=n, N=N, a=a, E=E, start=start, local=local, F=F, bs=bs,
             obs=obs, HH=HH, g=n+a, originalF=source(start, a+N)[0],
             floor=a+E+N+es[N-n])
    c['forms'] = forms(c)
    c['h'] = gcd(*(int(U[0][0]) for U in bs))
    for U in obs:
        contact(U, c['originalF'], n+a, N+a)
    if a:
        d = 24
        A = fmpq_poly([F[i] for i in range(d, 2*d)])
        B = fmpq_poly([F[i] for i in range(2*d, 3*d)])
        base = A-B*Z**d, A+(A*A-B)*Z**d
        residual = base[0]*F-base[1]
        m = next(i for i, x in enumerate(residual) if x)
        explicit, _ = bezout_boundary(F, d, N)
        scale = divide(-determinant(base, explicit), Z**m)[0]
        V = tuple(p/scale for p in explicit)
        old = tuple(Z**(N-m)*p for p in base)
        require(determinant(base, V) == -Z**m, 'normalized full cross pair')
        if n < grade(old):
            cross_bs, _, _ = cross_lattice(base, V, old, m, n)
            same_lattice(cross_bs, bs, n)
        c['cross'] = base, V, old, m
    CONTEXTS[key] = c
    return c


def constraints(c, t):
    _, aa, ff, nu, _ = c['forms']
    r, s, j = (t[k] for k in ('r', 's', 'j'))
    eq = [[*ff, -3**(r+s), 0, 0], [*nu, 0, -2**(j+1), 0],
          [*aa, 0, 0, -3**(s+1)]]
    target = [0, 2**j, 3**s]
    if t.get('jet') is not None:
        for u, value in enumerate(t['jet']):
            eq.append([*[int(U[0][u]) for U in c['bs']], 0, 0, 0])
            target.append(value)
    if t.get('odd'):
        require(c['h'] > 0, 'nonzero complete leading ideal for odd class')
        eq = [[*row, 0] for row in eq]
        eq.append([*[int(U[0][0])//c['h'] for U in c['bs']], 0, 0, 0, -2])
        target.append(1)
    return eq, target


def witness(c, t, w):
    coeff = w['basis_coefficients']
    require(len(coeff) == len(c['bs']), 'complete coefficient-lattice coordinate vector')
    local = combine(coeff, c['bs'])
    require([int(x) for x in local[0]] == w['raw_local_Q'] and
            [int(x) for x in local[1]] == w['raw_local_R'], 'full raw local polynomial lift')
    raw = combine(coeff, c['obs'])
    rawrow = rows([raw], c['g'])[0]
    formal = gcd(*rawrow)
    expected_formal = w.get('formal_content', w.get('formal_content_removed'))
    require(formal == int(expected_formal), 'formal coefficient content separately retained')
    primitive = [x//formal for x in rawrow]
    expected = w['coefficient_row']
    require(primitive == expected or [-x for x in primitive] == expected,
            'complete primitive original coefficient row, up to overall sign')
    out = pair(expected, c['g'])
    contact(out, c['originalF'], c['g'], c['N']+c['a'])
    measured = price(out, c['g'], c['start']+1)
    require(measured == w['measured'], 'exact original value, complete image content and margin')
    norm = sum(abs(x) for x in expected)
    require(norm == int(w.get('norm', w.get('full_norm'))) and
            norm.bit_length() == w.get('norm_bits', w.get('full_norm_bits')),
            'full coefficient norm and bit length')
    guarantee = c['floor']-v2(measured['image_content'])-sum(
        abs(x) for x in measured['primitive_image']).bit_length()
    require(guarantee == w['guaranteed_margin'] and measured['margin'] == w['actual_margin'],
            'actual and common-floor prices kept distinct')
    g0, aa, ff, nu, delta = c['forms']
    r, s, j = (t[k] for k in ('r', 's', 'j'))
    require(sum(x*y for x, y in zip(ff, coeff)) % 3**(r+s) == 0 and
            sum(x*y for x, y in zip(aa, coeff)) % 3**(s+1) == 3**s and
            sum(x*y for x, y in zip(nu, coeff)) % 2**(j+1) == 2**j,
            'all normalized original binary and ternary constraints')
    require(measured['raw_value_v2']+v2(formal) == v2(g0*delta)+c['a']+c['E']+j,
            'exact raw original-value valuation')
    if t.get('jet') is not None:
        require([int(local[0][i]) for i in range(len(t['jet']))] == t['jet'], 'fixed full jet')
    if t.get('odd'):
        require(int(local[0][0]) % c['h'] == 0 and (int(local[0][0])//c['h']) % 2 == 1,
                'complete odd leading-coefficient class')
    if 'cross' in c:
        base, V, old, m = c['cross']
        P = divide(determinant(base, local), Z**m)
        K = divide(local[0]+P*V[0], old[0])
        require(local == tuple(-P*V[i]+K*old[i] for i in range(2)),
                'complete cross-polynomial reconstruction including excess-grade cancellation')
        require(all(x.denominator == 1 for x in P), 'integral full cross polynomial')
        if 'cross_P' in w:
            require(P == fmpq_poly([fmpq(x) for x in w['cross_P']]) and
                    K == fmpq_poly([fmpq(x) for x in w['cross_K']]), 'retained full cross coordinates')
    return raw


def dual(c, t):
    eq, target = constraints(c, t)
    y = [fmpq(x) for x in t['dual']]
    require(all(dot(y, [row[j] for row in eq]).denominator == 1 for j in range(len(eq[0]))),
            'infeasibility dual is integral on every complete variable column')
    value = dot(y, target)
    require(value.denominator != 1 and value == fmpq(t['target_residue']),
            'infeasibility dual excludes the exact mixed-class target')


def complete_cvp(target, basis, cap=100000):
    """Enumerate the full exact sphere below the retained witness norm."""
    rank = len(basis)
    if not rank:
        return dot(target, target), dot(target, target)
    gram = fmpq_mat([[dot(x, y) for y in basis] for x in basis])
    alpha = fmpq_mat([[dot(target, x) for x in basis]])*gram.inv()
    orth = orthogonalize(basis)
    ds = [dot(v, v) for v in orth]
    mus = [[dot(basis[j], orth[i])/ds[i] for i in range(rank)] for j in range(rank)]
    projection = [sum(alpha[0, i]*basis[i][j] for i in range(rank)) for j in range(len(target))]
    perp2 = dot([x-y for x, y in zip(target, projection)],
                [x-y for x, y in zip(target, projection)])
    best = dot(target, target)-perp2
    zs = [0]*rank
    count = 0

    def visit(i, partial):
        nonlocal best, count
        if i < 0:
            row = [target[j]-sum(zs[u]*basis[u][j] for u in range(rank)) for j in range(len(target))]
            require(dot(row, row) == partial+perp2, 'exact sphere norm identity')
            best = min(best, partial)
            return
        budget = best-partial
        if budget < 0:
            return
        center = alpha[0, i]+sum((alpha[0, j]-zs[j])*mus[j][i] for j in range(i+1, rank))
        p, q = int(center.numerator), int(center.denominator)
        bound = budget/ds[i]*q*q
        root = isqrt(int(bound.numerator)//int(bound.denominator))
        low, high = -(-(p-root)//q), (p+root)//q
        require(count+max(0, high-low+1) <= cap, 'complete sphere cap; refusal never certifies a minimum')
        for z in sorted(range(low, high+1), key=lambda z: abs(q*z-p)):
            count += 1
            require(count <= cap, 'complete recursive sphere cap')
            zs[i] = z
            visit(i-1, partial+(center-z)**2*ds[i])

    visit(rank-1, fmpq(0))
    return best+perp2, perp2


def exact_minimum(c, t):
    raw = witness(c, t, t['witness'])
    equations, _ = constraints(c, t)
    k = len(c['bs'])
    null = [row[:k] for row in kernel(equations, len(equations[0]))]
    require(len(null) == k-len(t['jet'] or []), 'entire homogeneous mixed-class kernel')
    g0 = c['forms'][0]
    odd = (g0//2**v2(g0))*3**(t['r']+t['s'])
    w = t['weight']
    wc, wi = (1, 0) if w is None else (2**max(0, -w), 2**max(0, w))

    def metric(U):
        im = image(U, c['g'])
        require(all(x % odd == 0 for x in im), 'known original odd divisor in the entire metric lattice')
        return [wc*x for x in rows([U], c['g'])[0]]+[wi*(x//odd) for x in im]

    mat = fmpz_mat([metric(combine(row, c['obs'])) for row in null])
    red, transform = mat.lll(transform=True)
    require(red == transform*mat and abs(transform.det()) == 1, 'complete unimodular metric reduction')
    value, perp = complete_cvp(metric(raw), matrix_rows(red))
    require(value == fmpq(t['minimum_metric2']) == dot(metric(raw), metric(raw)),
            'retained witness attains the exact raw Euclidean affine minimum')
    require(perp == fmpq(t['perpendicular2']), 'fixed-jet perpendicular part independently reconstructed')
    if c['a'] == 0 and t['weight'] == 0 and t['jet'] == [1, 0, 0]:
        require(2**48 <= perp < 2**49 and value > 2**104,
                'rational perpendicular cost is much smaller than the exact integral phase here')


def sphere_controls():
    # Unimodular shears of rectangular lattices retain a separately known
    # coordinatewise minimum, including a nonzero perpendicular remainder.
    for rank in range(1, 5):
        basis = [[(i+2)*int(i == j) for j in range(rank)]+[0] for i in range(rank)]
        for i in range(1, rank):
            basis[i] = [x+y for x, y in zip(basis[i], basis[i-1])]
        for sign in (-1, 1):
            target = [fmpq(sign*(5*i+7), 3) for i in range(rank)]+[fmpq(7, 5)]
            expected = target[-1]**2
            for i in range(rank):
                quotient = target[i]/(i+2)
                low = int(quotient.numerator)//int(quotient.denominator)
                expected += min((target[i]-(i+2)*z)**2 for z in (low, low+1))
            result, perp = complete_cvp(target, basis)
            require(result == expected and perp == target[-1]**2,
                    'exact sphere agrees with the independent rectangular-lattice minimum')


def block(c, n, N, s, r):
    require((c['n'], c['N']) == (n+s, N+r) and 1 <= s <= r, 'complete block domain')
    F, bs = c['F'], c['bs']
    jet_eq = [[int(U[0][j]) for U in bs] for j in range(s)]
    zerojet = [combine(row, bs) for row in kernel(jet_eq, len(bs))]
    divided = [tuple(fmpq_poly(p.coeffs()[s:]) for p in U) for U in zerojet]
    old = contacts(F, n, N+r-s)
    same_lattice(divided, old, n)
    for Q, R in bs:
        P, q = fmpq_poly(Q.coeffs()[:s]), fmpq_poly(Q.coeffs()[s:])
        for m in range(n, N+r-s):
            left = sum(q[i]*(F[m-i] if m >= i else 0) for i in range(n+1))
            right = -sum(P[j]*F[m+s-j] for j in range(s))
            require(left == right, 'every full inhomogeneous block equation')
        expected_R = fmpq_poly((P*F).coeffs()[:n+s])+Z**s*fmpq_poly((q*F).coeffs()[:n])
        require(R == expected_R, 'full block remainder reconstruction')
    return old


def small_jet_count(c, t):
    eq, _ = constraints(c, dict(t, jet=[1, 0, 0], odd=False))
    mat = fmpz_mat(eq).transpose().hnf()
    rank = len(eq)
    inverse = fmpq_mat([[int(mat[i, j]) for j in range(rank)] for i in range(rank)]).inv()
    feasible = 0
    for q0, q1, q2 in product((1, 3), range(-3, 4), range(-3, 4)):
        target = [0, 2**t['j'], 3**t['s'], q0, q1, q2]
        coeff = fmpq_mat([target])*inverse
        feasible += all(x.denominator == 1 for x in coeff.entries())
    return feasible


def run():
    sphere_controls()
    assets = data('block_phases.json')
    require(len(assets['changing_directions']) == 20, 'complete changing-direction witness domain')
    for rec in assets['changing_directions']:
        c, w = context(rec['fixture']), rec['witness']
        t = dict(w, odd=rec['leading_ideal'] is not None)
        witness(c, t, w)
        require(bool(w['raw_local_Q'][0]), 'changing-direction witness has no inherited z shift')
        if rec['leading_ideal'] is not None:
            require(c['h'] == int(rec['leading_ideal']), 'full leading ideal')
        previous = dict(rec['fixture'], n=c['n']-1, N=c['N']-1)
        block(c, previous['n'], previous['N'], 1, 1)
    exact_count = obstruction_count = 0
    for rec in assets['blocks']:
        c = context(rec['fixture'])
        if rec['label'] == 'wide':
            aa = c['forms'][1]
            require(all((a+sum(int(U[0][i]) for i in range(3))) % 3 == 0
                        for a, U in zip(aa, c['bs'])), 'entire wide normalized image and jet relation modulo three')
        old = block(c, c['n']-3, c['N']-3, 3, 3)
        J = fmpz_mat([[int(U[0][j]) for j in range(3)] for U in c['bs']]).hnf()
        jr = [row for row in matrix_rows(J) if any(row)]
        require(jr == rec['block']['jet_basis'] and len(old) == rec['block']['old_rank'] and
                len(c['bs']) == rec['block']['new_rank'], 'complete block jet image and ranks')
        hs = []
        for i in range(1, 4):
            mid = contacts(c['F'], c['n']-3+i, c['N']-3+i)
            hs.append(gcd(*(int(U[0][0]) for U in mid)))
        require(hs == rec['block']['diagonal_ideals'] and
                abs(int(fmpz_mat(jr).det())) == hs[0]*hs[1]*hs[2] == int(rec['block']['jet_index']),
                'whole diagonal jet index product')
        for t in rec['trials']+rec['infeasible_small_jets']:
            if t['feasible']:
                witness(c, t, t['witness'])
            else:
                dual(c, t)
                obstruction_count += 1
        require(small_jet_count(c, rec['trials'][0]) == rec['feasible_small_jet_count'],
                'entire declared small-jet box feasibility count')
        for t in rec['exact']:
            exact_minimum(c, t)
            exact_count += 1
    require((exact_count, obstruction_count) == (8, 67), 'all declared exact minima and modular obstructions')
    for rec in assets['integer_blocks']:
        carry = rec.get('unshifted_grade_order') if rec.get('label') == 'first_rank_two_carry' else None
        c = context(rec['fixture'], carry)
        require(c['start'] == int(assets['source_realizer']), 'same original integer throughout every block and repair')
        require(len(c['bs']) == rec['rank'] and c['h'] == int(rec['leading_ideal']), 'full declared family rank and leading ideal')
        t = rec['selected']
        witness(c, t, t['witness'])
        if 'time' in rec:
            x = c['start']
            for _ in range(rec['time']):
                x = (3*x+1)//2 if x % 2 else x//2
            require(v2(x+1) == rec['depth'], 'exact deep-anchor depth on the same positive integer')
        if 'block' in rec:
            b = rec['block']
            old = block(c, b['previous_grade'], b['previous_order'], b['grade_increment'], b['order_increment'])
            require(not old, 'whole strengthened old correction lattice is zero')
            repair = b['extra_grade_repair']
            for extra in range(repair['extra_grade']+1):
                basis = contacts(c['F'], b['previous_grade'], b['strengthened_old_order']-extra)
                rank = fmpz_mat([image(U, b['previous_grade']) for U in basis]).rank() if basis else 0
                require((rank == 2) == (extra == repair['extra_grade']), 'first extra grade with rank-two old carry image')
        if 'z_order' in rec:
            U = pair(t['witness']['coefficient_row'], c['g'])
            shift = min(i for p in U for i, x in enumerate(p) if x)
            require(shift == rec['z_order'], 'complete inherited z order')
            stripped = tuple(fmpq_poly(p.coeffs()[shift:]) for p in U)
            contact(stripped, c['originalF'], c['g']-shift, c['N']-shift)
            require(price(stripped, c['g']-shift, c['start']+1)['margin'] == t['witness']['actual_margin'],
                    'stripping inherited padding preserves primitive actual price')
