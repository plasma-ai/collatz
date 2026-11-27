"""Maximum-area diamonds and exact support-box certificates for two lifts."""

from .body_bounds import c, b, Q, flint, OUT, area, lg, save
from .body_transport import load_data
from .gauge_polygon import cross, root_barrier
from .constrained_gauge import minimum
from itertools import combinations
import json
import math


def pair(vertices):
    u, v = max(combinations(vertices, 2), key=lambda uv: abs(cross(*uv)))
    if cross(u, v) < 0:
        u, v = (v, u)
    det = cross(u, v)
    if not det > 0:
        raise AssertionError('Exact obligation failed: det > 0')
    return (u, v, det)


def exact_cases():
    exact = json.loads((OUT / 'gauge_polygon.json').read_text())
    bounds = json.loads((OUT / 'body_bounds_small.json').read_text())
    out = []
    for row, wrapped in zip(exact, bounds):
        d = load_data(wrapped['data'])
        H = [tuple(map(Q, z)) for z in row['body']]
        u, v, det = pair(H)
        if not all((abs(cross(z, v)) <= det and abs(cross(u, z)) <= det for z in H)):
            raise AssertionError(
                'Exact obligation failed: all((abs(cross(z, v)) <= det and abs(cross(u, z)) <= det for z in H))'
            )
        A = Q(row['area'])
        if not 2 * det <= A <= 4 * det:
            raise AssertionError('Exact obligation failed: 2 * det <= A <= 4 * det')
        boxnorm = lambda z: max(abs(cross(z, v) / det), abs(cross(u, z) / det))
        root_lower, root_witness = root_barrier(
            d['residue'], d['lattice_order'], boxnorm
        )
        radius2 = Q(4 * (1 << d['lattice_order'])) / (2 * det)
        if not root_lower**2 > radius2:
            raise AssertionError('Exact obligation failed: root_lower ** 2 > radius2')
        L = d['L']
        weights = [2**i * 3 ** (L - i) for i in range(L + 1)] + [
            2**i * 3 ** (L - i) for i in range(L)
        ]
        lifts = []
        for z in [u, v]:
            den = math.lcm(*(x.denominator for x in z))
            integer_pair = [int(x * den) for x in z]
            cost, witness = minimum(
                d['image_basis'], d['lift_basis'], weights, integer_pair
            )
            if not cost == den:
                raise AssertionError('Exact obligation failed: cost == den')
            lifts.append(
                {'direction': integer_pair, 'unit_scale': den, 'witness': witness}
            )
        rec = {
            'label': row['label'],
            'L': L,
            'M': d['M'],
            'u': u,
            'v': v,
            'diamond_area': str(2 * det),
            'body_area': str(A),
            'outer_area': str(4 * det),
            'area_ratio': str(A / (2 * det)),
            'gain_loss_bits': lg(A / (2 * det)) / 2,
            'root_lower': str(root_lower),
            'root_witness': root_witness,
            'root_barrier_pass': True,
            'lifts': lifts,
        }
        out.append(rec)
        print({k: rec[k] for k in ['label', 'L', 'M', 'gain_loss_bits']}, flush=True)
    save('two_lift_exact.json', out)


def box(d, known=None):
    L = d['L']
    V = d['lift_basis']
    Y = d['image_basis']
    weights = [2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L)
    ]
    R = flint.fmpq_mat([[x * w for x, w in zip(row, weights)] for row in V])
    dual = R.transpose() * (R * R.transpose()).inv()
    u, v, det = pair(d['inner'])
    functionals = [(v[1] / det, -v[0] / det), (-u[1] / det, u[0] / det)]
    beta = []
    for aa, bb in functionals:
        values = flint.fmpq_mat([[str(aa * a + bb * b)] for a, b in Y])
        extension = dual * values
        if not R * extension == values:
            raise AssertionError('Exact obligation failed: R * extension == values')
        norm = max((abs(Q(str(x[0]))) for x in extension.tolist()))
        bound = Q(math.ceil(1024 * norm), 1024)
        if not bound >= norm >= 1:
            raise AssertionError('Exact obligation failed: bound >= norm >= 1')
        beta.append(bound)
    upper = 4 * det * beta[0] * beta[1]
    if not upper >= d['inner_area']:
        raise AssertionError("Exact obligation failed: upper >= d['inner_area']")
    if known is not None:
        if not upper >= known:
            raise AssertionError('Exact obligation failed: upper >= known')
    fs = [
        (s * a / h, s * b / h) for (a, b), h in zip(functionals, beta) for s in [-1, 1]
    ]
    norm = lambda z: max((a * z[0] + b * z[1] for a, b in fs))
    rb, witness = root_barrier(d['residue'], d['lattice_order'], norm)
    return {
        'L': L,
        'M': d['M'],
        'u': u,
        'v': v,
        'diamond_area': str(2 * det),
        'support_bounds': list(map(str, beta)),
        'support_box_area': str(upper),
        'area_bound_ratio': str(upper / d['inner_area']),
        'area_uncertainty_bits': lg(upper / d['inner_area']) / 2,
        'root_lower': str(rb),
        'root_witness': witness,
        'root_barrier_pass': rb**2 > Q(4 * (1 << d['lattice_order'])) / d['inner_area'],
    }


def box_cases():
    out = []
    exact = json.loads((OUT / 'gauge_polygon.json').read_text())
    bounds = json.loads((OUT / 'body_bounds_small.json').read_text())
    for row, wrapped in zip(exact, bounds):
        d = load_data(wrapped['data'])
        record = box(d, Q(row['area']))
        record['label'] = row['label']
        out.append(record)
    for code in [21, 0]:
        rows = json.loads((OUT / f'body_bounds_block8_cell{code}.json').read_text())
        endpoints = []
        for item in [rows[0], rows[-1]]:
            d = load_data(item['data'])
            rec = box(d)
            state = item['raw']
            A_upper = min(Q(rec['support_box_area']), Q(state['upper_area']))
            upper_S2 = (
                Q(1 << 2 * state['common_order'], 4 * (1 << state['lattice_order']))
                * A_upper
                / (1 + d['F']) ** 4
            )
            low_S2 = (
                Q(1 << 2 * state['common_order'], 4 * (1 << state['lattice_order']))
                * d['inner_area']
                / (1 + d['F']) ** 4
            )
            rec.update(
                {
                    'label': f'block8-cell{code}',
                    'normalized_upper_bits': lg(upper_S2) / 2,
                    'normalized_lower_bits': lg(low_S2) / 2,
                    'upper_S_squared': str(upper_S2),
                    'lower_S_squared': str(low_S2),
                }
            )
            endpoints.append(rec)
            out.append(rec)
            print(
                {
                    k: rec[k]
                    for k in [
                        'label',
                        'L',
                        'M',
                        'support_bounds',
                        'area_uncertainty_bits',
                        'normalized_lower_bits',
                        'normalized_upper_bits',
                    ]
                },
                flush=True,
            )
        ratio = Q(endpoints[1]['lower_S_squared']) / Q(endpoints[0]['upper_S_squared'])
        bound = math.floor(lg(ratio) / 2)
        if not ratio > Q(2) ** (2 * bound):
            raise AssertionError('Exact obligation failed: ratio > Q(2) ** (2 * bound)')
        print(
            {
                'code': code,
                'certified_increase_lower_bits': lg(ratio) / 2,
                'exact_integer_exponent_lower': bound,
            },
            flush=True,
        )
    save('two_lift_boxes.json', out)


def probe():
    exact_cases()
    box_cases()
