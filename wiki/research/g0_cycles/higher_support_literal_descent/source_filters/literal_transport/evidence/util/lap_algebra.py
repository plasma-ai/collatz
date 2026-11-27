"""Exact first tests of the lap reduction and its arithmetic restrictions."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path

from sympy import QQ, ZZ, Matrix, Poly, factorint, invert, symbols
from sympy.matrices.normalforms import smith_normal_form

from .common import need
from .convolution import literal, numerator, period, prefixes

ROOT = Path(__file__).resolve().parents[1]
T = symbols('T')


def odd(n):
    n = abs(int(n))
    return n // (n & -n) if n else 0


def matrix(w):
    S = prefixes(w)
    return Matrix(len(w), len(w), lambda j, t: Q(2) ** S(j - t))


def kernel_mod(M, p):
    a = [[int(v.p) * pow(int(v.q), -1, p) % p for v in M.row(j)] for j in range(M.rows)]
    pivots = []
    row = 0
    for col in range(M.cols):
        pivot = next((i for i in range(row, M.rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        z = pow(a[row][col], -1, p)
        a[row] = [(v * z) % p for v in a[row]]
        for i in range(M.rows):
            if i != row and a[i][col]:
                z = a[i][col]
                a[i] = [(v - z * u) % p for v, u in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
    basis = []
    for col in range(M.cols):
        if col not in pivots:
            v = [0] * M.cols
            v[col] = 1
            for r, pivot in enumerate(pivots):
                v[pivot] = -a[r][col] % p
            basis.append(v)
    return basis


def controls():
    data = [
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('negative5', (1, 2), 3, 1),
        ('negative17', (1, 1, 1, 2, 1, 1, 4), 3, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1),
        ('extra_mode', (1, 1, 1, 2, 2, 3), 3, 1),
        ('singular', (1, 2, 2, 2, 1, 2, 2, 1, 2, 1, 2, 2), 3, 1),
        ('singular_average2', (2, 1, 2, 3), 3, 1),
    ]
    ans = []
    for name, w, m, b in data:
        K, A = len(w), sum(w)
        D = 2**A - m**K
        S = prefixes(w)
        X = literal(w, m, b)
        M = matrix(w)
        need(
            all(
                sum(Q(m) ** (t - 1) * Q(2) ** S(j - t) for t in range(1, K + 1))
                == Q(D, b) * X[j] * Q(2) ** (S(j) - A)
                for j in range(K)
            ),
            'self line',
        )
        N = numerator(w, m)
        G = gcd(D, N)
        MI = M * 2**A
        sn = smith_normal_form(MI, domain=ZZ)
        diagonal = [odd(sn[i, i]) for i in range(K)]
        modes = {}
        for p in factorint(abs(D)):
            p = int(p)
            ker = kernel_mod(M.T, p)
            ell = [pow(m, -j, p) for j in range(K)]
            ellM = [
                sum(
                    ell[j] * int(M[j, t].p) * pow(int(M[j, t].q), -1, p)
                    for j in range(K)
                )
                % p
                for t in range(K)
            ]
            need(
                (not any(ellM)) == (N % p == 0),
                'distinguished left kernel exactly source numerator',
            )
            modes[p] = {
                'nullity': len(ker),
                'kernel': ker,
                'distinguished': ell,
                'distinguished_kernel': not any(ellM),
            }
        poly = Poly(sum(2 ** S(j) * T**j for j in range(K)), T, domain=QQ)
        modulus = Poly(T**K - Q(1, 2**A), T, domain=QQ)
        common = poly.gcd(modulus)
        need(
            M.rank() == K - common.degree(), 'polynomial nullity equals matrix nullity'
        )
        rec = dict(
            name=name,
            word=w,
            m=m,
            b=b,
            K=K,
            A=A,
            D=D,
            G=G,
            source_q=X[0].denominator,
            phases=list(map(str, X)),
            rank=int(M.rank()),
            smith_odd=diagonal,
            modes=modes,
        )
        rec['polynomial_gcd'] = str(common.as_expr())
        ans.append(rec)
        print(json.dumps(rec), flush=True)
    return ans


def coefficients(r):
    w, v, c = tuple(r['source']), tuple(r['target']), r['carries']
    m = r['m']
    K, A = len(w), sum(w)
    S, H = prefixes(w), prefixes(v)
    f = Poly.from_list([2 ** S(j) for j in reversed(range(K))], T, domain=QQ)
    mod = Poly(T**K - Q(1, 2**A), T, domain=QQ)
    g = invert(f, mod)
    gp = [Q(g.nth(j)) for j in range(K)]
    gd = lcm(*(a.denominator for a in gp))
    gn = [int(a * gd) for a in gp]
    exponents = [H(j - z) for j, z in enumerate(c)]
    shift = max(0, -min(exponents))
    rhs = [m**z * 2 ** (e + shift) for z, e in zip(c, exponents)]
    B = [
        Q(
            2**A * sum(gn[t] * rhs[j - t] for t in range(j + 1))
            + sum(gn[t] * rhs[j - t + K] for t in range(j + 1, K)),
            gd * 2 ** (A + shift),
        )
        for j in range(K)
    ]
    need(min(B) > 0, 'positive full support')
    return B


def lap_repair():
    rows = json.loads((ROOT / 'assets/convolutions.json').read_text())
    ans = []
    for idx in (2, 4):
        r = rows[idx]
        print('reconstruct', idx, r['name'], flush=True)
        w, v, c = tuple(r['source']), tuple(r['target']), r['carries']
        m, b = r['m'], r['offset']
        K, A = len(w), sum(w)
        D = 2**A - m**K
        S, H = prefixes(w), prefixes(v)
        X, Y = literal(w, m, b), literal(v, m, b)
        B = coefficients(r)
        U0 = Q(m) ** c[0] * Q(2) ** H(-c[0])
        alpha = sum(z * Q(m) ** (-t) for t, z in enumerate(B)) / U0
        gamma = Y[-c[0] % K] - alpha * X[0]

        def bad(a, g):
            return gcd(lcm(a.denominator, g.denominator), abs(D))

        oldbad = bad(alpha, gamma)
        need(oldbad == r['projection_bad'], 'original projection')
        q = X[0].denominator
        target = Y[-c[0] % K]
        need(q % target.denominator == 0, 'retained actual conductor containment')
        Nx = int(q * X[0])
        Ny = int(q * target)
        R = Q(2**A, m**K)
        t = max(range(K), key=lambda t: B[t] * Q(m) ** (-t))
        delta = B[t] * Q(m) ** (-t) * (R - 1) / U0
        need(delta > 0, 'one forward lap opens a real interval')
        L = 1
        while delta * L <= 2 * q:
            L *= 2
        residue = (L * Ny * pow(Nx, -1, q)) % q if q > 1 else 0
        lower = alpha * L
        a = residue + q * ((lower - residue) // q + 1)
        newalpha = Q(a, L)
        need(alpha < newalpha < alpha + delta, 'interior alpha')
        split = (newalpha - alpha) / delta
        beta = {j: z for j, z in enumerate(B)}
        beta[t] = B[t] * (1 - split)
        beta[t + K] = B[t] * split * 2**A
        need(min(beta.values()) > 0, 'all lifted weights positive')
        reduced = [
            sum(z * Q(2) ** (-A * (s // K)) for s, z in beta.items() if s % K == t)
            for t in range(K)
        ]
        need(reduced == B, 'lap-reduced coefficients unchanged')
        slope = sum(z * Q(m) ** (-j) for j, z in beta.items()) / U0
        need(slope == newalpha, 'new formal affine slope')
        newgamma = target - newalpha * X[0]
        need(newalpha.denominator & (newalpha.denominator - 1) == 0, 'dyadic alpha')
        need(newgamma.denominator & (newgamma.denominator - 1) == 0, 'dyadic gamma')
        need(bad(newalpha, newgamma) == 1, 'whole D repaired')
        qx = X[0].denominator
        xn = [int(qx * x) for x in X]
        den = lcm(*(z.denominator for z in B))
        bn = [int(z * den) for z in B]
        for j in range(K):
            weights = [z * 2 ** (S(j - t) + A) for t, z in enumerate(bn)]
            mass = sum(weights)
            need(
                Q(mass, den * 2**A) == Q(m) ** c[j] * Q(2) ** H(j - c[j]),
                'all exact window equations',
            )
            avg = Q(sum(z * xn[(j - t) % K] for t, z in enumerate(weights)), qx * mass)
            E = (Y[(j - c[j]) % K] - avg) / b
            ed = E.denominator
            for p in (2, m):
                while ed % p == 0:
                    ed //= p
            need(ed == 1, 'crossing correction localized')
        aa, gg = newalpha, newgamma
        k = -c[0] % K
        for j in range(K):
            f = v[(k + j) % K]
            need(
                aa * X[j] + gg == Y[(k + j) % K], 'target values from lifted projection'
            )
            need(bad(aa, gg) == 1, 'all projected states integral at D')
            an = aa * Q(2) ** (w[j] - f)
            gn = (m * gg + b * (1 - aa)) / 2**f
            need(
                aa * m / 2**f == an * m / 2 ** w[j]
                and (m * gg + b) / 2**f == an * b / 2 ** w[j] + gn,
                'both affine incidences',
            )
            aa, gg = an, gn
        need((aa, gg) == (newalpha, newgamma), 'lifted formal affine state closes')
        rec = dict(
            name=r['name'],
            row=idx,
            K=K,
            A=A,
            source_q=q,
            target_q=target.denominator,
            chosen_residue=t,
            split=str(split),
            alpha=str(newalpha),
            gamma=str(newgamma),
            old_projection_bad=oldbad,
            new_projection_bad=bad(newalpha, newgamma),
            old_beta_bad=gcd(den, abs(D)),
            new_beta_bad=gcd(lcm(*(z.denominator for z in beta.values())), abs(D)),
            support=len(beta),
            max_shift=max(beta),
            target_primitive=period(v),
            L_power=L.bit_length() - 1,
        )
        ans.append(rec)
        print(
            json.dumps(
                {
                    k: val
                    for k, val in rec.items()
                    if k not in ('split', 'alpha', 'gamma')
                }
            ),
            flush=True,
        )
    return ans
