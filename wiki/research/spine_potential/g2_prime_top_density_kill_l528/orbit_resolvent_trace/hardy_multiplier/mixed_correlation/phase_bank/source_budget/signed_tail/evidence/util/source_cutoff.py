"""First tests of a source-paid scale cutoff; exact rational comparisons."""

from tail_paths import require
from fractions import Fraction
from phase_orbits import complete, full_pd, orbit
from moment_lifts import energy


def ceil_log4(n):
    r = 0
    while 4**r < n:
        r += 1
    return r


def budget(n, N, values):
    R = ceil_log4(n.bit_length())
    L = ceil_log4(N)
    J = L + ceil_log4(L + 1) + 2
    require(len(values) >= J, 'len(values) >= J')
    ds = [values[r] - Fraction(3, 4) * values[r - 1] for r in range(1, J)]
    tail = sum(ds[R:], Fraction(0))
    if R < J:
        require(
            tail
            == sum(values[R + 1 : J], Fraction(0)) / 4
            + Fraction(3, 4) * (values[J - 1] - values[R]),
            'tail == sum(values[R + 1:J], Fraction(0)) / 4 + Fraction(3, 4) * (values[J - 1] - values[R])',
        )
    else:
        require(tail == 0, 'tail == 0')
    return dict(
        N=N,
        R=R,
        J=J,
        local_failures=[
            dict(r=r, defect=str(ds[r - 1]), allowance=str(Fraction(1, 2**r)))
            for r in range(R + 1, J)
            if ds[r - 1] > Fraction(1, 2**r)
        ],
        signed_tail=str(tail),
        tail_allowance=str(Fraction(1, 2**R)),
        amortized_pass=tail <= Fraction(1, 2**R),
        full_sum=str(sum(values[:J], Fraction(0))),
    )


def first_collision(xs):
    seen = [{} for _ in xs]
    for end in range(1, len(xs)):
        for t in range(end):
            h = end - t
            delta = xs[end] - xs[t]
            if delta in seen[h]:
                return (end + 1, (h, seen[h][delta], t, delta))
            seen[h][delta] = t
    return (len(xs) + 1, None)


def glides():
    out = []
    seeds = [
        1,
        16,
        27,
        703,
        10087,
        63728127,
        12235060455,
        2081751768559,
        9780657630,
        93571393692802302,
        2**64,
        (4**32 - 1) // 3,
    ]
    for n in seeds:
        raw, K, p = complete(n)
        xs = orbit(n, max(2 * K + 2 * p + 1, 128))
        good = full_pd(xs, K, p, 3)
        first, witness = first_collision(xs[: K + p])
        cuts = sorted(set([N for N in good if 2 <= N < first] + [max(2, first - 1)]))
        rows = []
        for N in cuts:
            if N >= first:
                continue
            J = ceil_log4(N) + ceil_log4(ceil_log4(N) + 1) + 2
            values = [Fraction(N, N + 4**r) for r in range(J)]
            row = budget(n, N, values)
            row['full_pd_cut'] = N in good
            rows.append(row)
        selected = [r for r in rows if r['local_failures'] or not r['amortized_pass']]
        if rows:
            selected.append(rows[-1])
            require(
                energy(xs[: rows[-1]['N']])[1] == 0,
                "energy(xs[:rows[-1]['N']])[1] == 0",
            )
        out.append(
            dict(
                n=n,
                source_bits=n.bit_length(),
                preperiod=K,
                period=p,
                first_collision_N=first,
                collision_witness=witness,
                cuts_tested=len(rows),
                local_failed_cuts=sum((bool(r['local_failures']) for r in rows)),
                amortized_failed_cuts=sum((not r['amortized_pass'] for r in rows)),
                rows=selected,
            )
        )
    return out
