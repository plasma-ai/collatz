"""Exact exploratory cut calculations; all domains are explicit at call sites."""

from __future__ import annotations

import math

import gmpy2
from checking import require


def jacobi(a, n):
    require(n > 0 and n % 2, 'n > 0 and n % 2')
    return int(gmpy2.jacobi(a, n))


def data(w, b=3):
    r, t = 0, 1
    for a in w:
        require(a >= 0, 'a >= 0')
        r, t = b * r + t, t << a
    return len(w), sum(w), r, t - b ** len(w)


def cut(w, i, length, b=3, modulus=None):
    k = len(w)
    z = w[i:] + w[:i]
    u, v = z[:length], z[length:]
    ku, au, ru, du = data(u, b)
    kv, av, rv, dv = data(v, b)
    delta = (1 << (au + av)) - b**k
    n = abs(delta) if modulus is None else modulus
    gu, gv = math.gcd(ru, n), math.gcd(rv, n)
    if gu != 1 or gv != 1:
        return {'cut': [i, length], 'gcd': [gu, gv], 'pass': gu == gv}
    lhs = jacobi(ru * rv, n)
    rhs = jacobi(-(b**kv) * (1 << au), n)
    # The conductor square may have zero symbol. The bare equality
    # holds only when gcd(Delta(u), n)=1.
    require(
        jacobi(du * dv, n) == rhs * jacobi(du * du, n),
        'jacobi(du * dv, n) == rhs * jacobi(du * du, n)',
    )
    return {
        'cut': [i, length],
        'gcd': [gu, gv],
        'lhs': lhs,
        'rhs': rhs,
        'pass': lhs == rhs,
    }


def allcuts(w, b=3, modulus=None):
    # One orientation per unordered pair of distinct vertices.
    return [
        cut(w, i, j - i, b, modulus)
        for i in range(len(w))
        for j in range(i + 1, len(w))
    ]


def cf_data(depth=45):
    # Retained exact rational log enclosure; no floating-point CF decisions.
    from tools import log2_enclosure

    lo, hi = log2_enclosure(3, 256)

    def terms(x):
        out = []
        for _ in range(depth + 2):
            a = x.numerator // x.denominator
            out.append(a)
            x = 1 / (x - a)
        return out

    a, b = terms(lo), terms(hi)
    require(a[:depth] == b[:depth], 'a[:depth] == b[:depth]')
    pq, pm2, qm2, pm1, qm1 = [], 0, 1, 1, 0
    for v in a[:depth]:
        p, q = v * pm1 + pm2, v * qm1 + qm2
        pq.append((p, q))
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return a[:depth], pq


def standard(j, terms):
    u, v = (1,), (2,)
    if j == 0:
        return u
    for i in range(2, j + 1):
        u, v = v, v * terms[i] + u
    return v


def controls():
    cases = [
        ('3x-1 fixed', 3, -1, (1,), 1),
        ('3x-1 five', 3, -1, (1, 2), 5),
        ('3x-1 seventeen', 3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        ('5x+1 thirteen', 5, 1, (1, 1, 5), 13),
        ('5x+1 seventeen', 5, 1, (1, 3, 3), 17),
        ('5x+1 one', 5, 1, (1, 4), 1),
        ('signed 3x+1 minus one', 3, 1, (1,), -1),
        ('signed 3x+1 minus five', 3, 1, (1, 2), -5),
        ('3x+19 saturation', 3, 19, (1, 1, 2, 4, 3), 5),
    ]
    rows = []
    for name, b, c, w, x in cases:
        k, a, r, d = data(w, b)
        require(c * r == x * d, 'c * r == x * d')
        orbit, y = [], x
        for e in w:
            orbit.append(y)
            require((b * y + c) % (1 << e) == 0, '(b * y + c) % (1 << e) == 0')
            y = (b * y + c) // (1 << e)
            require(y % 2, 'y % 2')
        require(y == x, 'y == x')
        chords = allcuts(w, b)
        require(all(row['pass'] for row in chords), (name, chords))
        for i in range(k):
            z = w[i:] + w[:i]
            for ell in range(1, k):
                ru, du = data(z[:ell], b)[2:]
                rv, dv = data(z[ell:], b)[2:]
                det = rv * du - ru * dv
                require(
                    c * det == d * (orbit[i] - orbit[(i + ell) % k]),
                    'c * det == d * (orbit[i] - orbit[(i + ell) % k])',
                )
        rows.append(
            {
                'name': name,
                'b': b,
                'c': c,
                'word': w,
                'rho': r,
                'delta': d,
                'orbit': orbit,
                'chords': chords,
            }
        )
    # Direct parity laws, including negative cells and every cut parity.
    cells = 0
    for k in range(1, 41):
        for a in range(3, 66):
            d = (1 << a) - 3**k
            n = abs(d)
            require(
                jacobi(-2, n) == (-1 if d > 0 else 1),
                'jacobi(-2, n) == (-1 if d > 0 else 1)',
            )
            if d > 0:
                require(
                    jacobi(-1, n) == (-1 if k % 2 == 0 else 1),
                    'jacobi(-1, n) == (-1 if k % 2 == 0 else 1)',
                )
                require(
                    jacobi(3, n) == (-1 if a % 2 == k % 2 else 1),
                    'jacobi(3, n) == (-1 if a % 2 == k % 2 else 1)',
                )
            if k % 2 == 0 and a % 2 == 1:
                for au in (0, 1):
                    for kv in (0, 1):
                        require(
                            jacobi(-(3**kv) * 2**au, n) == (-1 if d > 0 else 1),
                            'jacobi(-3 ** kv * 2 ** au, n) == (-1 if d > 0 else 1)',
                        )
            cells += 1
    return {'cycles': rows, 'parity_cells': cells}


def ladder(exact_through=14):
    terms, pq = cf_data()
    # Positive rho; signed D; N=abs(D). Mod-8 residues suffice.
    r8, n8 = [1, 1], [1, 1]
    rr, dd, dr = [1, 1], [1, 1], [1, 1]
    rows = []
    for j in range(2, 44):
        p, q = pq[j]
        pp, qp = pq[j - 1]
        r8.append(7 * pow(3, q - 2, 8) % 8)
        sign = (-1) ** (j + 1)
        n8.append(sign * (-pow(3, q, 8)) % 8)
        rr.append(
            rr[-1]
            * (-1) ** (((r8[j - 1] - 1) // 2) * ((r8[j] - 1) // 2))
            * jacobi(2, r8[j - 1]) ** (terms[j] * pp % 2)
        )
        dd.append(
            dd[-1]
            * (-1) ** (((n8[j - 1] - 1) // 2) * ((n8[j] - 1) // 2))
            * jacobi(2, n8[j - 1]) ** (terms[j] * pp % 2)
        )
        dr.append(
            rr[-1]
            * jacobi(-1, r8[j]) ** ((j + 1) % 2)
            * jacobi(2, r8[j]) ** ((p + pp - 2) % 2)
        )
    # Build affine triples only at feasible indices; GMP half-gcd Jacobi.
    rhos, ds = [gmpy2.mpz(1), gmpy2.mpz(1)], [gmpy2.mpz(-1), gmpy2.mpz(1)]
    for j in range(2, exact_through + 1):
        p, q = pq[j]
        pp, qp = pq[j - 1]
        ppp, qpp = pq[j - 2]
        x, y = gmpy2.mpz(2) ** pp, gmpy2.mpz(3) ** qp
        a = terms[j]
        power_sum = (x**a - y**a) // (x - y)
        r = (gmpy2.mpz(3) ** qpp) * rhos[-1] * power_sum + x**a * rhos[-2]
        d = gmpy2.mpz(2) ** p - gmpy2.mpz(3) ** q
        require(
            (int(r % 8), int(abs(d) % 8)) == (r8[j], n8[j]),
            '(int(r % 8), int(abs(d) % 8)) == (r8[j], n8[j])',
        )
        require(
            r * ds[-1] - rhos[-1] * d == (-1) ** j * gmpy2.mpz(2) ** (p + pp - 2),
            'r * ds[-1] - rhos[-1] * d == (-1) ** j * gmpy2.mpz(2) ** (p + pp - 2)',
        )
        direct = [jacobi(rhos[-1], r), jacobi(abs(ds[-1]), abs(d)), jacobi(d, r)]
        require(direct == [rr[j], dd[j], dr[j]], (j, direct))
        rhos.append(r)
        ds.append(d)
    for j in range(44):
        rows.append(
            {
                'j': j,
                'p': pq[j][0],
                'q': pq[j][1],
                'a': terms[j],
                'rho_mod8': r8[j],
                'abs_D_mod8': n8[j],
                'J_rho_prev_rho': rr[j],
                'J_D_prev_D': dd[j],
                'J_D_rho': dr[j],
                'direct_checked': j <= exact_through,
            }
        )
    require(
        pq[43] == (325919355854421968365, 205632218873398596256),
        'pq[43] == (325919355854421968365, 205632218873398596256)',
    )
    return rows
