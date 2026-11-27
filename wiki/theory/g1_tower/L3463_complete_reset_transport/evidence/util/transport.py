"""Exact retained checks; all obligations remain active under python -O."""

import json
import math
from fractions import Fraction as F
import reset_common as bl
from reset_common import qm, ex, ROOT, ck


def log(x):
    x = F(x)
    return math.log2(x.numerator) - math.log2(x.denominator)


def enc(x):
    if isinstance(x, F):
        return [x.numerator, x.denominator]
    raise TypeError(type(x))


def check_global():
    asset = json.loads(
        (
            bl.AREA / 'L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    ds, gs = (asset['depths'], asset['gaps'])
    M = asset['M']
    x = 2 ** ds[0] * M - 1
    states = []
    even = []
    anchors = []
    S = T = E = G = 0
    product = F(1)
    for i, g in enumerate(gs):
        anchors.append(dict(i=i, x=x, S=S, T=T, E=E, G=G, product=product))
        for _ in range(ds[i]):
            ck(x % 2 == 1)
            states.append(x)
            x = (3 * x + 1) // 2
        for _ in range(g):
            ck(x % 2 == 0)
            states.append(x)
            even.append(x)
            product *= F(x + 2, x + 1)
            x //= 2
        E = 3 ** ds[i] * E + (2**g - 1) * 2**T
        S += ds[i]
        T += g + ds[i + 1]
        G += g
        ck(product == 1 + F(E, 3**S * M))
        ck(2**T * (x + 1) == 2 ** ds[i + 1] * (3**S * M + E))
    anchors.append(dict(i=len(gs), x=x, S=S, T=T, E=E, G=G, product=product))
    ck(len(states) == len(set(states)))
    ck(len(even) == len(set(even)))
    ck(product**2 <= G + 1)
    sorted_even = sorted(even)
    for i, xv in enumerate(sorted_even):
        ck(xv >= 2 * (i + 1))
        ck(F(xv + 2, xv + 1) <= F(2 * i + 4, 2 * i + 3))
    wallis = math.prod((F(2 * i + 4, 2 * i + 3) for i in range(G)))
    ck(product <= wallis)
    ck(wallis**2 <= G + 1)
    records = []
    for first in range(len(anchors) - 1):
        for last in range(first + 1, len(anchors)):
            u, v = (anchors[first], anchors[last])
            local = F(v['product'], u['product'])
            ge = v['G'] - u['G']
            ck(local**2 <= ge + 1)
            factor = F(3 ** u['S'] * M + u['E'], 3 ** u['S'] + u['E'])
            ck(1 <= factor <= M)
            kappa = 1 + 2 * factor * (local - 1)
            ck(kappa**2 <= 4 * M * M * (ge + 1))
            if first == 0 or last - first in (1, 5, 10):
                records.append(
                    dict(
                        start=first,
                        end=last,
                        G=ge,
                        product=local,
                        kappa=kappa,
                        kappa_bits=log(kappa),
                    )
                )
    cyc = F(4, 3) ** 2
    ck(cyc**2 > 3)
    print(
        'same-bank distinct prefix states',
        len(states),
        'even states',
        G,
        'all complete subintervals',
        len(anchors) * (len(anchors) - 1) // 2,
        flush=True,
    )
    print(
        'whole-prefix kappa bits',
        log(1 + 2 * F(E, 3**S)),
        'uniform polynomial cap bits',
        1 + log(M) + math.log2(G + 1) / 2,
        flush=True,
    )
    ck(
        (len(states), G, len(anchors) * (len(anchors) - 1) // 2) == (386, 77, 3003),
        'complete retained orbit coverage',
    )
    return records


def norm(u, D, a, b):
    weights = [2**i * 3 ** (D - i) for i in range(D + 1)]
    return sum(
        (
            w * (a * abs(p) + b * abs(q))
            for w, p, q in zip(weights, u[: D + 1], u[D + 1 :])
        )
    )


def pad(v, n):
    return v + [0] * (n - len(v))


def check_reset():
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    ds, gs = (asset['depths'], asset['gaps'])
    j = ds.index(33)
    r = sum(ds[1 : j + 1])
    G = sum(gs[:j])
    d = ds[j]
    S = T = E = 0
    for i in range(j):
        E = 3 ** ds[i] * E + (2 ** gs[i] - 1) * 2**T
        S += ds[i]
        T += gs[i] + ds[i + 1]
    phi = ex.prefix_series(ds, gs, sum(ds[1:]) - 1)
    tail = ex.prefix_series(ds[j:], gs[j:], sum(ds[j + 1 :]) - 1)
    Fcoeff = phi[:r]
    ck(phi[r:] == [2**G * c for c in tail], 'reset_transport: exact obligation 48')
    K = sum((c * 2**i * 3 ** (r - i) for i, c in enumerate(Fcoeff)))
    ck(
        K == 3**d * E and T == G + r and (S + d == r + ds[0]),
        'reset_transport: exact obligation 50',
    )
    a, b = (2**T, 3**d * (E + 3**S))
    eta = F(K, b)
    kappa = 1 + F(2 * K, 3 ** (r + ds[0]))
    print(
        'complete reset',
        dict(S=S, T=T, E=E, r=r, G=G, d=d),
        'backward cap bits',
        log(kappa),
        'forward squared cap',
        float(1 + eta),
        flush=True,
    )
    result = dict(
        prefix=[S, T, E, d], r=r, G=G, eta=eta, kappa=kappa, forward=[], backward=[]
    )
    q = qm.Quotient(tail, 48, 87, a, b, 3, (a, 3**d * E, 3 ** (S + d)), T)
    e = qm.source_precision(tail, q.V)
    f = sum((c * pow(2, i, 2**e) * pow(3, -i, 2**e) for i, c in enumerate(tail))) % 2**e
    vv = ex.gauss([[2**e, 0], [f, 1]], q.metric)
    for v in vv + [[1, 0], [0, 1], [1, -1], [2, 3]]:
        u, C, _, _, square = q.lift(v)
        P, Q = (u[:49], u[49:])
        D = 48 + r
        Pold = pad(ex.conv(Fcoeff, Q), D + 1)
        for i, p in enumerate(P):
            Pold[i + r] += 2**G * p
        old = Pold + pad(Q, D + 1)
        ex.pair_check(old, phi, D, 87 + r)
        w = ex.evaluate(old, D)
        ck(
            w == [2**T * v[0] + K * v[1], 3**r * v[1]],
            'reset_transport: exact obligation 72',
        )
        ck(
            all((F(z).denominator == 1 for z in w)),
            'reset_transport: exact obligation 73',
        )
        w = list(map(int, w))
        oldC = norm(old, D, 1, 3 ** ds[0])
        ck(oldC <= C, 'reset_transport: exact obligation 76')
        W = [w[0], 3 ** ds[0] * w[1]]
        Wtail = [a * v[0] + 3**d * E * v[1], 3 ** (S + d) * v[1]]
        ck(W == Wtail, 'reset_transport: exact obligation 79')
        sw = [2**i * 3 ** (D - i) for i in range(D + 1)]
        sq = sum(
            (
                (wt * p) ** 2 + (3 ** ds[0] * wt * z) ** 2
                for wt, p, z in zip(sw, Pold, pad(Q, D + 1))
            )
        )
        ck(sq <= (1 + eta) * square, 'reset_transport: exact obligation 82')
        if v in vv:
            et = qm.source_precision(tail, [v])
            eo = qm.source_precision(phi, [w])
            ck(eo == et + T, 'reset_transport: exact obligation 85')
        result['forward'].append(
            dict(v=v, cost_ratio=oldC / C, square_ratio=sq / square)
        )
    print(
        'forward all six rows: exact W, l1 contraction, L2 bound and source precision',
        flush=True,
    )
    qold = qm.Quotient(phi, 80, 153)
    chosen = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3455_real_tail_lift_bound/evidence/assets/burst_80_153.json'
        ).read_text()
    )['new_images']
    for v in chosen + [[1, 0], [0, 1], [1, -1], [2, 3]]:
        u, C, _, _, _ = qold.lift(v)
        P, Q = (u[:81], u[81:])
        diff = pad(P, 81 + r)
        prod = ex.conv(Fcoeff, Q)
        for i, c in enumerate(prod):
            diff[i] -= c
        ck(not any(diff[:r]), 'reset_transport: exact obligation 98')
        Pnew = pad([z / F(2**G) for z in diff[r:]], 81)
        new = Pnew + Q
        ex.pair_check(new, tail, 80, 153 - r)
        vnew = ex.evaluate(new, 80)
        ck(
            vnew == [F(3**r * v[0] - K * v[1], 2**T), v[1]],
            'reset_transport: exact obligation 103',
        )
        Wnew = [a * vnew[0] + 3**d * E * vnew[1], 3 ** (S + d) * vnew[1]]
        ck(
            Wnew == [3**r * v[0], 3 ** (r + ds[0]) * v[1]],
            'reset_transport: exact obligation 105',
        )
        newC = norm(new, 80, a, b)
        ratio = newC / (3**r * C)
        ck(ratio <= kappa, 'reset_transport: exact obligation 108')
        result['backward'].append(dict(v=v, normalized_cost_ratio=ratio))
        print('backward v', v, 'normalized cost bits', log(ratio), flush=True)
    qb = qm.Quotient(tail, 80, 153 - r, a, b, 3, (a, 3**d * E, 3 ** (S + d)), T)
    qa = qm.Quotient(tail, 80, 153, a, b, 3, (a, 3**d * E, 3 ** (S + d)), T)
    delta = qa.metric_matrix - qb.metric_matrix
    ck(
        delta[0, 0] >= 0 and delta[1, 1] >= 0 and (delta.det() >= 0),
        'reset_transport: exact obligation 118',
    )
    detratio = qm.frac(qa.metric_matrix.det() / qb.metric_matrix.det())
    ck(detratio >= 1, 'reset_transport: exact obligation 120')
    bound = qm.matrix(
        [
            [
                detratio * qm.frac(qb.metric_matrix[i, k])
                - qm.frac(qa.metric_matrix[i, k])
                for k in range(2)
            ]
            for i in range(2)
        ]
    )
    ck(
        bound[0, 0] >= 0 and bound[1, 1] >= 0 and (bound.det() >= 0),
        'reset_transport: exact obligation 123',
    )
    rows = []
    for label, qq in [('before_contacts', qb), ('after_contacts', qa)]:
        ee = qm.source_precision(tail, qq.V)
        ff = (
            sum((c * pow(2, i, 2**ee) * pow(3, -i, 2**ee) for i, c in enumerate(tail)))
            % 2**ee
        )
        for i, v in enumerate(ex.gauss([[2**ee, 0], [ff, 1]], qq.metric)):
            rec = qm.bank_certificate(qq, v, label + '_' + str(i), asset['M'])
            rows.append(
                dict(
                    label=label,
                    v=v,
                    e=rec['exact_row_precision_before_clearing'],
                    gain=rec['gain_ratio'],
                    guard=rec['root_free'],
                )
            )
    result['contact_block'] = dict(
        L_before=153 - r,
        L_after=153,
        D=80,
        determinant_ratio=detratio,
        all_direction_cost_bits=log(detratio) / 2,
        rows=rows,
    )
    print('complete contact block worst-case price bits', log(detratio) / 2, flush=True)
    return result
