"""Exact word-level countercontrol to bounded odd-clock-lag H2 transport.

No infinite positive ordinary source is asserted for either word.
"""

from .obligations import require


def depths(word):
    out = [0] * len(word)
    run = 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] == '1' else 0
        out[t] = run
    return out


def discounted(ds):
    out = [0] * len(ds)
    future = 0
    for t in range(len(ds) - 1, -1, -1):
        future = max(3 * ds[t], future - 2)
        out[t] = future
    return out


def main():
    source, target, starts = ('', '', [])
    for m in range(1, 41):
        L = (3 * m + 1) // 2
        starts.append(len(source))
        source += '0' * L + ('1' * m + '0') * 3 + '1' * m
        target += '0' * (L + 3) + '1' * (4 * m)
        require(len(source) == len(target), 'len(source) == len(target)')
    qs = [t + 1 for t, e in enumerate(source) if e == '1']
    qt = [t + 1 for t, e in enumerate(target) if e == '1']
    require(len(qs) == len(qt), 'len(qs) == len(qt)')
    require(
        all((0 <= b - a <= 3 for a, b in zip(qs, qt))),
        'all((0 <= b - a <= 3 for a, b in zip(qs, qt)))',
    )
    require(
        max((b - a for a, b in zip(qs, qt))) == 3,
        'max((b - a for a, b in zip(qs, qt))) == 3',
    )
    ds, dt = (depths(source), depths(target))
    Ds, Dt = (discounted(ds), discounted(dt))
    require(
        all((Ds[t] == ds[t] == 0 for t in starts)),
        'all((Ds[t] == ds[t] == 0 for t in starts))',
    )
    rows = []
    for j in range(20):
        mnext = j + 2
        start, end = (starts[j], starts[j + 1])
        candidate_pd = [t for t in range(start, end) if Dt[t] == 3 * dt[t]]
        require(candidate_pd, 'candidate_pd')
        lower = (9 * mnext - 7 + 4) // 5
        require(
            all((dt[t] >= lower for t in candidate_pd)),
            'all((dt[t] >= lower for t in candidate_pd))',
        )
        rows.append(
            dict(
                chunk=j + 1,
                target_pd_min_depth=min((dt[t] for t in candidate_pd)),
                proved_lower=lower,
            )
        )
    require(3**8 > 2**11, '3 ** 8 > 2 ** 11')
    return dict(
        max_odd_clock_lag=3,
        source_pd_depth=0,
        limiting_odd_density='8/11',
        checked_chunks=rows,
        scope='depth words; ordinary-source existence not asserted',
    )
