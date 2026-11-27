"""Author replays of exact image, multiplier and division certificates.

No cached success field is trusted. Every image preimage, maximal-minor
index and native derivative obstruction is recomputed from exact inputs.
"""

from __future__ import annotations

import gzip
import itertools
import json
import math
from pathlib import Path

import flint
from util.algebra import cramer, log2int, setup, val, word

HERE = Path(__file__).resolve().parents[1] / 'assets'
BASE = Path(__file__).resolve().parents[3]

P = flint.fmpz_poly
Y = P([0, 1])


def require(test, message):
    if not test:
        raise AssertionError(message)


def value(p, L, s=9):
    return sum(int(p[j]) * 8**j * s ** (L - j) for j in range(p.degree() + 1))


def minor_gcd(rows):
    r = len(rows)
    g = 0
    for cols in itertools.combinations(range(len(rows[0])), r):
        g = math.gcd(g, int(flint.fmpz_mat([[a[j] for j in cols] for a in rows]).det()))
    return g


def replay(n, L, name='tm', Mnew=None):
    M, eps, u, c = setup(name, n)
    if Mnew is not None:
        M = Mnew
        eps = word(name, M + 2 * n + 2)
        C = [0]
        for digit in eps:
            C.append(C[-1] + digit)

        def u(h):
            return h * (h - 1) // 2 + C[M + h] - C[M]

        c0 = n // 2 + 1
        c = c0 + int((eps[M - c0], eps[M + 1 - c0]) == (1, 0))
    suffix = '' if Mnew is None else f'_M{M}'
    d = json.loads((HERE / f'unit_{name}_{n}_{L}_{c}{suffix}_witness.json').read_text())
    require(
        d['parameters'] == dict(name=name, n=n, M=M, c=c, L=L),
        'fixed native parameters',
    )
    cols = list(range(c, 2 * n + 1))
    polynomials = []
    images = []
    for coefficients, image in zip(d['image_preimages'], d['image_basis'], strict=True):
        require(len(coefficients) == len(cols) * (L + 1), 'all coefficient positions')
        R = [P(coefficients[j * (L + 1) : (j + 1) * (L + 1)]) for j in range(len(cols))]
        require(
            all(
                sum((Y ** u(i - k) * p for k, p in zip(cols, R)), P()) == 0
                for i in range(1, n + 1)
            ),
            'all original polynomial equations',
        )
        image = list(map(int, image))
        require(image == [value(p, L) for p in R], 'full image clearing')
        polynomials.append(R)
        images.append(image)
    require(len(images) == len(cols) - n, 'full kernel rank')
    index = minor_gcd(images)
    require(str(index) == d['index'], 'primitive exterior index')
    pivot = cramer(list(range(1, n + 1)), cols[:n] + [cols[n]], u)[-1]
    require(value(pivot, pivot.degree()) != 0, 'full rational row rank')
    odds = [r for r in images if r[n] % 2]
    require(bool(odds), 'target odd image')
    best = min(odds, key=lambda r: max(map(abs, r)))
    require(
        max(map(abs, best)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n),
        'complete paid size',
    )
    if name == 'p10':
        require(max(map(abs, best)) < 2**294, 'stated period-ten odd upper certificate')
    tail_exponents = [u(n + 1 - k) for k in cols]
    top = max(tail_exponents)
    floor = 3 * u(1 - c)
    tail = sum(x * 8**a * 9 ** (top - a) for x, a in zip(best, tail_exponents))
    require(
        tail % 2**floor == 0 and (tail // 2**floor) % 2 == 1,
        'exact first-tail character',
    )
    require(
        all(x * 8**a % 2**floor == 0 for x, a in zip(best, tail_exponents)),
        'every intermediate tail floor',
    )
    coefficients = d['odd_polynomial']['coefficients']
    require(len(coefficients) == len(cols) * (L + 1), 'complete odd polynomial')
    odd_polynomial = [
        P(coefficients[j * (L + 1) : (j + 1) * (L + 1)]) for j in range(len(cols))
    ]
    require(
        all(
            sum((Y ** u(i - k) * a for k, a in zip(cols, odd_polynomial)), P()) == 0
            for i in range(1, n + 1)
        ),
        'odd polynomial rows',
    )
    rr = [value(a, L) for a in odd_polynomial]
    require(
        rr == list(map(int, d['odd_polynomial']['specialization'])),
        'odd polynomial evaluation',
    )
    require(
        rr[n] % 2 and max(map(abs, rr)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n),
        'paid odd polynomial certificate',
    )
    if n == 6 and L == 45:
        complete_degree45(d, cols, u)
    print(
        json.dumps(
            dict(
                check='image',
                name=name,
                n=n,
                M=M,
                L=L,
                c=c,
                index=str(index),
                best_odd_bits=log2int(max(map(abs, best))),
            )
        ),
        flush=True,
    )
    return cols, polynomials, images, u


def complete_degree45(data, columns, exponent):
    """Certify full integral generation, not just two polynomial relations."""
    degree = 45
    width = len(columns) * (degree + 1)
    equations = []
    for i in range(1, 7):
        powers = [exponent(i - k) for k in columns]
        for total in range(min(powers), max(powers) + degree + 1):
            row = [0] * width
            for j, power in enumerate(powers):
                if 0 <= total - power <= degree:
                    row[j * (degree + 1) + total - power] = 1
            if any(row):
                equations.append(row)
    # A rank lower bound modulo a prime, plus two independent exact null vectors,
    # fixes the rational nullity at two. Exterior content one fixes saturation.
    require(
        flint.nmod_mat(equations, 1000003).rank() == width - 2,
        'degree-45 rational nullity two',
    )
    coefficient_basis = data['image_preimages']
    require(minor_gcd(coefficient_basis) == 1, 'degree-45 coefficient saturation')
    constant_matrix = flint.fmpz_mat(
        [[r[j * 46] for j in [6, 7]] for r in coefficient_basis]
    )
    expected = 32327699032050248409253
    require(
        abs(int(constant_matrix.det())) == expected, 'degree-45 free constant index'
    )
    larger = json.loads((HERE / 'residual_tm_6_169_witness.json').read_text())
    L = 169
    for cert in larger['certificates'] + [larger['odd_witness']]:
        cc = cert['coefficients']
        require(len(cc) == len(columns) * (L + 1), 'degree-169 complete coefficients')
        R = [P(cc[j * (L + 1) : (j + 1) * (L + 1)]) for j in range(len(columns))]
        require(
            all(
                sum((Y ** exponent(i - k) * a for k, a in zip(columns, R)), P()) == 0
                for i in range(1, 7)
            ),
            'degree-169 original rows',
        )
        rr = [value(a, L) for a in R]
        require(
            rr == list(map(int, cert['specialization'])),
            'degree-169 complete evaluation',
        )
        require(max(map(abs, rr)) <= 9**37 * 2**576, 'paid degree-169 specialization')
    cc = larger['odd_witness']['coefficients']
    free = [cc[j * (L + 1)] for j in [6, 7]]
    require(free == [1, 0], 'specified new free constant')
    coordinates = flint.fmpq_mat([free]) * flint.fmpq_mat(constant_matrix).inv()
    require(
        any(coordinates[0, j].denominator != 1 for j in range(2)),
        'not generated by shifts of degree-45 seeds',
    )
    require(
        int(larger['odd_witness']['specialization'][6]) % 2 == 1,
        'degree-169 odd character',
    )


def multiplier(n, L):
    cols, polys, images, u = replay(n, L)
    pivot = cols[:n]
    denominator = None
    numerators = []
    for k in cols[n:]:
        v = cramer(list(range(1, n + 1)), pivot + [k], u)
        vmin = val(v[-1])
        require(all(not p or val(p) >= vmin for p in v), 'integral original graph')
        v = [p // Y**vmin for p in v]
        require(abs(int(v[-1][0])) == 1, 'unit constant determinant')
        if denominator is None:
            denominator = v[-1]
        require(v[-1] == denominator, 'one fixed denominator')
        numerators.append(v[:-1])
    degree = max([denominator.degree()] + [p.degree() for v in numerators for p in v])
    for s in [9, 25]:
        # Construct an actual kernel basis at the control point as well.
        if s == 9:
            basis = images
        else:
            rr = []
            for i in range(1, n + 1):
                us = [u(i - k) for k in cols]
                rr.append([8 ** (a - min(us)) * s ** (max(us) - a) for a in us])
            red, T = flint.fmpz_mat(rr).transpose().lll(transform=True)
            require(abs(int(T.det())) == 1, 'control kernel saturation')
            basis = [
                list(map(int, T.tolist()[i]))
                for i, row in enumerate(red.tolist())
                if not any(row)
            ]
        scalar = value(denominator, degree, s)
        require(scalar % 2 == 1, 'odd multiplier')
        for r in basis:
            free = r[n:]
            R = [
                sum((numerators[a][p] * free[a] for a in range(len(free))), P())
                for p in range(n)
            ]
            R += [denominator * x for x in free]
            require(
                all(
                    sum((Y ** u(i - k) * p for k, p in zip(cols, R)), P()) == 0
                    for i in range(1, n + 1)
                ),
                'multiplier polynomial identity',
            )
            require(
                [value(p, degree, s) for p in R] == [scalar * x for x in r],
                'entire odd clearing multiplier',
            )
        print(
            json.dumps(
                dict(
                    check='odd_multiplier',
                    n=n,
                    denominator=s,
                    degree=degree,
                    multiplier_bits=log2int(abs(scalar)),
                )
            ),
            flush=True,
        )
    return polys[0]


def division(R):
    def height(V):
        return max(abs(int(a)) for p in V for a in p)

    for s in [9, 25]:
        factor = s * Y - 8
        V = [p * factor**3 for p in R]
        for step in range(3):
            W = []
            for p in V:
                q, rem = divmod(p, factor)
                require(not rem, 'exact integral division')
                W.append(q)
            require((s - 8) * height(W) <= height(V), 'coefficient contraction')
            V = W
        require(V == R, 'stripped original vector')
        print(
            json.dumps(dict(check='division', denominator=s, divisions=3)), flush=True
        )
    n = 6
    c = 4
    a = c + 1
    choose = [P(1)]
    for size in range(1, n + 1):
        prev = choose
        choose = [
            (prev[j] if j < len(prev) else P())
            + (Y ** (size - j) * prev[j - 1] if j else P())
            for j in range(size + 1)
        ]
    cols = list(range(c, 2 * n + 1))
    G = [P() for k in cols]
    for j in range(n + 1):
        G[a + j - c] = (-1) ** (n - j) * Y ** ((n - j) * a) * choose[j]
    require(
        all(
            sum((Y ** ((i - k) * (i - k - 1) // 2) * p for k, p in zip(cols, G)), P())
            == 0
            for i in range(1, n + 1)
        ),
        'native Gaussian rows',
    )
    require(
        int(G[n][0]) % 2 == 0 and G[a + n - c] == 1,
        'specified even character, unit other coordinate',
    )
    for s in [9, 25]:
        D = max(p.degree() for p in G)
        rr = [value(p, D, s) for p in G]
        require(
            any(rr) and rr[n] % 2 == 0,
            'nonzero evaluation does not force chosen parity',
        )
    print(
        json.dumps(dict(check='fixed_character_counterexample', n=n, c=c, anchor=a)),
        flush=True,
    )


def permanent():
    base = BASE / 'evidence/assets/filtered/derivative_0011010011010.json'
    d = json.loads(base.read_text())
    U = d['U']
    p = 7
    q = 4
    C = {-11: 0}
    for j, bit in enumerate(d['bits']):
        C[-10 + j] = C[-11 + j] + int(bit)
    require(
        U
        == [
            [(i - k) * (i - k - 1) // 2 + C[i - k] - C[0] for k in d['cols']]
            for i in range(1, 7)
        ],
        'native binary window',
    )
    obs = d['obstructions'][0]
    ell = obs['left']
    f = obs['derivative_form']
    require(
        all(
            sum(ell[i] * pow(q, U[i][j], p) for i in range(6)) % p == 0
            for j in range(9)
        ),
        'left residue kernel',
    )
    require(
        [
            sum(ell[i] * U[i][j] * pow(q, U[i][j] - 1, p) for i in range(6)) % p
            for j in range(9)
        ]
        == f,
        'derivative form',
    )
    require(minor_gcd(d['kernel_basis']) == 1, 'primitive native lattice')
    require(
        all(
            sum(x * 8**e * 9 ** (max(row) - e) for x, e in zip(r, row)) == 0
            for r in d['kernel_basis']
            for row in U
        ),
        'native lattice equations',
    )
    require(
        [sum(x * y for x, y in zip(f, r)) % p for r in d['kernel_basis']] == [5, 6, 4],
        'surjective obstruction on native lattice',
    )
    for coeffs, image in zip(d['image_preimages'], d['image_basis'], strict=True):
        L = d['image_degree']
        require(len(coeffs) == 9 * (L + 1), 'all permanent-image coefficients')
        R = [P(coeffs[j * (L + 1) : (j + 1) * (L + 1)]) for j in range(9)]
        require(
            all(sum((Y**e * a for e, a in zip(row, R)), P()) == 0 for row in U),
            'permanent-index polynomial rows',
        )
        require(
            [value(a, d['image_degree']) for a in R] == image, 'permanent full clearing'
        )
    require(minor_gcd(d['image_basis']) == 7, 'exact index seven image')
    print(
        json.dumps(dict(check='permanent_image', index=7, degree=d['image_degree'])),
        flush=True,
    )


def retained_tm12():
    path = (
        BASE
        / 'integral_graphs/degree_and_folding/evidence/assets/input_tm_12_170.json.gz'
    )
    d = json.loads(gzip.decompress(path.read_bytes()))
    n = 12
    L = 170
    M, eps, u, c = setup('tm', n)
    cols = list(range(c, 2 * n + 1))
    require(
        d['n'] == n and d['L'] == L and d['c'] == c and d['columns'] == cols,
        'retained source parameters',
    )
    require(d['bits'] == eps[M + 1 - 2 * n : M + n], 'same fixed TM word')
    R = [P(a) for a in d['R']]
    require(
        len(R) == len(cols) and max(p.degree() for p in R) <= L,
        'entire retained vector',
    )
    require(
        all(
            sum((Y ** u(i - k) * p for k, p in zip(cols, R)), P()) == 0
            for i in range(1, n + 1)
        ),
        'retained n12 original polynomial equations',
    )
    H = max(abs(int(a)) for p in R[n:] for a in p)
    require(H == d['free_height'], 'retained free height')
    rr = [value(p, L) for p in R]
    Rn = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    require(max(map(abs, rr)) <= 576 * 72**L * H < Rn, 'retained full priced lift')
    require(rr[n] % 2 == 1, 'retained target parity')
    print(
        json.dumps(
            dict(
                check='retained_tm12',
                n=n,
                M=M,
                L=L,
                c=c,
                free_height=H,
                actual_bits=log2int(max(map(abs, rr))),
                bound_bits=log2int(576 * 72**L * H),
            )
        ),
        flush=True,
    )


def mod_kernel(rows, p):
    A = [[x % p for x in row] for row in rows]
    piv = []
    lead = 0
    N = len(A[0])
    for col in range(N):
        pivot = next((i for i in range(lead, len(A)) if A[i][col]), None)
        if pivot is None:
            continue
        A[lead], A[pivot] = A[pivot], A[lead]
        inv = pow(A[lead][col], -1, p)
        A[lead] = [x * inv % p for x in A[lead]]
        for i in range(len(A)):
            if i != lead and A[i][col]:
                a = A[i][col]
                A[i] = [(x - a * y) % p for x, y in zip(A[i], A[lead])]
        piv.append(col)
        lead += 1
        if lead == len(A):
            break
    K = []
    for free in range(N):
        if free in piv:
            continue
        v = [0] * N
        v[free] = 1
        for i, col in enumerate(piv):
            v[col] = -A[i][free] % p
        K.append(v)
    return K


def period_obstruction():
    n = 9
    L = 120
    p = 11
    q = 8 * pow(9, -1, p) % p
    M, eps, u, c = setup('p10', n)
    cols = list(range(c, 2 * n + 1))
    U = [[u(i - k) for k in cols] for i in range(1, n + 1)]
    saved = json.loads((HERE / 'period10_index11_witness.json').read_text())
    require(
        all(saved[k] == v for k, v in dict(n=n, M=M, c=c, L=L, U=U).items()),
        'retained period-ten window',
    )
    A = [[pow(q, e, p) for e in row] for row in U]
    left = mod_kernel(list(map(list, zip(*A))), p)
    rows = [[8 ** (e - min(row)) * 9 ** (max(row) - e) for e in row] for row in U]
    red, T = flint.fmpz_mat(rows).transpose().lll(transform=True)
    require(
        abs(int(T.det())) == 1 and T * flint.fmpz_mat(rows).transpose() == red,
        'specialized native saturation',
    )
    K = [
        list(map(int, T.tolist()[i]))
        for i, row in enumerate(red.tolist())
        if not any(row)
    ]
    K = [list(map(int, r)) for r in flint.fmpz_mat(K).lll().tolist()]
    require(minor_gcd(K) == 1, 'primitive native period-ten basis')
    require(
        all(sum(x * a for x, a in zip(r, row)) == 0 for r in K for row in rows),
        'reduced period-ten basis satisfies every original row',
    )
    retained = [[int(x) for x in row] for row in saved['kernel_basis']]
    require(
        len(retained) == len(cols) - n and minor_gcd(retained) == 1,
        'retained primitive period-ten basis',
    )
    require(
        all(sum(x * a for x, a in zip(r, row)) == 0 for r in retained for row in rows),
        'retained period-ten original equations',
    )
    fixed_form = [0, 6, 0, 4, 5, 7, 0, 9, 10, 9, 10, 10, 0]
    require(
        [sum(x * y for x, y in zip(fixed_form, r)) % p for r in retained]
        == [8, 2, 2, 0],
        'displayed surjective residues on the retained basis',
    )
    ob = []
    for ell in left:
        require(
            all(
                sum(ell[i] * A[i][j] for i in range(n)) % p == 0
                for j in range(len(cols))
            ),
            'native left kernel',
        )
        f = [
            sum(ell[i] * U[i][j] * pow(q, U[i][j] - 1, p) for i in range(n)) % p
            for j in range(len(cols))
        ]
        residues = [sum(x * y for x, y in zip(f, r)) % p for r in K]
        if any(residues):
            ob.append(dict(left=ell, form=f, residues=residues))
    require(bool(ob), 'nontrivial native derivative obstruction')
    d = json.loads((HERE / f'unit_p10_{n}_{L}_{c}_witness.json').read_text())
    J = [[int(x) for x in r] for r in d['image_basis']]
    require(minor_gcd(J) == 11, 'computed index eleven')
    for item in ob:
        require(
            all(sum(x * y for x, y in zip(item['form'], r)) % p == 0 for r in J),
            'image obeys obstruction',
        )
    require(
        any(
            item['left'] == [10, 8, 3, 1, 0, 10, 8, 3, 1]
            and item['form'] == [0, 6, 0, 4, 5, 7, 0, 9, 10, 9, 10, 10, 0]
            for item in ob
        ),
        'stated index-eleven derivative',
    )
    print(
        json.dumps(
            dict(
                check='period10_permanent_index',
                n=n,
                M=M,
                c=c,
                L=L,
                prime=p,
                left_nullity=len(left),
                obstructions=ob,
                index=11,
            )
        ),
        flush=True,
    )


def run():
    replay(6, 45)
    R = multiplier(6, 46)
    replay(6, 72)
    replay(9, 120)
    division(R)
    permanent()
    for anchor in [96, 108, 120]:
        replay(6, 72, Mnew=anchor)
    retained_tm12()
    replay(9, 120, 'p10')
    period_obstruction()
