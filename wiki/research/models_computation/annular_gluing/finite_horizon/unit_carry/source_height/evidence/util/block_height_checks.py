"""Finite ordinary-height blocks and the failed original P16 horizon bridge."""

from util.source_cells import H, step
from util.deep_sources import require


def block_test(m, blocks=16, mult=3, add=1):
    n = m
    t = A = 0
    out = []
    vals = []
    for _ in range(blocks):
        if n == 1 and (mult, add) == (3, 1):
            break
        k = n.bit_length() - 1
        q = 0
        start = n
        t0 = t
        while q <= k:
            n, a = step(n, mult, add)
            q += a
            A += a
            t += 1
            vals.append(a)
        out.append(
            dict(
                start_bits=start.bit_length(),
                end_bits=n.bit_length(),
                letters=t - t0,
                valuation=q,
                contracted=n < start,
            )
        )
    K1 = vals[0] + H(step(m, mult, add)[0], 16)
    return dict(
        source_bits=m.bit_length(),
        blocks=out,
        final_below_source=n < m,
        total_valuation=A,
        first_window_budget=K1,
        endpoint_in_first_window=A <= K1,
    )


def run_checks():
    sources = [
        1723519,
        1224961663,
        2081751768559,
        6852539645233079741799,
        7219136416377236271195,
        (1 << 3000) - 1,
    ]
    rows = [dict(source=str(m), **block_test(m)) for m in sources]
    require(
        all(r['final_below_source'] for r in rows), 'six finite block contraction tests'
    )
    r = rows[2]
    require(
        (r['total_valuation'], r['first_window_budget']) == (788, 665),
        'failed P16 horizon bridge',
    )
    require(not r['endpoint_in_first_window'], 'block endpoint outside original window')
    controls = [
        dict(d=d, b=b, m=m, **block_test(m, mult=d, add=b))
        for d, b, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]
    ]
    require(
        all(not r['final_below_source'] for r in controls),
        'native blocks preserve cycle minima',
    )
    return dict(literal=rows, native=controls)
