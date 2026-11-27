"""Full-prefix cofactor identities, complete content and restricted-degree limits."""

import math

import flint
from common import (
    Q,
    asset,
    coefficients,
    gauge,
    integral,
    nullspace,
    require,
    residue,
    rq,
    vprime,
    word,
)


def image(P, cs, n, a):
    weights = [2**i * a ** (n - i) for i in range(n + 1)]
    B = [sum(P[i] * cs[j - i] for i in range(min(j + 1, len(P)))) for j in range(n + 1)]
    slope = sum(P[i] * weights[i] for i in range(len(P)))
    intercept = sum(B[i] * weights[i] for i in range(n + 1))
    cost = sum(abs(P[i]) * weights[i] for i in range(len(P)))
    return slope, intercept, cost


def test(kind, m, k, explicit_minors=True):
    n, N = m + k - 1, m + 2 * k - 1
    letters, seed, a, eta = word(kind, 8000)
    cs, clocks = coefficients(letters, eta)
    C = [[cs[m + i + j] for j in range(k)] for i in range(1, k)]
    basis = nullspace(C, k)
    if len(basis) != 1:
        if explicit_minors:
            require(
                'deficient cofactor matrix has zero maximal minors',
                all(
                    flint.fmpz_mat(
                        [[row[l] for l in range(k) if l != j] for row in C]
                    ).det()
                    == 0
                    for j in range(k)
                ),
            )
        return None
    if explicit_minors:
        u = [
            (-1) ** j
            * int(
                flint.fmpz_mat(
                    [[row[l] for l in range(k) if l != j] for row in C]
                ).det()
            )
            for j in range(k)
        ]
    else:
        u = integral(basis[0])
    require(
        'cofactor direction in the complete row kernel',
        any(u) and all(sum(x * y for x, y in zip(row, u)) == 0 for row in C),
    )
    P = list(reversed(u))
    require(
        'global carry cancellation after the complete prefix',
        all(sum(P[i] * cs[j - i] for i in range(k)) == 0 for j in range(n + 1, N)),
    )
    slope, intercept, cost = image(P, cs, n, a)
    require(
        'raw prefix price before content',
        cost == a**m * sum(abs(P[i]) * 2**i * a ** (k - 1 - i) for i in range(k)),
    )
    Ws, W = [], 0
    for j in range(N):
        W = a * W + cs[j] * 2**j
        Ws.append(W)
    for Y in (0, 1, 8):
        carried = sum(
            u[j] * Q(a ** (m + j) * Y + Ws[m + j], 2 ** (m + j + 1)) for j in range(k)
        )
        require(
            'cofactor affine image identity',
            slope * Y + intercept == 2 ** (n + 1) * carried,
        )
        if explicit_minors:
            determinant = int(
                flint.fmpz_mat(
                    [
                        [a ** (m + i + j) * Y + Ws[m + i + j] for j in range(k)]
                        for i in range(k)
                    ]
                ).det()
            )
            require(
                'integer Hankel determinant identity',
                determinant == 2 ** ((k - 1) * n) * (slope * Y + intercept),
            )
    original = ((a - 2) * slope, eta * slope + intercept)
    content = math.gcd(*original)
    if not content:
        return None
    primitive = tuple(z // content for z in original)
    require('complete original-coordinate gcd', math.gcd(*primitive) == 1)
    H = clocks[N] + 1
    original_rho = (residue(letters, H, a, eta) - eta) * pow(a - 2, -1, 2**H) % 2**H
    V = vprime((primitive[0] * original_rho + primitive[1]) % 2**H, 2)
    extended_H = len(letters)
    extended_rho = (
        (residue(letters, extended_H, a, eta) - eta)
        * pow(a - 2, -1, 2**extended_H)
        % 2**extended_H
    )
    extended_V = vprime((primitive[0] * extended_rho + primitive[1]) % 2**extended_H, 2)
    require(
        'exact horizon and separately observed extension',
        V == (extended_V if extended_V is not None and extended_V < H else None),
    )
    root = -Q(primitive[1], primitive[0]) if primitive[0] else None
    if seed is not None and primitive[0] * seed + primitive[1] == 0:
        require('actual root not counted as exact gain', V is None and root == seed)
    if root is not None and root > 0 and root.denominator == 1 and V is not None:
        require(
            'admissible integer root incompatible with certified exact bit',
            (int(root) - original_rho) % 2**H != 0,
        )
    return dict(
        m=m, k=k, H=H, V=V, extended_V=extended_V, slope_v3=vprime(primitive[0], 3)
    )


def large_windows():
    letters, _, _, _ = word('tm', 8000)
    cs, _ = coefficients(letters)
    anchors = [0] + [j for j, c in enumerate(cs) if j and c]
    values, unresolved, total = [], 0, 0
    for anchor in (12, 20, 40):
        r = anchors[anchor]
        before, after = r - anchors[anchor - 1], anchors[anchor + 1] - r
        for k in sorted({before + 1, before + 2, after + 1, before + after + 1}):
            result = test('tm', r - k + 1, k, explicit_minors=False)
            require(
                'large two-sided window has one nonzero cofactor direction',
                result is not None,
            )
            values.append(result['slope_v3'])
            total += 1
            unresolved += result['V'] is None
            if anchor == 40 and k == 128:
                require(
                    'full content defeats raw prefix lower bound',
                    result['m'] == 1203 and result['slope_v3'] == 1147,
                )
    require(
        'declared eleven windows and four unresolved minimal horizons',
        total == 11
        and unresolved == 4
        and values == [147, 147, 125, 106, 365, 365, 331, 300, 1330, 1266, 1147],
    )


def degree_caps():
    cases = [
        ('real26', 68),
        ('tm', 40),
        ('tm', 60),
        ('tm', 80),
        ('balanced', 44),
        ('burst', 44),
        ('burst', 48),
    ]
    for kind, n in cases:
        letters, seed, a, eta = word(kind, 4096)
        cs, clocks = coefficients(letters, eta)
        N = (19 * n + 5) // 10
        H, rho = clocks[N] + 1, residue(letters, clocks[N] + 1, a, eta)
        family = 'real' if kind == 'real26' else kind
        poly = next(p for p in asset(family, 'polygon') if p['n'] == n)
        ranks = []
        for cap in range(N - n - 1, n + 1):
            basis = nullspace(
                [[cs[j - i] for i in range(cap + 1)] for j in range(n + 1, N)], cap + 1
            )
            images = []
            for direction in basis:
                P = integral(direction)
                slope, intercept, cost = image(P, cs, n, a)
                images.append((slope, intercept))
                content = math.gcd(slope, intercept)
                if not content:
                    continue
                z = (slope // content, intercept // content)
                full_cost, raw_cost = gauge(poly, z), Q(cost, content)
                require(
                    'complete quotient cost against cleared lift',
                    0 < full_cost <= raw_cost,
                )
                if kind == 'real26' and cap == N - n - 1:
                    V = vprime((z[0] * rho + z[1]) % 2**H, 2)
                    gain = Q(2**V) / full_cost if V is not None else None
                    require(
                        'high valuation does not pay primitive projected height',
                        cap == 60
                        and H == 196
                        and V == 194
                        and z[0] * (seed + 1) + z[1] != 0
                        and gain is not None
                        and Q(1, 2**237) < gain < Q(1, 2**236),
                    )
            ranks.append(int(flint.fmpz_mat(images).rank()) if images else 0)
        require(
            'complete restricted-degree ranks return at the next cap',
            ranks[0] == 1 and all(rank == 2 for rank in ranks[1:]),
        )
        if kind == 'real26':
            best = asset('real', 'selection')[0]['best']
            require(
                'full optimum remains far above the cofactor direction',
                2**24 < rq(best['gain']) < 2**25,
            )


def reciprocal():
    cases = 0
    for kind in ('tm', 'burst', 'balanced', 'real26', 'real43'):
        letters, _, a, eta = word(kind, 2400)
        cs, _ = coefficients(letters, eta)
        G0, Ws, g, w = [], [], Q(0), 0
        for j, c in enumerate(cs):
            g, w = (a * g + c) / 2, a * w + c * 2**j
            G0.append(g)
            Ws.append(w)
        for r in [j for j, c in enumerate(cs[:500]) if j and c][:110]:
            for k in (2, 3, 4, 6, 8, 12):
                m = r - k + 1
                if m < 0 or r + k - 1 >= len(cs) or any(cs[m + 1 : r]):
                    continue
                vs = [Q(1)]
                for i in range(1, k):
                    vs.append(
                        -sum(Q(cs[r + l]) * vs[i - l] for l in range(1, i + 1)) / cs[r]
                    )
                R = sum(vs[i] * Q(2, a) ** i for i in range(k))
                for Y in (0, 1, 2):
                    determinant = int(
                        flint.fmpz_mat(
                            [
                                [a ** (m + i + j) * Y + Ws[m + i + j] for j in range(k)]
                                for i in range(k)
                            ]
                        ).det()
                    )
                    Gr = G0[r] + Q(a, 2) ** r * Q(Y, 2)
                    expected = (
                        (-1) ** (k * (k - 1) // 2)
                        * Q(cs[r], 2) ** (k - 1)
                        * (Q(cs[r], 2) + (Gr - Q(cs[r], 2)) * R)
                    )
                    require(
                        'sparse reciprocal determinant identity',
                        Q(determinant, 2 ** (k * (m + k))) == expected,
                    )
                if kind == 'tm':
                    require(
                        'past-zero hypothesis makes increasing-ramp repair trivial',
                        R == 1,
                    )
                if kind == 'burst' and r == 16 and k == 2:
                    require(
                        'positive deposits do not make reciprocal positive',
                        cs[r] == 1 and cs[r + 1] == 2 and R == -Q(1, 3),
                    )
                cases += 1
    require('reciprocal test coverage is nonempty', cases > 0)
    print(f'{cases} sparse reciprocal windows checked in original coordinates')


def run():
    for kind in ('real26', 'tm', 'burst', 'balanced', 'plus7', 'minus5', 'five1'):
        for m, k in ((2, 2), (8, 4), (14, 8), (27, 12)):
            test(kind, m, k)
    large_windows()
    degree_caps()
    reciprocal()
    print(
        '28 small and 11 large cofactor tests, seven complete degree-cap families and roots passed'
    )
