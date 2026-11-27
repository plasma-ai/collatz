"""First tests of depth defects and the complete, word-adapted quotient repair."""

import math

import macro_theta as mt
import phase_compression as pc
from flint import fmpq as Q

require = pc.require


def actual_terms(count, defect):
    ds, gs, anchors = mt.word(count + 1, defect=defect)
    aa = pc.qh.moments(ds, gs, len(ds))
    f = [
        sum((Q(x.numerator, x.denominator) for x in aa[anchors[i] : anchors[i + 1]]))
        for i in range(count)
    ]
    return (f, ds, gs)


def original_data(f, n, m):
    degree = 2 * n
    c = Q(2, 3) ** 7
    head = [sum(f[: m - j + 1]) for j in range(degree + 1)]
    C = [[f[k - j] for j in range(degree + 1)] for k in range(m + 1, m + n + 1)]
    E = [[Q(1)] * (degree + 1), [1 + c * x for x in head]]
    W = [2 + c * x for x in head]
    return (C, E, W)


def paid_form(b, E, W, source, bits):
    pair = [sum((x * y for x, y in zip(row, b))) for row in E]
    clear = math.lcm(*(int(x.q) for x in pair))
    raw = [int(x * clear) for x in pair]
    gcd = math.gcd(*raw)
    pair = [x // gcd for x in raw]
    charge = Q(clear, gcd) * sum((abs(x) * w for x, w in zip(b, W)))
    dc = math.lcm(*(int(x.q) for x in b))
    ints = [int(x * dc) for x in b]
    cg = math.gcd(*ints)
    ints = [x // cg for x in ints]
    lifted = [sum((x * y for x, y in zip(row, ints))) for row in E]
    ic = math.lcm(*(int(x.q) for x in lifted))
    iv = [int(x * ic) for x in lifted]
    content = math.gcd(*iv)
    require([x // content for x in iv] == pair, '[x // content for x in iv] == pair')
    require(
        Q(ic, content) * sum((abs(x) * w for x, w in zip(ints, W))) == charge,
        'Q(ic, content) * sum((abs(x) * w for x, w in zip(ints, W))) == charge',
    )
    require(
        charge >= sum((abs(x) for x in pair)), 'charge >= sum((abs(x) for x in pair))'
    )
    value = (pair[0] * source + pair[1]) % (1 << bits)
    require(value, 'value')
    H = pc.qh.jm.lib.candidates.v2(value)
    return dict(
        pair=list(map(str, pair)),
        b=list(map(str, ints)),
        coefficient_gcd=math.gcd(*ints),
        image_clear=str(ic),
        content=str(content),
        H=H,
        charge=str(charge),
        gain=H - mt.logq(charge),
        root=str(-Q(pair[1], pair[0])) if pair[0] else None,
    )


def run(n, defect, label, quotient=True):
    m = 4 * n
    f, ds, gs = actual_terms(m + n + 25, defect)
    C, E, W = original_data(f, n, m)
    params = mt.parameters()
    b = mt.contact_polynomial(params, n, m)
    residues = [sum((x * y for x, y in zip(row, b))) for row in C]
    if defect is None:
        require(not any(residues), 'not any(residues)')
    else:
        require(any(residues), 'any(residues)')
    bits = sum(ds) + sum(gs) - 1
    source = pc.qh.source_residue(ds, gs, bits)
    fixed = paid_form(b, E, W, source, bits)
    result = dict(
        n=n,
        m=m,
        label=label,
        fixed_template=fixed,
        contact_valuations=[pc.qh.jm.v2q(x) if x else None for x in residues],
    )
    if quotient:
        metric = pc.norm_hull(C, E, W)
        require(metric['rank'] == 2, "metric['rank'] == 2")
        info = pc.image_data(C, E, source)
        require(
            info['slope'] == 0 and info['value'] == info['determinant'],
            "info['slope'] == 0 and info['value'] == info['determinant']",
        )
        H = info['value']
        rows, Z = pc.qh.jm.normalized_chart(metric['rows'], source % (1 << H), H)
        minima = pc.qh.jm.lib.minima.certified_minima(rows)
        forms = []
        hull = metric['hull']
        points = [x['point'] for x in hull]
        for v in minima['vectors']:
            pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
            common = math.gcd(*(int(x) for x in pair))
            pair = [x / common for x in pair]
            for i in range(len(hull)):
                j = (i + 1) % len(hull)
                alpha = pc.qh.det(pair, points[j]) / pc.qh.det(points[i], points[j])
                beta = pc.qh.det(points[i], pair) / pc.qh.det(points[i], points[j])
                if alpha < 0 or beta < 0:
                    continue
                coeff = [
                    alpha * x + beta * y
                    for x, y in zip(hull[i]['lift'], hull[j]['lift'])
                ]
                require(
                    all((not sum((x * y for x, y in zip(row, coeff))) for row in C)),
                    'all((not sum((x * y for x, y in zip(row, coeff))) for row in C))',
                )
                require(
                    [sum((x * y for x, y in zip(row, coeff))) for row in E] == pair,
                    '[sum((x * y for x, y in zip(row, coeff))) for row in E] == pair',
                )
                charge = sum((abs(x) * w for x, w in zip(coeff, W)))
                require(charge == alpha + beta, 'charge == alpha + beta')
                record = paid_form(coeff, E, W, source, bits)
                require(
                    record['pair'] == list(map(str, pair)),
                    "record['pair'] == list(map(str, pair))",
                )
                require(Q(record['charge']) == charge, "Q(record['charge']) == charge")
                forms.append(record)
                break
        require(len(forms) == 2, 'len(forms) == 2')
        result['quotient'] = dict(
            image=info,
            circuits=metric['circuits'],
            vertices=len(hull),
            minima=minima,
            forms=forms,
        )
    print(
        label,
        n,
        'fixed',
        round(fixed['gain'], 5),
        'quotient',
        None if not quotient else [round(x['gain'], 5) for x in forms],
        'H',
        None if not quotient else H,
        flush=True,
    )
    return result
