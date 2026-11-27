"""A bounded-depth positive-drift formal tape whose pd phases omit an arc.

No infinite positive integer realization is asserted.  The local witnesses
are global pd/non-pd witnesses in the explicitly defined infinite word.
"""

from .common import need
from fractions import Fraction as Q
from .phase_lattice import phase


def run():
    q = Q(101, 100)
    need((3 / q) ** 2 > 8, '(3 / q) ** 2 > 8')
    separation = min((min(phase(d), 3 / phase(d)) for d in range(1, 4)))
    need(q < separation, 'q < separation')
    separation27 = min((min(phase(d), 3 / phase(d)) for d in range(1, 28)))
    need(q < separation27, 'q < separation27')
    need(3**53 > 2**84, '3 ** 53 > 2 ** 84')
    N = 4096
    hs = []
    h = Q(1)
    for t in range(N + 6):
        hs.append(h)
        h = 3 * h / 2 if h < 2 else h / 2
    forbidden = [h < q for h in hs]
    bits = [int(t % 3 != 2 and (not forbidden[t])) for t in range(len(hs))]
    depths = []
    for t in range(N + 3):
        d = 0
        while bits[t + d]:
            d += 1
        need(d <= 2, 'd <= 2')
        depths.append(d)
    pd = [
        all((3 * depths[t + s] - 2 * s <= 3 * depths[t] for s in range(1, 4)))
        for t in range(N)
    ]
    witnesses = []
    for t in range(N):
        if forbidden[t]:
            need(depths[t] == 0, 'depths[t] == 0')
            s = 2 if t % 3 == 1 else 1
            need(3 * depths[t + s] - 2 * s > 0, '3 * depths[t + s] - 2 * s > 0')
            need(not pd[t], 'not pd[t]')
            witnesses.append(dict(t=t, offset=s, future_depth=depths[t + s]))
        if bits[t]:
            need(pd[t], 'pd[t]')
    forced = Q(2)
    for t in range(4):
        need(
            forced.denominator == 1 and int(forced) % 2 == bits[t],
            'first four branches legal',
        )
        forced = (3 * forced + 1) / 2 if bits[t] else forced / 2
    need(
        forced == 2 and bits[4] == 1 and (3 * forced + 1) / 2 == Q(7, 2),
        'fixed-seed admissibility fails at time four',
    )
    count = sum(bits[:N])
    need(3**count > 2**N, '3 ** count > 2 ** N')
    need(
        all((sum(bits[t : t + 84]) >= 53 for t in range(N - 84 + 1))),
        'all((sum(bits[t:t + 84]) >= 53 for t in range(N - 84 + 1)))',
    )
    m = 512
    points = sorted((phase(t) for t in range(m + 2)))
    extended = points + [3 * x for x in points[:4]]
    largest_four_gap = max((extended[i + 4] / extended[i] for i in range(len(points))))
    need(largest_four_gap < q, 'largest_four_gap < q')
    out = dict(
        q=str(q),
        length=N,
        odd_count=count,
        pd_count=sum(pd),
        forbidden_count=len(witnesses),
        forbidden_pd_count=0,
        max_depth=max(depths),
        uniform_block=[84, 53],
        restricted_phase_order=m,
        full_phase_column_count_bound=m + 3,
        omitted_distinct_columns_at_least=3,
        pd_phase_rank_bound=m,
        full_phase_rank=m + 1,
        largest_four_gap=str(largest_four_gap),
        odd_density='(2/3)*(1-log_3(101/100)) > log_3(2)',
        witnesses=witnesses,
        standing='formal infinite word; no fixed positive integer realizer',
    )
    return out
