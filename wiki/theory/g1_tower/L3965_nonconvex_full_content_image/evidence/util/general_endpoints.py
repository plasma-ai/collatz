"""Complete two-free endpoints with arbitrary intervening depths and gaps."""

import json
import math
import random
from pathlib import Path
from flint import fmpq as Q, fmpq_mat
import joint_metric as jm

HERE = Path(__file__).resolve().parents[1] / 'output'
require = jm.require


def moments(ds, gs, multiplier=3):
    S = G = 0
    values = []
    w = []
    for i, (d, g) in enumerate(zip(ds, gs)):
        if i:
            S += d
            G += gs[i - 1]
        values.append(Q((2**g - 1) * 2 ** (S + G), multiplier**S))
        w.append(S + G)
    return values, w


def source(ds, gs, H, multiplier=3, eta=1):
    A, b, t = 1, 0, 0
    for d, g in zip(ds, gs):
        e = min(d, H - t)
        power = multiplier**e
        deposit = eta * ((power - 2**e) // (multiplier - 2))
        A, b, t = power * A, power * b + deposit * 2**t, t + e
        if t == H:
            break
        t += min(g, H - t)
        if t == H:
            break
    require(t == H, 'enough complete source letters')
    return -b * pow(A, -1, 1 << H) % (1 << H)


def check(
    ds,
    gs,
    s,
    t,
    label,
    optimize=False,
    prefix=(1, 0, 0),
    multiplier=3,
    eta=1,
    integer_source=None,
):
    D = ds[0]
    a, w = moments(ds, gs, multiplier)
    C = [sum(a[k - i] for k in range(s, t)) for i in range(3)]
    head = [sum(a[: s - i]) for i in range(3)]
    basis = [[Q(1), Q(0)], [Q(0), Q(1)], [-C[0] / C[2], -C[1] / C[2]]]
    require(
        all(not x for row in jm.lib.two_free.matmul([C], basis) for x in row),
        'complete contact kernel',
    )
    require(
        all(not x or jm.v2q(x) >= 0 for row in basis for x in row),
        'two-adically saturated graph basis',
    )
    E = [[Q(1)] * 3, [-x for x in head]]
    loc = jm.lib.two_free.matmul(E, basis)
    aa, bb, tt = prefix
    factor = multiplier**D
    affine = (multiplier - 2) * bb + eta * 2**tt
    image = [
        [-factor * (multiplier - 2) * aa * x for x in loc[0]],
        [-factor * affine * x + eta * 2 ** (tt + D) * y for x, y in zip(*loc)],
    ]
    determinant = fmpq_mat(image).det()
    u = w[s - 1] - w[s - 2]
    v = w[t - 1] - w[t - 2]
    prediction = tt + D + w[t - 2] + min(u, v)
    report = dict(
        label=label,
        s=s,
        t=t,
        u=u,
        v=v,
        prediction=prediction,
        depths=ds,
        gaps=gs,
        prefix=prefix,
        multiplier=multiplier,
        eta=eta,
        integer_source=integer_source,
    )
    if not determinant:
        require(u == v, 'different endpoint slopes force rank two')
        report['singular'] = True
        return report
    index = jm.v2q(determinant)
    guard = max(prediction, index) + 150 + tt
    local_source = source(ds, gs, guard + tt, multiplier, eta)
    # The same original source before the fixed affine prefix.
    rho = (2**tt * local_source - bb) * pow(aa, -1, 1 << guard) % (1 << guard)
    if integer_source is not None:
        require(rho == integer_source % (1 << guard), 'actual cyclic integer source')
    evaluated = [image[0][j] * rho + image[1][j] for j in range(2)]
    vals = [jm.v2q(x) if x else None for x in evaluated]
    actual = min(x for x in vals if x is not None)
    require(actual <= index, 'image value ideal bounded by index')
    if u != v:
        require(index == prediction == actual, 'nonconvex exact source-image theorem')
    report.update(
        index=index,
        actual=actual,
        value_columns=vals,
        actual_source_image=actual == index,
    )
    if not optimize:
        return report
    H = actual
    cut = 1 << H
    inv = fmpq_mat(image).inv()
    lift = jm.lib.two_free.matmul(
        basis, [[inv[i, j] for j in range(2)] for i in range(2)]
    )
    weights = [
        factor * ((multiplier - 2) * abs(aa) + abs(affine)) + 2 ** (tt + D) * h
        for h in head
    ]
    norm = [[weight * x for x in row] for weight, row in zip(weights, lift)]
    rows, Z = jm.normalized_chart(norm, rho % cut, H)
    result = jm.lib.minima.certified_minima(rows)
    forms = []
    for z in result['vectors']:
        pair = [int(sum(x * y for x, y in zip(row, z))) for row in Z]
        common = math.gcd(*pair)
        pair = [x // common for x in pair]
        b = [sum(x * y for x, y in zip(row, pair)) for row in lift]
        bi, _, _ = jm.lib.candidates.primitive(b)
        U = sum(bi)
        V = -sum(x * y for x, y in zip(bi, head))
        recovered, L, g = jm.lib.candidates.primitive(
            [
                -factor * (multiplier - 2) * aa * U,
                -factor * affine * U + eta * 2 ** (tt + D) * V,
            ]
        )
        require(
            recovered == pair or recovered == [-x for x in pair],
            'full original primitive image reconstruction',
        )
        paid = Q(L, g) * sum(abs(x) * y for x, y in zip(bi, weights))
        require(
            paid == sum(abs(x) * y for x, y in zip(b, weights)),
            'complete rational lift has exactly the integral price',
        )
        value = (pair[0] * rho + pair[1]) % (1 << guard)
        zero = integer_source is not None and pair[0] * integer_source + pair[1] == 0
        require(value or zero, 'source cutoff needs extension')
        nu = jm.lib.candidates.v2(value) if value else None
        gain = nu - jm.lib.two_free.logq(paid) if nu is not None else None
        if integer_source is not None and not zero:
            require(
                2**nu
                <= abs(pair[0] * integer_source + pair[1])
                <= max(1, abs(integer_source)) * paid,
                'nonzero cyclic integer ceiling',
            )
        forms.append(
            dict(
                pair=list(map(str, pair)),
                lift=list(map(str, bi)),
                image_clearing=str(L),
                content=str(g),
                paid=str(paid),
                actual=nu,
                gain=gain,
                exact_zero=zero,
                root=str(Q(-pair[1], pair[0])) if pair[0] else None,
            )
        )
    report.update(minima=result, forms=forms)
    print(
        label,
        s,
        t,
        'slopes',
        u,
        v,
        'H',
        actual,
        'gain',
        [round(f['gain'], 4) if f['gain'] is not None else 'ZERO' for f in forms],
        'negative_roots',
        [Q(f['root']) < 0 for f in forms],
        flush=True,
    )
    return report


def main():
    rng = random.Random(3965)
    checks = []
    optimized = []
    for j in range(120):
        ds = [4] + [rng.randint(1, 14) for _ in range(100)]
        gs = [rng.randint(1, 10) for _ in range(101)]
        s = rng.randint(3, 10)
        t = rng.randint(s + 1, 24)
        checks.append(check(ds, gs, s, t, 'random'))
    print(
        'random',
        len(checks),
        'separated',
        sum(r['u'] != r['v'] for r in checks),
        'tied_failures',
        sum(not r.get('singular') and not r['actual_source_image'] for r in checks),
        flush=True,
    )
    # Shallow depth-two bursts between deep anchors. All gaps are kept.
    ds = []
    gs = []
    deep = []
    for i in range(22):
        deep.append(len(ds))
        ds.append(7 + 6 * i)
        gs.append(1)
        for _ in range(2 * i + 5):
            ds.append(2)
            gs.append(1)
    for j in (2, 4, 8, 12, 16):
        optimized.append(check(ds, gs, 3, deep[j] + 1, 'shallow_burst', True))
    # Long even corridors: g_i=(3d_(i+1)-d_i)/2=d_i+9.
    ds = [7 + 6 * i for i in range(65)]
    gs = [d + 9 for d in ds]
    for t in (6, 12, 24, 40):
        optimized.append(check(ds, gs, 3, t, 'even_corridor', True))
    # Genuine varying gaps and intervening shallows, without an H1 assertion.
    ds = [4] + [2 + (i % 5) if i % 7 else 15 + i for i in range(1, 121)]
    gs = [1 + (i % 4) for i in range(121)]
    for t in (15, 29, 57, 85):
        optimized.append(check(ds, gs, 3, t, 'irregular_gaps', True))
    # An original prefix 11 has x_2=(9M+5)/4; never a free restart.
    ds = [4 + i for i in range(121)]
    gs = [1] * len(ds)
    optimized.append(check(ds, gs, 3, 20, 'affine_prefix_11', True, (9, 5, 2)))
    # Seed seven includes its complete preperiod, then the 1-2 cycle.
    ds = [3, 1, 1] + [1] * 160
    gs = [1, 2, 3] + [1] * 160
    for t in (8, 20, 50):
        optimized.append(check(ds, gs, 3, t, 'seed_seven', True, integer_source=7))
    # The 3x-1 cycle of 17 has two distinct run-gap pairs (4,1),(3,3).
    ds = [4, 3] * 120
    gs = [1, 3] * 120
    for t in (4, 10, 30):
        optimized.append(
            check(
                ds,
                gs,
                3,
                t,
                'minus_cycle_17',
                True,
                multiplier=3,
                eta=-1,
                integer_source=17,
            )
        )
    # Constant signed and multiplier-five cycles are singular controls.
    for mult, sign, d, g, M in [(3, 1, 1, 1, 1), (3, -1, 2, 1, 5), (5, 1, 2, 3, 1)]:
        row = check(
            [d] * 100,
            [g] * 100,
            3,
            8,
            'constant_cycle',
            False,
            multiplier=mult,
            eta=sign,
            integer_source=M,
        )
        require(row.get('singular'), 'geometric cycle rank is one')
        require(
            source([d] * 100, [g] * 100, 100, mult, sign) == M % (1 << 100),
            'literal signed cycle parity',
        )
        checks.append(row)
    (HERE / 'general_endpoints.json').write_text(
        json.dumps(dict(checks=checks, optimized=optimized))
    )


if __name__ == '__main__':
    main()
