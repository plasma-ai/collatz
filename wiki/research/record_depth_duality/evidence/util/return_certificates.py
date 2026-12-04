"""Exact finite checks: critical returns and finite arithmetic certificates.

Author checks using complete residue lifting, without a large integer scan.
"""

from __future__ import annotations

from fractions import Fraction as F

from util.native import require


def critical_factors(k):
    boundaries = {F(1), F(2)}
    p3 = 1
    for _ in range(k):
        p3 *= 3
        boundaries.add(F(1 << p3.bit_length(), p3))
    boundaries = sorted(boundaries)
    out = []
    for left, right in zip(boundaries, boundaries[1:]):
        t = left
        word = []
        for _ in range(k):
            t *= 3
            e = 1 if t < 4 else 2
            t /= 1 << e
            word.append(e)
        out.append((left, right, tuple(word)))
    require(
        len({w for _, _, w in out}) == k + 1, 'len({w for _, _, w in out}) == k + 1'
    )
    return out


def step(d, e):
    if e == 1:
        return None if d % 3 else 2 * (d // 3)
    return (4 * d + 1) // 3


def trace(d, w):
    ds = [d]
    for e in w:
        d = step(d, e)
        if d is None:
            break
        ds.append(d)
    return ds


def prefix_lifts(word, cap):
    """Represent every native start in [0,cap] once modulus exceeds cap."""
    rows, modulus, scale = ([(0, 0)], 1, 1)
    for j, e in enumerate(word, 1):
        new = []
        for r, v in rows:
            for h in range(3):
                rr = r + h * modulus
                if rr > cap:
                    break
                vv = step(v + h * scale, e)
                if vv is not None:
                    new.append((rr, vv))
        rows = new
        modulus *= 3
        scale *= 1 << e
        if modulus > cap:
            return (j, [(r, v) for r, v in rows if r])
    raise ValueError('Need more prefix letters')


def surviving_starts(word, cap):
    k, rows = prefix_lifts(word, cap)
    for e in word[k:]:
        rows = [(r, z) for r, v in rows if (z := step(v, e)) is not None]
        if not rows:
            break
    return rows


def fixed_cap(w):
    s = sum(w)
    numerator, prefix = (0, 0)
    for i, e in enumerate(w):
        prefix += e
        if e == 2:
            numerator += 3**i * 2 ** (s - prefix)
    return numerator // abs(3 ** len(w) - 2**s)


def small_returns():
    tested, returns = (0, [])
    for p in range(1, 65):
        for _, _, w in critical_factors(p):
            cap = fixed_cap(w)
            tested += cap
            for d in range(1, cap + 1):
                ds = trace(d, w)
                if len(ds) == p + 1 and ds[-1] == d:
                    returns.append(dict(p=p, d=d, word=''.join('AB'[e - 1] for e in w)))
    require(tested == 366091, 'tested == 366091')
    require(
        all(row['d'] <= 3 for row in returns), "all((row['d'] <= 3 for row in returns))"
    )
    return dict(inputs=tested, returns=returns)


def census_minimum(cap=68132050):
    factors = critical_factors(60)
    k = 0
    while 3**k <= cap:
        k += 1
    groups = {}
    for _, _, w in factors:
        groups.setdefault(w[:k], []).append(w)
    survivors, candidates = ([], 0)
    for prefix, words in groups.items():
        kk, rows = prefix_lifts(prefix, cap)
        require(kk == k, 'kk == k')
        candidates += len(rows)
        for w in words:
            live = rows
            for e in w[k:]:
                live = [(r, z) for r, v in live if (z := step(v, e)) is not None]
                if not live:
                    break
            for d, end in live:
                survivors.append(
                    dict(d=d, end=end, word=''.join('AB'[e - 1] for e in w))
                )
    require(
        min(row['d'] for row in survivors) == cap,
        "min((row['d'] for row in survivors)) == cap",
    )
    return dict(
        cap=cap,
        phase_cells=len(factors),
        prefix_groups=len(groups),
        lifted_candidates=candidates,
        survivors=survivors,
    )


def return_ceiling():
    p3, record, record_p = (1, F(0), 0)
    for p in range(1, 14937):
        p3 *= 3
        low_s = p3.bit_length() - 1
        for s in (low_s, low_s + 1):
            b = s - p
            if not 0 <= b <= p:
                continue
            bound = F(2 * b * p3, 3 * abs(p3 - (1 << s)))
            if p >= 60 and p <= 14935:
                require(bound < 68132050, 'bound < 68132050')
                if bound > record:
                    record, record_p = (bound, p)
            if p == 14936 and bound > 68132050:
                next_bound = bound
    return dict(
        maximum_period=14935,
        largest_ceiling_period=record_p,
        largest_ceiling_floor=record.numerator // record.denominator,
        first_uncovered_period=14936,
        next_ceiling_floor=next_bound.numerator // next_bound.denominator,
    )


def stern_brocot(limit):
    out = [(1, 1)]
    lo, hi = ((0, 1), (1, 1))
    while True:
        b, p = (lo[0] + hi[0], lo[1] + hi[1])
        if p >= limit:
            return out
        out.append((b, p))
        if 1 << p + b < 3**p:
            lo = (b, p)
        else:
            hi = (b, p)


def square_checks():
    candidates = stern_brocot(190537)
    large = [(b, p) for b, p in candidates if p >= 14936]
    canonical = []
    ceilings = []
    for b, p in large:
        w = tuple(1 + ((i + 1) * b // p - i * b // p) for i in range(60))
        canonical.append(w)
        ceilings.append(F(2 * b * 3**p, 3 * abs(3**p - (1 << p + b))))
    require(len(set(canonical)) == 1, 'len(set(canonical)) == 1')
    cap = max(c.numerator // c.denominator for c in ceilings)
    survivors = surviving_starts(canonical[0], cap)
    require(not survivors, 'not survivors', survivors[:10])
    small_classifications = []
    for p in range(1, 101):
        roots = set()
        for _, _, w in critical_factors(2 * p):
            root = w[:p]
            if w[p:] == root and (
                not any(p % q == 0 and root == root[:q] * (p // q) for q in range(1, p))
            ):
                roots.add(''.join('AB'[e - 1] for e in root))
        if roots:
            base = next(iter(roots))
            require(
                all(w in base + base for w in roots),
                'all((w in base + base for w in roots))',
            )
            require(
                (base.count('B'), p) in candidates, "(base.count('B'), p) in candidates"
            )
            small_classifications.append(dict(p=p, b=base.count('B'), roots=len(roots)))
    return dict(
        candidate_periods=[p for b, p in candidates],
        large_periods=[p for b, p in large],
        common_prefix=''.join('AB'[e - 1] for e in canonical[0]),
        cap=cap,
        positive_prefix_survivors=survivors,
        complete_small_classification=small_classifications,
    )


def run():
    report = {}
    for name, fn in [
        ('small_returns', small_returns),
        ('minimum', census_minimum),
        ('ceiling', return_ceiling),
        ('square', square_checks),
    ]:
        report[name] = fn()
    require(report['minimum']['prefix_groups'] == 18, 'complete prefix group count')
    require(
        report['minimum']['lifted_candidates'] == 540002,
        'complete lifted candidate count',
    )
    require(
        len(report['minimum']['survivors']) == 1,
        'unique positive length-60 survivor under cap',
    )
    require(
        report['minimum']['survivors'][0]['end'] == 127337333,
        'resolved survivor endpoint',
    )
    require(
        report['ceiling']['largest_ceiling_period'] == 14271,
        'ceiling maximizing period',
    )
    require(report['ceiling']['largest_ceiling_floor'] == 52747787, 'ceiling floor')
    require(
        report['square']['large_periods']
        == [14936, 15601, 16266, 31867, 47468, 79335, 111202],
        'complete large candidate list',
    )
    require(report['square']['cap'] == 12045419531, 'common-prefix complete cap')
    return report
