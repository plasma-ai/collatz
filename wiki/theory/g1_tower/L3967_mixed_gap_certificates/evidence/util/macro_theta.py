"""Two-component Gaussian certificates for complete mixed shallow gaps.

All terms are grouped from one original positive-deposit source series.
The retained witnesses recompute coefficient gcd, image gcd, full charge,
nonzero tail valuation, and an independent inverse-parity source residue.
"""

import math

import phase_compression as pc
from flint import ctx
from flint import fmpq as Q

require = pc.require
ctx.threads = 1


def logq(x):
    x = Q(x)
    require(x > 0, 'x > 0')
    return math.log2(int(x.p)) - math.log2(int(x.q))


def word(blocks, d0=7, h=5, n0=5, step=1, defect=None):
    ds = []
    anchors = []
    for i in range(blocks):
        anchors.append(len(ds))
        d = d0 + h * i + (defect(i) if defect else 0)
        ds += [d] + [2, 1] * (n0 + step * i)
    return (ds, [1] * len(ds), anchors)


def parameters(d0=7, h=5, n0=5, step=1, multiplier=3):
    a = multiplier
    R = Q(32, a**3)
    q = Q(2, a) ** h * R**step
    z = 2 * Q(2, a) ** (d0 + h) * R**n0
    plus = (Q(8, a * a) + R) / (R - 1)
    coeff = [1 - plus, plus * R**n0]
    zs = [z, z * R**step]
    return dict(
        R=R,
        q=q,
        zs=zs,
        coeff=coeff,
        kappa=h + 5 * step,
        lam=h + 3 * step,
        w=1 + d0 + h + 5 * n0,
        delta=5 * step,
        beta=d0 + h + 3 * n0 + 3 * step,
        d0=d0,
        h=h,
        n0=n0,
        step=step,
        multiplier=a,
    )


def grouped_terms(params, count):
    q, zs, coeff = (params['q'], params['zs'], params['coeff'])
    terms = [
        sum((c * q ** (k * (k - 1) // 2) * z**k for c, z in zip(coeff, zs)))
        for k in range(count)
    ]
    require(all((x > 0 for x in terms)), 'all((x > 0 for x in terms))')
    return terms


def contact_polynomial(params, n, m):
    q, zs = (params['q'], params['zs'])
    P = [Q(1)]
    for z in zs:
        for k in range(m + 1, m + n + 1):
            root = z * q**k
            nextP = [Q(0)] * (len(P) + 1)
            for j, c in enumerate(P):
                nextP[j] += c
                nextP[j + 1] -= root * c
            P = nextP
    b = [c * q ** (-j * (j + 1) // 2) for j, c in enumerate(P)]
    require(len(b) == 2 * n + 1, 'len(b) == 2 * n + 1')
    require(
        all((pc.qh.jm.v2q(x) > 0 for x in b[1:])),
        'all((pc.qh.jm.v2q(x) > 0 for x in b[1:]))',
    )
    require(pc.qh.jm.v2q(sum(b)) == 0, 'pc.qh.jm.v2q(sum(b)) == 0')
    return b


def verify_grouping(params, count):
    ds, gs, anchors = word(
        count + 1, params['d0'], params['h'], params['n0'], params['step']
    )
    moments = pc.qh.moments(ds, gs, len(ds)) if params['multiplier'] == 3 else None
    if moments is None:
        S = G = 0
        moments = []
        for j, (d, g) in enumerate(zip(ds, gs)):
            if j:
                S += d
                G += gs[j - 1]
            moments.append(Q((2**g - 1) * 2 ** (S + G), params['multiplier'] ** S))
    terms = grouped_terms(params, count)
    for i in range(count):
        direct = sum(
            (
                Q(x.numerator, x.denominator) if hasattr(x, 'numerator') else Q(x)
                for x in moments[anchors[i] : anchors[i + 1]]
            )
        )
        require(direct == terms[i], 'direct == terms[i]')
    return (ds, gs, anchors)


def certificate(n, h=5, multiple=4, multiplier=3, prefix=None, d0=7, n0=5):
    params = parameters(d0=d0, h=h, n0=n0, multiplier=multiplier)
    m = multiple * n
    require(m >= 2 * n, 'm >= 2 * n')
    q, zs, cs = (params['q'], params['zs'], params['coeff'])
    b = contact_polynomial(params, n, m)
    k0 = m + n + 1
    terms = grouped_terms(params, k0 + 8)
    for k in range(2 * n, k0 + 5):
        direct = sum((b[j] * terms[k - j] for j in range(len(b))))
        factored = sum(
            (
                c
                * q ** (k * (k - 1) // 2)
                * z**k
                * math.prod(
                    (
                        1 - zz / z * q ** (r - k)
                        for zz in zs
                        for r in range(m + 1, m + n + 1)
                    )
                )
                for c, z in zip(cs, zs)
            )
        )
        require(direct == factored, 'direct == factored')
        if m < k < k0:
            require(not direct, 'not direct')
        if k >= k0:
            expected = (
                params['kappa'] * (k * (k - 1) // 2 - 2 * n * k + n * (2 * m + n + 1))
                + params['w'] * k
                + n * params['delta']
            )
            require(
                direct and pc.qh.jm.v2q(direct) == expected,
                'direct and pc.qh.jm.v2q(direct) == expected',
            )
    P = (
        params['kappa'] * (k0 * (k0 - 1) // 2 - n * (n + 1))
        + params['w'] * k0
        + n * params['delta']
    )
    require(
        P == pc.qh.jm.v2q(sum((b[j] * terms[k0 - j] for j in range(len(b))))),
        'P == pc.qh.jm.v2q(sum((b[j] * terms[k0 - j] for j in range(len(b)))))',
    )
    heads = [sum(terms[: m - j + 1]) for j in range(len(b))]
    B = sum(b)
    A = sum((c * x for c, x in zip(b, heads)))
    c = Q(2, multiplier) ** params['d0']
    pair = [(multiplier - 2) * B, B + c * A]
    weights = [Q(multiplier - 1) + c * x for x in heads]
    shift = 0
    if prefix is not None:
        require(multiplier == 3, 'multiplier == 3')
        T, o, b0 = prefix
        pair = [3**o * pair[0], b0 * pair[0] + 2**T * pair[1]]
        weights = [Q(3**o + b0 + 2**T) + 2**T * c * x for x in heads]
        shift = T
    clear = math.lcm(*(int(x.q) for x in pair))
    raw = [int(x * clear) for x in pair]
    content = math.gcd(*raw)
    primitive = [x // content for x in raw]
    require(primitive[0] % 2 and content % 2, 'primitive[0] % 2 and content % 2')
    coeff_clear = math.lcm(*(int(x.q) for x in b))
    ints = [int(x * coeff_clear) for x in b]
    cgcd = math.gcd(*ints)
    ints = [x // cgcd for x in ints]
    lift_scale = Q(coeff_clear, cgcd)
    lifted_pair = [x * lift_scale for x in pair]
    image_clear = math.lcm(*(int(x.q) for x in lifted_pair))
    image_ints = [int(x * image_clear) for x in lifted_pair]
    image_content = math.gcd(*image_ints)
    require(
        [x // image_content for x in image_ints] == primitive,
        '[x // image_content for x in image_ints] == primitive',
    )
    charge = Q(clear, content) * sum((abs(x) * w for x, w in zip(b, weights)))
    require(
        Q(image_clear, image_content) * sum((abs(x) * w for x, w in zip(ints, weights)))
        == charge,
        'Q(image_clear, image_content) * sum((abs(x) * w for x, w in zip(ints, weights))) == charge',
    )
    require(
        charge >= sum((abs(x) for x in primitive)),
        'charge >= sum((abs(x) for x in primitive))',
    )
    exponent = (
        params['lam'] * (m * (m - 1) // 2 + n * (n + 1))
        + params['beta'] * m
        + 3 * params['n0']
        + params['d0']
    )
    fixed = math.lcm(*(int(x.q) for x in cs)) // multiplier ** (3 * params['n0'])
    bound_den = fixed * multiplier**exponent
    require(
        all(((x * bound_den).q == 1 for x in pair)) if prefix is None else True,
        'all(((x * bound_den).q == 1 for x in pair)) if prefix is None else True',
    )
    H = P + params['d0'] + shift
    ds, gs, anchors = verify_grouping(params, k0 + 3)
    bits = H + 80
    residue = pc.qh.source_residue(ds, gs, bits, multiplier=multiplier)
    if prefix is not None:
        T, o, b0 = prefix
        residue = (2**T * residue - b0) * pow(3**o, -1, 1 << bits) % (1 << bits)
    value = (primitive[0] * residue + primitive[1]) % (1 << bits)
    require(
        value and pc.qh.jm.lib.candidates.v2(value) == H,
        'value and pc.qh.jm.lib.candidates.v2(value) == H',
    )
    require(
        primitive[0] > 0 and primitive[1] > 0, 'primitive[0] > 0 and primitive[1] > 0'
    )
    out = dict(
        n=n,
        m=m,
        h=h,
        d0=d0,
        n0=n0,
        multiplier=multiplier,
        prefix=prefix,
        kappa=params['kappa'],
        lam=params['lam'],
        q=str(q),
        zs=list(map(str, zs)),
        components=list(map(str, cs)),
        first_tail=P,
        H=H,
        pair=list(map(str, primitive)),
        root=str(-Q(primitive[1], primitive[0])),
        b=list(map(str, ints)),
        coefficient_gcd=math.gcd(*ints),
        image_clear=str(image_clear),
        image_content=str(image_content),
        charge=str(charge),
        gain=H - logq(charge),
        explicit_denominator_exponent=exponent,
        denominator_constant=fixed,
        rational_coefficient_mass=str(sum((abs(x) for x in b))),
    )
    print(
        'macro',
        multiplier,
        h,
        d0,
        n0,
        n,
        m,
        'H',
        H,
        'gain',
        round(out['gain'], 5),
        'denexp',
        exponent,
        'root_negative',
        True,
        flush=True,
    )
    return out


def perturbation_test():
    params = parameters()
    n = 3
    m = 12
    b = contact_polynomial(params, n, m)
    ds, gs, anchors = word(m + n + 4, defect=lambda i: i.bit_count() % 2)
    moments = pc.qh.moments(ds, gs, len(ds))
    terms = [
        sum(
            (
                Q(x.numerator, x.denominator)
                for x in moments[anchors[i] : anchors[i + 1]]
            )
        )
        for i in range(len(anchors) - 1)
    ]
    residuals = [
        sum((b[j] * terms[k - j] for j in range(len(b))))
        for k in range(m + 1, m + n + 1)
    ]
    require(all(residuals), 'all(residuals)')
    return dict(
        n=n,
        m=m,
        deep_depth='7+5i+parity(popcount(i))',
        gap='0(11010)^(i+5)',
        contact_valuations=[pc.qh.jm.v2q(x) for x in residuals],
        residuals=list(map(str, residuals)),
    )
