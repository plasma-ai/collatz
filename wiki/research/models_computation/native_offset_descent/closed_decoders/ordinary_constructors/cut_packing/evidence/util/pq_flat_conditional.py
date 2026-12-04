"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import importlib.util, json
from .flat_entropy import ln_bounds


def run():
    require(2**8 * 11**9 > 20**9, 'pq_flat_conditional: 2 ** 8 * 11 ** 9 > 20 ** 9')
    require(2**11 * 43**9 > 100**9, 'pq_flat_conditional: 2 ** 11 * 43 ** 9 > 100 ** 9')
    require(
        F(11, 20) + F(43, 100) < 1, 'pq_flat_conditional: F(11, 20) + F(43, 100) < 1'
    )
    kap = 3
    C = F(kap * 208 * 7**9, 3**7)
    require(C < 2**24, 'pq_flat_conditional: C < 2 ** 24')
    require(
        3 * (18433 + 24) < 10 * 5538,
        'pq_flat_conditional: 3 * (18433 + 24) < 10 * 5538',
    )
    bound = 2**32
    require(
        2 * 512**7 > 3 * (bound + 2) * C,
        'pq_flat_conditional: 2 * 512 ** 7 > 3 * (bound + 2) * C',
    )
    root = next(
        p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
    )
    path = (
        root
        / 'wiki/theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/evidence/continued_fractions.py'
    )
    spec = importlib.util.spec_from_file_location('held_binary_split', path)
    cf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cf)
    cf.first_test()
    bits = 16870
    l2, h2, scale = cf.log_interval(3, bits)
    l3, h3, _ = cf.log_interval(2, bits)
    require(3 * l2 > 2 * scale, 'pq_flat_conditional: 3 * l2 > 2 * scale')
    ln, ld, rn, rd = (l3, h2, h3, l2)
    pm2, pm1, qm2, qm1 = (0, 1, 1, 0)
    cap = 2**5538
    index = 0
    maxdigit = 0
    lastq = 0
    while True:
        a, lr = divmod(ln, ld)
        b, rr = divmod(rn, rd)
        require(
            a == b and lr > 0 and (rr > 0),
            'pq_flat_conditional: a == b and lr > 0 and (rr > 0)',
        )
        require(a < bound, 'pq_flat_conditional: a < bound')
        maxdigit = max(maxdigit, int(a))
        p, q = (a * pm1 + pm2, a * qm1 + qm2)
        if q > cap:
            break
        lastq = q
        ln, ld, rn, rd = (rd, rr, ld, lr)
        pm2, pm1, qm2, qm1 = (pm1, p, qm1, q)
        index += 1
    require(lastq <= cap < q, 'pq_flat_conditional: lastq <= cap < q')
    m = F(93312, 13) * 759037952 / 3 + F(319, 13)
    low2, up2 = ln_bounds(2)
    low3, up3 = ln_bounds(3)
    dlo, dhi = (low3 / up2, up3 / low2)
    maxerr = 1 / (3 * m * low2)
    best = None
    for n in range(1, 512):
        e = (n * dlo).__floor__() + 1
        require(
            e == (n * dhi).__floor__() + 1,
            'pq_flat_conditional: e == (n * dhi).__floor__() + 1',
        )
        gap = F(e, n) - dhi
        require(gap > maxerr, 'pq_flat_conditional: gap > maxerr')
        if best is None or gap < best[0]:
            best = (gap, n, e)
    counts = [1]
    for k in range(1, 401):
        counts.append(counts[max(0, k - 8)] + counts[max(0, k - 11)])
        require(
            counts[k] ** 9 <= 2 ** (k + 10),
            'pq_flat_conditional: counts[k] ** 9 <= 2 ** (k + 10)',
        )
    out = dict(
        standing='conditional on author-recorded L2921 minimum bound; no independent audit',
        normalized_spread_cap=kap,
        constant_C=str(C),
        period_cap_bits=5538,
        cf_interval_bits=bits,
        cf_digits=index + 1,
        max_partial_quotient=maxdigit,
        first_beyond_cap_bits=int(q.bit_length()),
        minimum_odd_bound=str(m),
        small_period_cases=511,
        small_closest_type=[best[1], best[2]],
        small_gap_lower=float(best[0]),
        allowed_gap_upper=float(maxerr),
        entropy_checks=400,
    )
    print(json.dumps(out, indent=2))
