"""Exact scope checks for target minima, refinements and root repairs."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from . import image_lifts as il
from .linear_checks import coefficients, evaluate, val


def ck(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def norm(poly, b):
    return sum(abs(a) * b**i for i, a in enumerate(poly))


def digits(bank, h, count):
    a = 3 * (bank - 1) // 2
    out = [1]
    for _ in range(count):
        c = h * (a % 2)
        out.append(c)
        a = 3 * (a - c) // 2
    return out


def optimum(a, h, N):
    if not N:
        return [0, 0], 0
    M = abs(a)
    s = 1 if a > 0 else -1
    sigma = -1 if N > 0 else 1
    g = gcd(h, 1 - a)
    ck(N % g == 0, 'minimum odd divisibility')
    m = h // g
    t = (N // g) * pow(sigma * s * ((1 - a) // g), -1, m) % m if m > 1 else 0
    c = sigma * s * t
    E = [-N - c * a, c]
    ck(abs(N) >= M * t, 'minimum attainment size')
    ck(evaluate(E, a) == -N and sum(E) % h == 0, 'minimum evaluations')
    ck(norm(E, M) == abs(N), 'minimum norm')
    return E, t


def minimum_checks(data):
    previous = {}
    for w in data['rows']:
        a, p, L, J, nu, h = [w[k] for k in ('bank', 'p', 'L', 'J', 'nu', 'h')]
        label = w['label']
        h0 = {'digit_h5_bank7': 5, 'digit_h3_bank7': 3}.get(label)
        f = digits(a, h0, nu + 5) if h0 else coefficients(label, nu + 5)
        r = evaluate(f, 2 * pow(p, -1, 2**nu), 2**nu)
        B = sum(f[i] * 2**i * p ** (L - i) for i in range(L + 1))
        ck(r == a % 2**nu, 'same ordinary bank')
        ck((p**L * a - B) % 2**J == 0, 'integral target')
        N = (p**L * a - B) // 2**J
        ck(w['N'] == N and 2 * abs(N) < 2 ** (nu - J), 'moderate target')
        E, t = optimum(a, h, N)
        ck(w['E'] == E and t == w['t'] and abs(N) == w['minimum'], 'retained optimum')
        if label in previous:
            L0, B0, E0 = previous[label]
            Et = [p ** (L - L0) * x for x in E0]
            Et[0] += (B - p ** (L - L0) * B0) // 2**J
            ck(evaluate(Et, a) == -N, 'minimum transport')
        previous[label] = (L, B, E)
    count = 0
    for a in list(range(-15, 0, 2)) + list(range(1, 16, 2)):
        for h0 in (1, 3, 5, 7, 9, 15):
            f = digits(a, h0, 200)
            if not any(f[1:40]):
                continue
            for L in (20, 30, 40):
                h = gcd(*f[1:L])
                if not h:
                    continue
                B = sum(f[i] * 2**i * 3 ** (L - i) for i in range(L + 1))
                N = (3**L * a - B) // 2
                E, _ = optimum(a, h, N)
                r = evaluate(f, 2 * pow(3, -1, 2 ** (4 * L)), 2 ** (4 * L))
                ck(r == a % 2 ** (4 * L), 'small bank consistency')
                ck(
                    evaluate(E, r, 2 ** (4 * L - 1)) == (-N) % 2 ** (4 * L - 1),
                    'small target congruence',
                )
                count += 1
    ck(count == 270 and data['small_checks'] == 270, 'small minimum domain')
    return True


def transport_checks(rows):
    for w in rows:
        p, L0, L, nu0, nu, J, D, b, h = [
            w[k] for k in ('p', 'L0', 'L', 'nu0', 'nu', 'J', 'D', 'b', 'h')
        ]
        f = coefficients(w['label'], nu + 5)
        r = evaluate(f, 2 * pow(p, -1, 2**nu), 2**nu)
        B0 = sum(f[i] * 2**i * p ** (L0 - i) for i in range(L0 + 1))
        B = sum(f[i] * 2**i * p ** (L - i) for i in range(L + 1))
        n0, n = nu0 - J, nu - J
        t0 = (-(p**L0 * r - B0) // 2**J) % 2**n0
        t = (-(p**L * r - B) // 2**J) % 2**n
        E0, Et, Es, Er = [w[k] for k in ('E0', 'transport', 'scalar', 'reduced')]
        ck(evaluate(E0, r, 2**n0) == t0, 'old target')
        expected = [p ** (L - L0) * v for v in E0]
        expected[0] += (B - p ** (L - L0) * B0) // 2**J
        ck(expected == Et, 'full numerator transport')
        ck(
            Es == [a + 2**n0 * d for a, d in zip(Et, w['delta'])],
            'restricted Hensel correction',
        )
        ck(
            all(evaluate(E, r, 2**n) == t and sum(E) % h == 0 for E in (Es, Er)),
            'two new targets',
        )
        difference = [a - bb for a, bb in zip(Er, Et)]
        ck(evaluate(difference, r, 2**n0) == 0, 'full old kernel correction')
        ck(any(x % 2**n0 for x in difference), 'not coefficientwise old multiples')
        ck(norm(Er, b) < norm(Es, b), 'strict cost improvement')
    return True


def binary_kernel_checks():
    for D, n, h, r, bit in product((1, 2, 3), (1, 2, 3), (1, 3, 5), (1, 3, 5), (0, 1)):
        mod = 2**n
        rp = r + bit * mod
        basis = [[mod * h] + [0] * D]
        for k in range(1, D + 1):
            a = pow(r, k, mod)
            a += mod * ((1 - a) * pow(mod, -1, h) % h) if h > 1 else 0
            row = [-a] + [0] * D
            row[k] = 1
            basis.append(row)
        eps = [evaluate(row, rp) // mod % 2 for row in basis]
        ck(eps[0] == 1, 'constant pivot exists')
        refined = [[2 * x for x in basis[0]]]
        refined += [
            [a - eps[i] * b for a, b in zip(basis[i], basis[0])]
            for i in range(1, D + 1)
        ]
        ck(
            all(
                evaluate(row, rp, 2 * mod) == 0 and sum(row) % h == 0 for row in refined
            ),
            'new basis membership',
        )
        for c in product((0, 1), repeat=D + 1):
            parity = sum(a * b for a, b in zip(c, eps)) % 2
            old = [sum(c[i] * basis[i][j] for i in range(D + 1)) for j in range(D + 1)]
            ck(
                (evaluate(old, rp, 2 * mod) == 0) == (parity == 0),
                'kernel bit equation',
            )
            if not parity:
                d = [(c[0] + sum(c[i] * eps[i] for i in range(1, D + 1))) // 2] + list(
                    c[1:]
                )
                rebuilt = [
                    sum(d[i] * refined[i][j] for i in range(D + 1))
                    for j in range(D + 1)
                ]
                ck(rebuilt == old, 'integral basis completeness')
    return True


def quadratic_checks(rows):
    for w in rows:
        L, nu, D = w['L'], w['nu'], w['D']
        f = coefficients('quadratic', nu + 5)
        r = evaluate(f, 2 * pow(3, -1, 2**nu), 2**nu)
        ck((r * r + r - 4) % 2**nu == 0 and r % 2, 'quadratic value')
        V = w['image']
        ck(
            len(V) == D + 1
            and V[0] % 2
            and V[1] % 2
            and all(x % 2 == 0 for x in V[2:]),
            'prescribed reduction',
        )
        ck(evaluate(V, r, 2**nu) == 0, 'quadratic contact')
        B = sum(f[i] * 2**i * 3 ** (L - i) for i in range(L + 1))
        base = [-B, 3**L] + [0] * (D - 1)
        ck([a + 2 * b for a, b in zip(base, w['E'])] == V, 'quadratic target')
        u = v = 0
        for a in reversed(V):
            u, v = 4 * v + a, u - v
        R = u * u - u * v - 4 * v * v
        ck(
            w['resultant'] == R and R != 0 and R % 2**nu == 0,
            'nonzero norm divisibility',
        )
        ck(
            abs(R) <= norm(V, 3) ** 2 and norm(V, 3) ** 2 >= 2**nu,
            'norm height lower bound',
        )
    return True


def rational_checks(rows):
    for w in rows:
        a, c = w['bank']
        L, nu, b = w['L'], w['nu'], w['b']
        state = a
        f = []
        for _ in range(nu + 6):
            digit = state % 2
            f.append(digit)
            state = 3 * (state - c * digit) // 2
        V, P = w['image'], w['source']
        ck(evaluate(V, F(a, c)) == 0, 'rational root retained')
        ck(all(evaluate(V, -z) != 0 for z in range(1, b + 1)), 'no integer root')
        ck(P[1][0] == 1, 'rational prescribed coefficient')
        for i in range(L + 1):
            ck(
                P[0][i] + sum(P[1][j] * f[i - j] for j in range(i + 1)) == 0,
                'rational numerator',
            )
        ck(
            [sum(x * 2**i * 3 ** (L - i) for i, x in enumerate(row)) for row in P] == V,
            'rational complete image',
        )
        r = evaluate(f, 2 * pow(3, -1, 2**nu), 2**nu)
        ck(evaluate(V, r, 2**nu) == 0, 'rational contact')
        W = sum(
            abs(x) * 2**i * 3 ** (L - i) * b**k
            for k, row in enumerate(P)
            for i, x in enumerate(row)
        )
        g = gcd(*V)
        ck(
            il.floorlog(F(2**nu * (g >> val(g)), W)) == w['gain_floor'],
            'rational full gain',
        )
    return True


def root_division_checks(rows, windows, minima):
    for w in rows:
        label, a, L = w['label'], w['bank'], w['L']
        p = 5 if label == 'five_cycle' else 3
        if w['constructed_optimum']:
            m = next(row for row in minima if row['label'] == label and row['L'] == L)
            f = coefficients(label, w['old_contact'] + 5)
            correction = [2 * x for x in m['E']]
            P, _, _, _ = il.source_from_image(f, p, L, 1, 1, correction)
            P[1][0] += 1
            for i in range(L + 1):
                P[0][i] -= f[i]
        else:
            P = next(
                row['source']
                for row in windows
                if row['label'] == label and row['L'] == L
            )
        Q = w['source_quotient']
        V = w['image_quotient']
        D = len(P) - 1
        for i in range(L + 1):
            for j in range(1, D + 1):
                expected = (Q[j - 1][i] if j else 0) - (a * Q[j][i] if j < D else 0)
                ck(P[j][i] == expected, 'literal quotient nonconstant coefficients')
        ck(
            [sum(x * 2**i * p ** (L - i) for i, x in enumerate(row)) for row in Q] == V,
            'literal quotient image',
        )
        ck(V[0] % 2 and all(x % 2 == 0 for x in V[1:]), 'unit quotient')
        original = [
            sum(x * 2**i * p ** (L - i) for i, x in enumerate(row)) for row in P
        ]
        ck(evaluate(original, a) == 0, 'original root')
        ck(evaluate(V, a) % 2 and w['new_contact'] == 0, 'division loses all contact')
        W = sum(
            abs(x) * 2**i * p ** (L - i) * 16**j
            for j, row in enumerate(P)
            for i, x in enumerate(row)
        )
        WQ = sum(
            abs(x) * 2**i * p ** (L - i) * 16**j
            for j, row in enumerate(Q)
            for i, x in enumerate(row)
        )
        ck(16 * WQ <= D * W, 'full synthetic division cost')
        ck(gcd(*V) <= abs(evaluate(V, a)) <= WQ, 'quotient integer ceiling')
    return True
