"""Exact retained checks; all obligations remain active under python -O."""

import json
import math
from fractions import Fraction as F
import reset_common as bl
from reset_common import qm, ex, ROOT, ck


def transport(records):
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    ds, gs = (asset['depths'], asset['gaps'])
    j = ds.index(33)
    S = T = E = 0
    for i in range(j):
        E = 3 ** ds[i] * E + (2 ** gs[i] - 1) * 2**T
        S += ds[i]
        T += gs[i] + ds[i + 1]
    r = sum(ds[1 : j + 1])
    G = sum(gs[:j])
    d = ds[j]
    phi = ex.prefix_series(ds, gs, sum(ds[1:]) - 1)
    Fcoeff = phi[:r]
    K = 3**d * E
    ck(
        sum((c * 2**i * 3 ** (r - i) for i, c in enumerate(Fcoeff))) == K,
        'content_transport: exact obligation 24',
    )
    eta = F(E, E + 3**S)
    output = []
    for rec in records:
        D = rec['D']
        L = rec['L']
        mu = rec['multiplier']
        row = rec['integral_row']
        P, Q = (row[: D + 1], row[D + 1 :])
        Dold = D + r
        Pold = ex.conv(Fcoeff, Q) + [0]
        Pold += [0] * (Dold + 1 - len(Pold))
        for i, z in enumerate(P):
            Pold[i + r] += 2**G * z
        Qold = Q + [0] * r
        old = Pold + Qold
        ex.pair_check(old, phi, Dold, L + r)
        image = ex.evaluate(old, Dold)
        ck(
            all((z % (mu * 3**r) == 0 for z in image)),
            'content_transport: exact obligation 39',
        )
        v = [z // (mu * 3**r) for z in image]
        w = [v[0], 3 ** ds[0] * v[1]]
        A, B = rec['v']
        wnew = [2**T * A + 3**d * E * B, 3 ** (S + d) * B]
        ck([3**r * z for z in w] == wnew, 'content_transport: exact obligation 44')
        g = math.gcd(*w)
        ck(
            3**r * g == rec['content_before_clearing'],
            'content_transport: exact obligation 46',
        )
        ck(ex.oddpart(g) == 9, 'content_transport: exact obligation 47')
        ck(
            w[0] // g % 3 and w[1] // g % 3 == 0,
            'content_transport: exact obligation 48',
        )
        e = qm.source_precision(phi, [v])
        ck(
            e == rec['exact_row_precision_before_clearing'] + T,
            'content_transport: exact obligation 50',
        )
        weights = [2**i * 3 ** (Dold - i) for i in range(Dold + 1)]
        C = sum(
            (z * (abs(p) + 3 ** ds[0] * abs(q)) for z, p, q in zip(weights, Pold, Qold))
        )
        square = sum(
            (
                (z * p) ** 2 + (3 ** ds[0] * z * q) ** 2
                for z, p, q in zip(weights, Pold, Qold)
            )
        )
        Cnew = F(rec['rational_cost'])
        snew = F(rec['rational_square'])
        ck(C <= mu * Cnew, 'content_transport: exact obligation 55')
        ck(square <= mu**2 * (1 + eta) * snew, 'content_transport: exact obligation 56')
        normalized_C = F(C, mu * 3**r)
        value = w[0] + w[1] * asset['M']
        ck(value % 2**e == 0 and value != 0, 'content_transport: exact obligation 59')
        ck(
            abs(value) <= asset['M'] * normalized_C,
            'content_transport: exact obligation 60',
        )
        gain = F(2**e * ex.oddpart(g)) / normalized_C
        ck(
            gain >= F(rec['gain_ratio']) and gain <= asset['M'],
            'content_transport: exact obligation 62',
        )
        output.append(
            dict(
                local_L=L,
                original_D=Dold,
                original_L=L + r,
                original_v=v,
                original_precision=e,
                original_content=g,
                gain_ratio=gain,
                gain_bits=bl.log(gain),
                full_cost=normalized_C,
                source_forward_cost_ratio=F(C, mu) / Cnew,
            )
        )
        print(
            'same original source',
            Dold,
            L + r,
            'precision',
            e,
            'odd content',
            ex.oddpart(g),
            'paid bits',
            bl.log(gain),
            flush=True,
        )
    return output
