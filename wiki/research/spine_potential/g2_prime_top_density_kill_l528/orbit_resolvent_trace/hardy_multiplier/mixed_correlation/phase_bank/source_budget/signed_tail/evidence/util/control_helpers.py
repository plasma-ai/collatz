"""Exact source-cutoff controls; modular screening only certifies distinctness."""

from tail_paths import require
from collections import Counter
from fractions import Fraction
import numpy as np
from phase_orbits import orbit, step
from source_cutoff import budget, ceil_log4


def collision_count(xs, max_lag=None):
    mask = 2**64 - 1
    remainders = np.array([x & mask for x in xs], dtype=np.uint64)
    P = 0
    flagged = 0
    upto = len(xs) - 1 if max_lag is None else min(max_lag, len(xs) - 1)
    for h in range(1, upto + 1):
        ds = remainders[h:] - remainders[:-h]
        vals, counts = np.unique(ds, return_counts=True)
        if len(vals) == len(ds):
            continue
        flagged += 1
        bad = set((int(x) for x in vals[counts > 1]))
        exact = Counter(
            (xs[t + h] - xs[t] for t in range(len(ds)) if int(ds[t]) in bad)
        )
        P += sum((v * (v - 1) // 2 for v in exact.values()))
    return (P, flagged)


def constant_profile(n, N):
    J = ceil_log4(N) + ceil_log4(ceil_log4(N) + 1) + 2
    return budget(n, N, [Fraction(N, N + 4**r) for r in range(J)])


def run():
    N = 16384
    xs = [4 * (t + 5) ** 2 + 1 for t in range(32)]
    require(collision_count(xs)[0] == 0 and step(xs[0]) != xs[1], 'quadratic control')
    q = constant_profile(101, N)
    require(
        Fraction(q['signed_tail']) == Fraction(10583081, 27396200) > Fraction(1, 4),
        'quadratic signed-tail failure',
    )
    xs = orbit(7, N + 1, 5, 1)
    require(
        all(step(x, 5, 1) == y for x, y in zip(xs, xs[1:])), 'finite quinary forcing'
    )
    J = ceil_log4(N) + ceil_log4(ceil_log4(N) + 1) + 2
    H = max(N.bit_length(), 2 ** (J - 1))
    P, flagged = collision_count(xs[:N], H)
    require(
        P == 0 and flagged == 0 and H == 1024,
        'all required quinary lag differences are distinct',
    )
    f = constant_profile(7, N)
    require(
        Fraction(f['signed_tail'])
        == Fraction(71330483241, 112242231400)
        > Fraction(1, 2),
        'quinary finite signed-tail failure',
    )
    n = 2081751768559
    from phase_orbits import complete, full_pd

    raw, K, p = complete(n)
    good = full_pd(raw, K, p, 3)
    require(
        (K, p) == (896, 2) and 853 in good and raw[853] == 167,
        'complete full-pd pointwise witness',
    )
    require(
        collision_count(raw[:853])[0] == 0, 'pointwise witness has constant-only banks'
    )
    defect = Fraction(853, 853 + 4**4) - Fraction(3, 4) * Fraction(853, 853 + 4**3)
    require(
        defect - Fraction(1, 16) == Fraction(146539, 16271248) > 0,
        'source-cutoff pointwise rule is false',
    )
    return dict(
        quadratic=q,
        quinary=f,
        quinary_max_lag=H,
        pointwise=dict(n=n, N=853, r=4, defect=str(defect)),
    )
