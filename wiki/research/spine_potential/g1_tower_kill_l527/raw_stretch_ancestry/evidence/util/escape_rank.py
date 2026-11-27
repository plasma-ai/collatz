"""Exact first tests for the unrestricted long-escape lemma and paid interface.

No finite experiment asserts an infinite ordinary-integer realizer or a
successive-minimum bound. All lattice rows retained below are checked directly.
"""

import json
from fractions import Fraction as F
from math import gcd
from flint import fmpq_mat, fmpz_mat, nmod_mat

from util.checks import require


def v2(x):
    if x == 0:
        return None
    x = abs(x)
    return (x & -x).bit_length() - 1


def rank(a):
    return fmpq_mat([[str(x) for x in row] for row in a]).rank()


def coeff_unit(count):
    c = [0] * count
    s = i = 0
    while s < count:
        c[s] = 2**i
        i += 1
        s += 4 + i + i.bit_count() % 2
    return c


def long_escape(epsilon=0):
    """Check the exact dual construction whenever the evaluation row is spanned."""
    q = F(2, 3)
    rows_checked = deficient = 0
    families = {
        'cycle12': ([2**k for k in range(100)], F(1), F(3)),
        'negative_cycle': (
            [2 ** (k // 2) if k % 2 == 0 else 0 for k in range(100)],
            F(1),
            F(-9),
        ),
        'pole_at_q': ([F(3, 2) ** k for k in range(100)], F(0), F(1)),
        'unit': (coeff_unit(100), F(1), F(81)),
        'residue_degenerate': (
            [3**i * x for i, x in enumerate(coeff_unit(100))],
            F(1),
            F(81),
        ),
    }
    report = {}
    for name, (c, alpha, beta) in families.items():
        blocked = []
        image_ranks = []
        for n in range(4, 31):
            m = 4 * n // 5
            columns = n + 1 - epsilon
            a = [[F(c[k - j]) for j in range(columns)] for k in range(n + 1, n + m + 1)]
            ea = [
                q**j * sum((F(c[t]) * q**t for t in range(n - j + 1)))
                for j in range(columns)
            ]
            eb = [q**j for j in range(columns)]
            e = [alpha * x + beta * y for x, y in zip(ea, eb)]
            image_ranks.append(rank(a + [ea, eb]) - rank(a))
            rows_checked += 1
            if rank(a + [e]) > rank(a):
                continue
            blocked.append(n)
            deficient += 1
            aug = fmpq_mat(
                [[str(a[s][j]) for s in range(m)] + [str(e[j])] for j in range(columns)]
            )
            rr, _ = aug.rref()
            mu = [F(0)] * m
            for row in range(columns):
                pivot = next((s for s in range(m) if rr[row, s]), None)
                if pivot is not None:
                    mu[pivot] = F(str(rr[row, m]))
            require(
                all(
                    (
                        sum((mu[s] * a[s][j] for s in range(m))) == e[j]
                        for j in range(columns)
                    )
                ),
                'exact test: all((sum((mu[s] * a[s][j] for s in range(m))) == e[j] for j in range(columns)))',
            )
            nu = [x / q**n for x in mu]
            V = [F(0)] * (m + 1)
            U = [F(0)] * (m + 1)
            for s in range(1, m + 1):
                V[m - s] += nu[s - 1]
                for t in range(s):
                    U[m - s + t] += nu[s - 1] * c[t]
            W = [V[j] - (V[j - 1] / q if j else 0) for j in range(m + 1)]
            R = [U[j] - (U[j - 1] / q if j else 0) for j in range(m + 1)]
            W[m] -= alpha
            R[m] += beta
            if epsilon:
                kappa = (
                    alpha * c[0] + beta - sum(nu[s - 1] * c[s] for s in range(1, m + 1))
                )
                R[m] -= kappa
                R.append(kappa / q)
            require(
                sum((W[j] * q**j for j in range(m + 1))) == -alpha * q**m,
                'exact test: sum((W[j] * q ** j for j in range(m + 1))) == -alpha * q ** m',
            )
            require(
                sum(x * q**j for j, x in enumerate(R)) == beta * q**m,
                'exact test: sum(x*q**j for j,x in enumerate(R)) == beta * q ** m',
            )
            for t in range(n + m + 1):
                require(
                    sum((W[j] * c[t - j] for j in range(min(m, t) + 1)))
                    == (R[t] if t < len(R) else 0),
                    'exact test: sum((W[j] * c[t - j] for j in range(min(m, t) + 1))) == (R[t] if t < len(R) else 0)',
                )
        report[name] = {'fixed_relation_orders': blocked, 'image_ranks': image_ranks}
    print(
        json.dumps(
            {
                'mode': 'long_escape',
                'missing_column': epsilon,
                'orders': rows_checked,
                'dual_identities': deficient,
                'all_kernel_root_orders': report,
            }
        ),
        flush=True,
    )


def equal_clock():
    NMAX = 320
    c = [F(0)] * (NMAX + 1)
    H = 0
    blocks = []
    for i in range(1000):
        K = i + 2 + int(i >= 1 and i & i - 1 == 0)
        if H > NMAX + 20:
            break
        blocks.append((H, K))
        H += K
        if H <= NMAX:
            c[H] = F(1, 2**K)
    T = H
    Smod = sum((2**h * pow(3, -(h + k), 2**T) for h, k in blocks)) % 2**T
    M = -Smod % 2**T
    x = M
    for h, k in blocks:
        require(
            (3**k * x + 1) % 2**k == 0, 'exact test: (3 ** k * x + 1) % 2 ** k == 0'
        )
        x = (3**k * x + 1) // 2**k
        require(x > 0, 'exact test: x > 0')
    for n in (24, 48, 64, 96, 128):
        m = 4 * n // 5
        N = n + m + 1
        dn = max((x.denominator for x in c[: n + 1]))
        rows = []
        for k in range(n + 1, n + m + 1):
            row = [c[k - j] for j in range(n)]
            d = max((x.denominator for x in row))
            ints = [int(d * x) for x in row]
            g = 0
            for x in ints:
                g = gcd(g, x)
            rows.append([x // g for x in ints] if g else ints)
        Cembed = 2**160
        B = [
            [int(i == j) for j in range(n)] + [Cembed * row[i] for row in rows]
            for i in range(n)
        ]
        L = fmpz_mat(B).lll()
        out = []
        for i in range(n):
            r = [int(L[i, j]) for j in range(n)]
            if any((L[i, j] for j in range(n, n + m))):
                continue
            require(
                all((sum((a * b for a, b in zip(row, r))) == 0 for row in rows)),
                'exact test: all((sum((a * b for a, b in zip(row, r))) == 0 for row in rows))',
            )
            P = [
                sum((F(r[j]) * c[k - j] for j in range(min(k, n - 1) + 1)))
                for k in range(n + 1)
            ]
            a = sum((int(dn * P[k]) * 2**k * 3 ** (n - k) for k in range(n + 1)))
            b = dn * sum((r[j] * 2**j * 3 ** (n - j) for j in range(n)))
            require(b % 3 == 0, 'exact test: b % 3 == 0')
            escape = int(dn * P[n]) % 3 != 0
            if escape:
                require(a % 3 != 0, 'exact test: a % 3 != 0')
            val = a + b * M
            vv = v2(val)
            floor = min(
                (h + j for h, k in blocks for j in range(n) if h + k + j >= N)
            ) + v2(dn)
            require(vv is None or vv >= floor, 'exact test: vv is None or vv >= floor')
            g = gcd(a, b)
            if g:
                aa, bb = (a // g, b // g)
                V = floor - v2(g)
                ht = (abs(aa) + abs(bb)).bit_length()
            else:
                V = ht = None
            out.append(
                {
                    'bits': max((abs(x) for x in r)).bit_length(),
                    'escape': escape,
                    'V': V,
                    'H': ht,
                }
            )
        rr = nmod_mat(
            [
                [
                    int(c[k - j].numerator) * pow(c[k - j].denominator, -1, 3) % 3
                    for j in range(n)
                ]
                for k in range(n, n + m + 1)
            ],
            3,
        ).rank()
        print(
            json.dumps(
                {
                    'mode': 'equal_clock',
                    'n': n,
                    'count': len(out),
                    'dim': n - rank(rows),
                    'mod3rank': rr,
                    'basis_bits': [
                        min((x['bits'] for x in out)),
                        max((x['bits'] for x in out)),
                    ],
                    'escaping': sum((x['escape'] for x in out)),
                    'max_margin': max(
                        (x['V'] - x['H'] for x in out if x['V'] is not None)
                    ),
                    'source_bits': M.bit_length(),
                }
            ),
            flush=True,
        )


def image_lattice():
    """Price the full evaluated image, certifying integer-kernel completeness."""
    c = coeff_unit(600)
    d0 = 4
    for n in (32, 48, 64, 96, 128):
        m = 4 * n // 5
        rows = [[c[k - j] for j in range(n + 1)] for k in range(n + 1, n + m + 1)]
        for i, row in enumerate(rows):
            g = 0
            for x in row:
                g = gcd(g, x)
            if g:
                rows[i] = [x // g for x in row]
        embed = 2**256
        B = fmpz_mat(
            [
                [int(i == j) for j in range(n + 1)] + [embed * row[i] for row in rows]
                for i in range(n + 1)
            ]
        )
        L, U = B.lll(transform=True)
        require(U * B == L, 'exact test: U * B == L')
        require(abs(U.det()) == 1, 'exact test: abs(U.det()) == 1')
        ker = [
            [int(L[i, j]) for j in range(n + 1)]
            for i in range(n + 1)
            if not any((L[i, j] for j in range(n + 1, n + 1 + m)))
        ]
        arank = rank(rows)
        require(len(ker) == n + 1 - arank, 'exact test: len(ker) == n + 1 - arank')
        pairs = []
        for v in ker:
            require(
                all((sum((a * b for a, b in zip(row, v))) == 0 for row in rows)),
                'exact test: all((sum((a * b for a, b in zip(row, v))) == 0 for row in rows))',
            )
            p = [sum((v[j] * c[k - j] for j in range(k + 1))) for k in range(n + 1)]
            a = sum((p[k] * 2**k * 3 ** (n - k) for k in range(n + 1)))
            b = 3**d0 * sum((v[k] * 2**k * 3 ** (n - k) for k in range(n + 1)))
            pairs.append((a, b))
        h = fmpz_mat(pairs).hnf()
        hrows = [
            [int(h[i, j]) for j in range(2)]
            for i in range(h.nrows())
            if any((h[i, j] for j in range(2)))
        ]
        require(len(hrows) == 2, 'exact test: len(hrows) == 2')
        det = abs(hrows[0][0] * hrows[1][1] - hrows[0][1] * hrows[1][0])
        content = 0
        for a, b in pairs:
            content = gcd(content, gcd(a, b))
        residual = det
        vtwo = v2(residual)
        residual //= 2**vtwo
        vthree = 0
        while residual % 3 == 0:
            residual //= 3
            vthree += 1
        expected = {32: 64, 48: 95, 64: 126, 96: 186, 128: 247}
        require(
            (vtwo, vthree, residual, content) == (expected[n], 4, 1, 1),
            'complete image determinant and content',
        )
        print(
            json.dumps(
                {
                    'mode': 'image',
                    'n': n,
                    'kernel_rank': len(ker),
                    'unimodular_basis': True,
                    'hnf': [[str(x) for x in r] for r in hrows],
                    'det_v2': vtwo,
                    'det_v3': vthree,
                    'det_other': str(residual),
                    'content': str(content),
                }
            ),
            flush=True,
        )


def gauss(u, v):

    def norm(a):
        return sum((x * x for x in a))

    while True:
        if norm(v) < norm(u):
            u, v = (v, u)
        dot = sum((x * y for x, y in zip(u, v)))
        nu = norm(u)
        k = (2 * dot + nu) // (2 * nu)
        if k == 0:
            require(2 * abs(dot) <= nu, 'exact test: 2 * abs(dot) <= nu')
            return (u, v)
        v = [y - k * x for x, y in zip(u, v)]


def renormalization():
    """First test of exact support-cut lattice updates; not a drift theorem."""
    unit = coeff_unit(1200)
    support = [k for k, x in enumerate(unit) if x]
    data = []
    for i in (4, 8, 12, 16, 24, 32):
        prec = support[i] + i
        mod = 2**prec
        value = (
            sum(
                (
                    2 ** (s + h) * pow(3, -(s + 4), mod)
                    for h, s in enumerate(support[:i])
                )
            )
            % mod
        )
        residue = -value % mod
        data.append(('unit_tm', prec, residue, 3**4, None))
    for prec in (32, 64, 128, 256):
        mod = 2**prec
        x = 7
        total = odds = smod = 0
        while total < prec:
            if x & 1:
                smod += 2**total * pow(5, -(odds + 1), mod)
                odds += 1
                x = (5 * x + 1) // 2
            else:
                x //= 2
            total += 1
        require(-smod % mod == 7, 'exact test: -smod % mod == 7')
        data.extend(
            [
                ('native_cycle', prec, 1, 3, 1),
                ('negative_cycle', prec, 2**prec - 1, 9, -1),
                ('actual_five_source', prec, 7, 5, 7),
            ]
        )
    prior = None
    for name, prec, residue, prime_power, root in data:
        if name == 'unit_tm':
            if prior is not None:
                p0, r0 = prior
                require(residue % 2**p0 == r0, 'exact test: residue % 2 ** p0 == r0')
            prior = (prec, residue)
        u, v = gauss([2**prec, 0], [-prime_power * residue, prime_power])
        require(
            abs(u[0] * v[1] - u[1] * v[0]) == prime_power * 2**prec,
            'exact test: abs(u[0] * v[1] - u[1] * v[0]) == prime_power * 2 ** prec',
        )
        for row in (u, v):
            require(
                (row[0] + row[1] * residue) % 2**prec == 0,
                'exact test: (row[0] + row[1] * residue) % 2 ** prec == 0',
            )
            require(row[1] % prime_power == 0, 'exact test: row[1] % prime_power == 0')
        g = gcd(u[0], u[1])
        primitive = [x // g for x in u]
        if primitive[1] < 0:
            primitive = [-x for x in primitive]
        require(
            root is None or primitive[0] + root * primitive[1] == 0,
            'exact test: root is None or primitive[0] + root * primitive[1] == 0',
        )
        print(
            json.dumps(
                {
                    'mode': 'renormalization',
                    'family': name,
                    'precision': prec,
                    'shortest_primitive': [str(x) for x in primitive],
                    'integer_root': -primitive[0] if primitive[1] == 1 else None,
                    'short_squared_bits': sum((x * x for x in u)).bit_length(),
                    'long_squared_bits': sum((x * x for x in v)).bit_length(),
                }
            ),
            flush=True,
        )


def structural_repairs():
    """Exact first tests of equation-count, bounded-multiplier and phase repairs."""
    c = coeff_unit(900)
    supp = [k for k, x in enumerate(c) if x]
    anchored = []
    for n in supp:
        if not 32 <= n <= 200:
            continue
        m = 4 * n // 5
        rows = [[c[k - j] for j in range(n + 1)] for k in range(n + 1, n + m + 1)]
        rank3 = nmod_mat([[x % 3 for x in row] for row in rows], 3).rank()
        require(rank3 == m, 'exact test: rank3 == m')
        anchored.append([n, m, rank3])
    for ell in range(1, 201):
        target = 1
        u = [0] * (ell + 1)
        for j in range(ell, 0, -1):
            digit = target * pow(2, -j, 3) % 3
            if digit == 2:
                digit = -1
            u[j] = digit
            target = (target - digit * 2**j) // 3
        u[0] = target
        require(max(map(abs, u)) <= 2, 'exact test: max(map(abs, u)) <= 2')
        require(
            sum((u[j] * 2**j * 3 ** (ell - j) for j in range(ell + 1))) == 1,
            'exact test: sum((u[j] * 2 ** j * 3 ** (ell - j) for j in range(ell + 1))) == 1',
        )
    phase_counts = []
    for r in range(1, 9):
        mod = 2 ** (2 * r + 1)
        phases = [2 ** (r + 1) * s % mod for s in range(2**r)]
        require(len(set(phases)) == 2**r, 'exact test: len(set(phases)) == 2 ** r')
        for s in range(2**r):
            for k in range(8):
                n = 2**r * k + s
                require(
                    n * n == 4**r * k * k + 2 ** (r + 1) * s * k + s * s,
                    'exact test: n * n == 4 ** r * k * k + 2 ** (r + 1) * s * k + s * s',
                )
                require(
                    n.bit_count() % 2 == (k.bit_count() + s.bit_count()) % 2,
                    'exact test: n.bit_count() % 2 == (k.bit_count() + s.bit_count()) % 2',
                )
        phase_counts.append(2**r)
    print(
        json.dumps(
            {
                'mode': 'structural_repairs',
                'anchor_rows': ['n', 'm', 'rank_mod3'],
                'anchors': anchored,
                'bounded_real_value_orders': 200,
                'theta_phase_counts': phase_counts,
            }
        ),
        flush=True,
    )


def run_rank_tests():
    """Reconstruct the complete finite rank, price and lattice domains."""
    long_escape(0)
    long_escape(1)
    for run in (equal_clock, image_lattice, renormalization, structural_repairs):
        run()
