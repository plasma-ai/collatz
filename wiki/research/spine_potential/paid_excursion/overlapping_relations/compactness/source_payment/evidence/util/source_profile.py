"""Full source-quotient repair on exact admitted lifts of one finite word."""

from fractions import Fraction as F

from source_mass import make, need, literal_data


def one(m, h, K):
    Q = 16 ** (h + K)
    records = [make(m + t * Q, h, K) for t in range(3)]
    original = literal_data(m, 3, h + K)
    cur = m
    power = 1
    den = 1
    for _ in range(4 * (h + K)):
        e = cur % 2
        cur = (3 * cur + 1) // 2 if e else cur // 2
        power *= 3 if e else 1
        den *= 2
        need(power >= den, 'complete original record is coefficient-live')
    for t in (1, 2):
        lifted = literal_data(m + t * Q, 3, h + K)
        need(
            original[1] == lifted[1],
            'complete odd counts preserved under native source lift',
        )
        need(
            original[2] == lifted[2] and original[4] == lifted[4],
            'all literal columns and carry rows preserved',
        )
        need(
            all(
                lifted[0][j] - original[0][j] == t * Q * original[2][j]
                for j in range(h + K + 1)
            ),
            'literal source translation retains every endpoint',
        )
    ds = [F(r['source_reserve']) for r in records]
    a = (ds[2] - 2 * ds[1] + ds[0]) / (2 * Q * Q)
    b = (ds[1] - ds[0] - a * Q * Q) / (2 * Q)
    need(a > 0, 'constant direction has positive finite projection')
    vertex = F(m) - b / a
    floor = ds[0] - b * b / a
    need(floor >= 0, 'source profile is a nonnegative quadratic')
    # The formal real source parameter is m+delta, with the literal word held fixed.
    need(
        all(ds[t] == a * (m + t * Q - vertex) ** 2 + floor for t in range(3)),
        'exact full source profile',
    )
    return dict(
        m=m,
        h=h,
        K=K,
        source_lift=Q,
        constant_reserve=str(a),
        constant_reserve_float=float(a),
        least_reserve_source=str(vertex),
        least_reserve_source_float=float(vertex),
        orthogonal_floor=str(floor),
        complete_terminal_step=4 * (h + K),
        all_paid_states_live=True,
        records=[
            dict(
                {
                    k: r[k]
                    for k in (
                        'm',
                        'image_quotient',
                        'energy',
                        'primitive_energy_bound',
                        'discarded_mean_square',
                    )
                },
                exact_energy=str(1 / F(r['source_reserve'])),
                exact_primitive_energy_bound=str(1 / F(r['primitive_reserve_bound'])),
            )
            for r in records
        ],
    )


def main():
    out = [
        one(*case)
        for case in (
            (31, 5, 6),
            (31, 5, 7),
            (31, 6, 7),
            (63728127, 5, 8),
            (41727, 2, 2),
            (41727, 2, 3),
        )
    ]
    small, wide = out[-2]['records'][0], out[-1]['records'][0]
    need(
        small['image_quotient'] == 184157 and wide['image_quotient'] == 1,
        'full source-image collapse at widening',
    )
    need(
        F(small['exact_energy']) > 20000 * F(wide['exact_energy']),
        'widening improves true energy by more than 20000',
    )
    need(
        F(wide['exact_primitive_energy_bound'])
        > 10**10 * F(small['exact_primitive_energy_bound']),
        'primitive-image bound worsens by more than ten billion',
    )
    return out
