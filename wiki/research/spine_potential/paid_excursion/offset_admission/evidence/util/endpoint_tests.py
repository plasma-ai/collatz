"""Complete endpoint identities, counterexamples and specified finite mass tests."""

from fractions import Fraction as F
from source_ledger import ledger
from late_tail_controls import general_tail, need
import canonical_lifts
import endpoint_mass
import endpoint_debit
import endpoint_controls
import mass_search
import mass_samples


def run():
    debit = []
    for m, N in (
        ((2**1073 - 211) // 179, 1083),
        ((2**183 - 211) // 179, 183),
        (47900411685033, 77),
        (41727, 100),
        (16174671664230374377, 100),
    ):
        debit.append(endpoint_debit.run(m, N))
    cl = ledger(16174671664230374377, 100)
    need(
        cl['m_bits'] == 64
        and cl['admitted'] == 88
        and cl['free_pre'] == 18
        and cl['coin_post'] == 21,
        'exact CL2 counterexample',
    )
    z = endpoint_mass.run(27, 24, F(5), True)
    need(
        z['admitted'] == 24 and F(z['records'][-1]['mass']) == F(8098461, 6913) > 36,
        'exact quadratic mass counterexample',
    )
    families = []
    for h, tail in (
        (1, [5]),
        (1, [5, 5]),
        (2, [5, 5, 5, 5]),
        (3, [5, 13, 5]),
        (4, [10, 6, 9]),
        (8, [5] * 6),
    ):
        g = general_tail(h, tail)
        N = 6 * g['r'] + h + 8 + sum(k + 1 for k in tail)
        need(
            N - 2 * g['original_bits'] + 5 < 0,
            'all prescribed finite tails retain original mass payment',
        )
        families.append(g)
    canonical = [canonical_lifts.lift(j) for j in range(1, 7)]
    for g in canonical:
        need(
            g['complete_endpoint'] - 2 * g['source_bits'] + 5 < 0,
            'partial canonical tails retain original mass payment',
        )
    control = []
    for m, a, s, B, N in (
        (-5, 3, 1, 10, 120),
        (5, 3, -1, 10, 120),
        (-17, 3, 1, 200, 120),
        (17, 3, -1, 200, 120),
        (F(-211, 179), 3, 1, F(3, 2), 120),
        (7, 5, 1, F(5, 2), 500),
        (7, 5, 1, 20, 500),
        (7, 5, 1, 1000000, 500),
    ):
        control.append(endpoint_controls.one(m, a, s, B, N))
    need(
        all(z['pole_always_inside'] for z in control[:5]),
        'signed and fixed-rational controls cross the reciprocal pole',
    )
    small = endpoint_mass.small_exhaustion(22)
    need(F(small['best']) == F(1, 3), 'specified forced source-cutoff mass test')
    ms = [
        27,
        703,
        10087,
        35655,
        270271,
        362343,
        381727,
        626331,
        1027431,
        1126015,
        8088063,
        13421671,
        20638335,
        26716671,
        56924955,
        63728127,
        217740015,
        1200991791,
        1827397567,
        2788008987,
        12235060455,
        898696369947,
        2081751768559,
        13179928405231,
        31835572457967,
        70665924117439,
        739448869367967,
        1008932249296231,
        1661577087391559,
    ]
    bs = [
        F(3, 2),
        F(2),
        F(3),
        F(4),
        F(5),
        F(6),
        F(8),
        F(10),
        F(12),
        F(16),
        F(24),
        F(32),
        F(48),
        F(64),
        F(96),
        F(128),
    ]
    for m in ms:
        for B in bs:
            need(
                mass_samples.one(m, 1200, B)['passes'],
                'specified exponential-price finite sample',
            )
    for B in (3, 4, 5, 6, 8, 10):
        for m in range(1, 1 << 20, 2):
            need(
                mass_search.one(m, B) is None,
                'specified complete finite exponential-price test',
            )
    return dict(
        debit=debit,
        CL2=cl,
        quadratic_counterexample=z,
        variable_tails=families,
        canonical_lifts=canonical,
        controls=control,
        forced_mass=small,
        selected_mass_tests=len(ms) * len(bs),
        complete_mass_sources=1 << 20,
        complete_mass_windows=[3, 4, 5, 6, 8, 10],
    )
