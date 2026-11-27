"""Exact tail, mixed-split and norm-product fixtures; finite controls only."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod

from .checks import require
from .cosets import image
from .singleton import probe, split_basis


def vp(n, p):
    require(n, 'exact check: n')
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def padic(x, p):
    x = Q(x)
    if not x:
        return Q(0)
    v = vp(x.numerator, p) - vp(x.denominator, p)
    return Q(p) ** (-v)


def hist(z0, T, p=3, sig=1):
    z, bits, a, e = ([z0], [], [1], [0])
    for t in range(T):
        b = int(z[-1] % 2 == 0)
        bits.append(b)
        z.append(p * z[-1] // 2 if b else (z[-1] + sig) // 2)
        a.append(p * a[-1] if b else a[-1])
        e.append(p * e[-1] if b else e[-1] + sig * 2**t)
        require(
            2 ** (t + 1) * z[-1] == a[-1] * z0 + e[-1],
            'exact check: 2 ** (t + 1) * z[-1] == a[-1] * z0 + e[-1]',
        )
        if p == 5 and sig == 1:
            require(z[-1] % 3 == 1, 'exact check: z[-1] % 3 == 1')
    return (z, bits, a, e)


def tail_tests():
    records = []
    for z0, ts in [
        (704, [12, 13, 14, 16]),
        (77672, [18, 19, 20, 28]),
        (704, [21, 31, 37, 41]),
    ]:
        r = probe(z0, ts)
        a = r['kernel_multiplier_after_split']
        W = r['branch_difference']
        w = W[0] * z0 + W[1]
        lam = Q(w, abs(W[0]) + abs(W[1]))
        q, rr = (r['coefficient_step'], r['coefficient_residue'])
        hh = hist(z0, max(ts) + r['mismatch'] + 1)
        eps = 1 if hh[1][ts[r['singleton_index']] + r['mismatch']] else -1
        bad_old_error = None
        above_limit = None
        for j in range(-50, 51):
            y = eps * (rr + q * j)
            if not y:
                continue
            A, B = (a + y * W[0], -a * z0 + y * W[1])
            g = gcd(A, B)
            ev = (A * z0 + B) // g
            m = abs(ev) // 2 ** vp(ev, 2)
            H = abs(A) + abs(B)
            actual = Q(2 ** vp(ev, 2), H // g)
            require(
                actual == Q(abs(y) * w, H) / m,
                'exact check: actual == Q(abs(y) * w, H) / m',
            )
            require(actual <= Q(z0, m), 'exact check: actual <= Q(z0, m)')
            D, U = (a * (1 + z0), abs(y) * (abs(W[0]) + abs(W[1])))
            rel = abs(Q(abs(y) * w, H) / lam - 1)
            if U > D:
                require(rel <= Q(D, U - D), 'exact check: rel <= Q(D, U - D)')
            if rel > Q(D, U) and bad_old_error is None:
                bad_old_error = dict(
                    j=j,
                    y=y,
                    relative_error=rel,
                    claimed_bound=Q(D, U),
                    repaired_bound=Q(D, U - D),
                )
            if actual > lam / m and above_limit is None:
                above_limit = dict(
                    j=j,
                    y=y,
                    content=g,
                    odd_cofactor=m,
                    ratio=actual,
                    limiting_ratio=lam / m,
                )
        records.append(
            dict(
                z0=z0,
                times=ts,
                a=a,
                W=W,
                direction=lam,
                old_error_counterexample=bad_old_error,
                above_limit=above_limit,
            )
        )
    row = probe(704, [12, 13, 14, 16])
    a, W = (row['kernel_multiplier_after_split'], row['branch_difference'])
    g, M = (5550525, 309)
    w = 704 * W[0] + W[1]
    found = []
    for sign in (-1, 1):
        yq = Q(sign * g * 2**M, w)
        if yq.denominator != 1:
            continue
        y = int(yq)
        h = hist(704, 20)
        sign_branch = 1 if h[1][row['singleton_time']] else -1
        if (sign_branch * y - row['coefficient_residue']) % row['coefficient_step']:
            continue
        A, B = (a + y * W[0], -704 * a + y * W[1])
        if gcd(A, B) != g:
            continue
        require(
            (704 * A + B) // g == sign * 2**M,
            'exact check: (704 * A + B) // g == sign * 2 ** M',
        )
        ratio = Q(2**M, (abs(A) + abs(B)) // g)
        direction = Q(w, abs(W[0]) + abs(W[1]))
        require(ratio > direction, 'exact check: ratio > direction')
        found.append(
            dict(
                sign=sign, raw_precision=M, content=g, ratio=ratio, direction=direction
            )
        )
    require(found, 'exact check: found')
    z0, ts, c = (4, [0, 6, 11], [1, -2, 1])
    hh = hist(z0, 12)
    require(
        sum(c) == sum((ci * hh[0][t] for ci, t in zip(c, ts))) == 0,
        'exact check: sum(c) == sum((ci * hh[0][t] for ci, t in zip(c, ts))) == 0',
    )
    require(
        image(hh, ts, c, 0) == [563, -2252],
        'exact check: image(hh, ts, c, 0) == [563, -2252]',
    )
    a, W, y = (1689, [1728, 3328], 2)
    F = [a + y * W[0], -a * z0 + y * W[1]]
    require(image(hh, ts, c, 1) == F, 'exact check: image(hh, ts, c, 1) == F')
    U, D, H = (abs(y) * sum(map(abs, W)), a * (1 + z0), sum(map(abs, F)))
    old_error = dict(
        z0=z0,
        times=ts,
        coefficients=c,
        a=a,
        W=W,
        y=y,
        relative_error=Q(abs(U - H), H),
        claimed_bound=Q(D, U),
        repaired_bound=Q(D, U - D),
    )
    require(
        U > D and old_error['relative_error'] > old_error['claimed_bound'],
        "exact check: U > D and old_error['relative_error'] > old_error['claimed_bound']",
    )
    require(
        old_error['relative_error'] <= old_error['repaired_bound'],
        "exact check: old_error['relative_error'] <= old_error['repaired_bound']",
    )
    return dict(
        banks=records,
        attained_tail_counterexample=found,
        relative_error_counterexample=old_error,
    )


def mixed_split_tests():
    rows = []
    for z0, ts, shift in [
        (28, [5, 6, 7, 9], 2),
        (837800, [25, 26, 29, 30], 3),
        (63728128, [33, 34, 38, 39], 3),
    ]:
        h = hist(z0, max(ts) + shift + 1)
        d, basis = split_basis(h, ts)
        k, N = (shift - 1, max(ts))
        require(
            all((len({h[1][t + j] for t in ts}) == 1 for j in range(k))),
            'exact check: all((len({h[1][t + j] for t in ts}) == 1 for j in range(k)))',
        )
        S = [i for i, t in enumerate(ts) if h[1][t + k]]
        require(len(S) == 2, 'exact check: len(S) == 2')
        o = sum(h[1][ts[0] : ts[0] + k])
        L = N + k
        Ws = [
            [
                2 * h[2][t + k] * 2 ** (N - t),
                (2 * h[3][t + k] - 2 ** (t + k)) * 2 ** (N - t),
            ]
            for t in ts
        ]
        for n, c in enumerate(basis):
            leading = 3**o * d if n == 0 else 0
            prediction = [
                leading + sum((c[i] * Ws[i][0] for i in S)),
                -z0 * leading + sum((c[i] * Ws[i][1] for i in S)),
            ]
            require(
                image(h, ts, c, shift) == prediction,
                'exact check: image(h, ts, c, shift) == prediction',
            )
        V = image(h, ts, basis[1], shift)
        f = image(h, ts, basis[0], shift)
        evaluation = V[0] * z0 + V[1]
        require(
            evaluation
            == 2**L * sum((basis[1][i] * (2 * h[0][ts[i] + k] - 1) for i in S)),
            'exact check: evaluation == 2 ** L * sum((basis[1][i] * (2 * h[0][ts[i] + k] - 1) for i in S))',
        )
        lam = Q(abs(evaluation), sum((abs(x) for x in V)))
        require(lam <= z0, 'exact check: lam <= z0')
        rows.append(
            dict(
                z0=z0,
                times=ts,
                split=S,
                coefficients=basis[1],
                formal_direction=V,
                generator=f,
                limit=lam,
            )
        )
    return rows


def sadic_tests():
    capped_failure, run_failure = (None, None)
    cases = 0
    tensor_cases = 0
    determinant_cases = 0
    augmented_cases = 0
    for p, sig, starts in [
        (3, 1, range(2, 65)),
        (3, -1, range(3, 32)),
        (5, 1, range(4, 65, 3)),
    ]:
        for z0 in starts:
            h = hist(z0, 28, p, sig)
            C = Q(h[3][-1], h[2][-1])
            for t in range(1, 27):
                A, E, z = (h[2][t], h[3][t], h[0][t])
                if not E or not z:
                    continue
                v = vp(E, p)
                e = min(v, vp(A, p))
                X, Y = (A // p**e, E // p**e)
                ep = Q(A * C - E, 2**t)
                if not ep:
                    continue
                byplace = [(C * X - Y, Q(X)), (Q(z0 * X + Y), Q(X)), (Q(X), Q(Y))]
                norms = [abs, lambda x: padic(x, 2), lambda x: padic(x, p)]
                actual = prod(
                    (norms[i](x) for i, pair in enumerate(byplace) for x in pair)
                )
                prediction = abs(ep) * Q(2) ** (-vp(z, 2)) * Q(p) ** (-v)
                require(actual == prediction, 'exact check: actual == prediction')
                wrong = abs(ep) * Q(2) ** (-vp(z, 2)) * Q(p) ** (-e)
                if (
                    p == 3
                    and sig == 1
                    and (vp(A, p) > 0)
                    and (actual != wrong)
                    and (capped_failure is None)
                ):
                    capped_failure = dict(
                        z0=z0,
                        t=t,
                        A=A,
                        E=E,
                        z=z,
                        e=e,
                        v=v,
                        actual=actual,
                        capped_prediction=wrong,
                        epsilon=ep,
                    )
                trailing = 0
                for b in reversed(h[1][:t]):
                    if not b:
                        break
                    trailing += 1
                if p == 3 and sig == 1 and (e != trailing) and (run_failure is None):
                    run_failure = dict(
                        z0=z0, t=t, A=A, E=E, z=z, e=e, trailing=trailing
                    )
                for D in (2, 3):
                    lifted = prod(
                        (
                            norms[i](pair[0] ** (D - j) * pair[1] ** j)
                            for i, pair in enumerate(byplace)
                            for j in range(D + 1)
                        )
                    )
                    require(
                        lifted == actual ** (D * (D + 1) // 2),
                        'exact check: lifted == actual ** (D * (D + 1) // 2)',
                    )
                cases += 1
            times = [3, 7, 11]
            vals = []
            for t in times:
                A, E = (h[2][t], h[3][t])
                if not E or not A * C - E or (not h[0][t]):
                    break
                e = min(vp(E, p), vp(A, p))
                X, Y = (A // p**e, E // p**e)
                vals.append([(C * X - Y, Q(X)), (Q(z0 * X + Y), Q(X)), (Q(X), Q(Y))])
            if len(vals) == 3:
                single = [
                    prod((norms[v](x) for v, pa in enumerate(row) for x in pa))
                    for row in vals
                ]
                tensor = prod(
                    (
                        norms[v](prod((vals[i][v][eps[i]] for i in range(3))))
                        for v in range(3)
                        for eps in product((0, 1), repeat=3)
                    )
                )
                require(
                    tensor == prod(single) ** 4,
                    'exact check: tensor == prod(single) ** 4',
                )
                tensor_cases += 1
            for s, t in combinations([0, 3, 7, 11, 19, 27], 2):
                Ew = 2 ** (t - s) * h[0][t] - h[2][t] // h[2][s] * h[0][s]
                det = h[2][s] * h[3][t] - h[2][t] * h[3][s]
                require(
                    det == h[2][s] * 2**s * Ew,
                    'exact check: det == h[2][s] * 2 ** s * Ew',
                )
                if not Ew:
                    continue
                first_zero = next((j - s for j in range(s, t) if not h[1][j]))
                require(vp(Ew, 2) == first_zero, 'exact check: vp(Ew, 2) == first_zero')
                residual = abs(Ew) // (2 ** vp(Ew, 2) * p ** vp(Ew, p))
                require(
                    abs(det) * padic(det, 2) * padic(det, p) == residual >= 1,
                    'exact check: abs(det) * padic(det, 2) * padic(det, p) == residual >= 1',
                )
                determinant_cases += 1
            for s, t, u in combinations([0, 3, 7, 11, 19, 27], 3):
                columns = [[h[2][v], h[3][v], 2**v] for v in (s, t, u)]
                x, y, z = columns
                D = (
                    x[0] * (y[1] * z[2] - y[2] * z[1])
                    - x[1] * (y[0] * z[2] - y[2] * z[0])
                    + x[2] * (y[0] * z[1] - y[1] * z[0])
                )
                a, b = (
                    h[2][t] // h[2][s],
                    2 ** (t - s) * h[0][t] - h[2][t] // h[2][s] * h[0][s],
                )
                c, d = (
                    h[2][u] // h[2][t],
                    2 ** (u - t) * h[0][u] - h[2][u] // h[2][t] * h[0][t],
                )
                cross = b * (2 ** (u - t) - c) + d * (a - 2 ** (t - s))
                require(
                    D == h[2][s] * 2 ** (s + t) * cross,
                    'exact check: D == h[2][s] * 2 ** (s + t) * cross',
                )
                if len({h[0][v] for v in (s, t, u)}) == 3:
                    k = vp(h[0][s] - h[0][t], 2)
                    if vp(h[0][s] - h[0][u], 2) == k and vp(h[0][t] - h[0][u], 2) > k:
                        require(
                            cross and vp(cross, 2) == k,
                            'exact check: cross and vp(cross, 2) == k',
                        )
                augmented_cases += 1
    require(
        capped_failure and run_failure, 'exact check: capped_failure and run_failure'
    )
    return dict(
        one_time=cases,
        tensor_three_times=tensor_cases,
        augmented_three_times=augmented_cases,
        determinant_pairs=determinant_cases,
        capped_exponent_counterexample=capped_failure,
        trailing_run_counterexample=run_failure,
    )


def encode(x):
    if isinstance(x, Q):
        return {'num': x.numerator, 'den': x.denominator}
    raise TypeError(type(x))
