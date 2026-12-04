"""Exact first-crossing states and common-profile checks on retained inputs."""

import json
from bisect import bisect_right
from fractions import Fraction
from pathlib import Path
from util.source_cells import H, step, analyse, Word
from util.integer_profiles import profile
from util.deep_sources import require

EV = Path(__file__).resolve().parents[1]


def prefix(m, d=3, b=1):
    ns = [m]
    As = [0]
    ws = [0]
    n1, a0 = step(m, d, b)
    H0 = H(m, 16)
    K1 = a0 + H(n1, 16)
    while As[-1] <= max(H0, K1):
        n, a = step(ns[-1], d, b)
        ns.append(n)
        As.append(As[-1] + a)
        ws.append(ws[-1] + 19 - 10 * a)
    j0 = bisect_right(As, H0) - 1
    T = bisect_right(As, K1) - 1
    mu = max(ws[: j0 + 1])
    crossings = [s for s in range(1, T + 1) if ws[s] >= mu + 4]
    return (ns, As, ws, H0, K1, j0, T, mu, crossings)


def row(m, d=3, b=1):
    ns, A, w, H0, K1, j0, T, mu, crossings = prefix(m, d, b)
    if not crossings:
        return None
    s = crossings[0]
    z = ns[s]
    g = w[s] - mu
    h = A[s] - H0
    lam = profile(z, H(z, 16), d, b)
    require(4 <= g <= 12, '4 <= g <= 12')
    require(w[s] > max(w[:s]), 'w[s] > max(w[:s])')
    require(
        all((w[u] <= mu + 3 for u in range(s))),
        'all((w[u] <= mu + 3 for u in range(s)))',
    )
    require(
        all((w[s] - w[u] >= g - 3 for u in range(s))),
        'all((w[s] - w[u] >= g - 3 for u in range(s)))',
    )
    if (d, b) == (3, 1):
        require(1 <= h <= 11, '1 <= h <= 11')
        require(
            all((w[s] - w[u] >= g for u in range(s) if A[s] - A[u] >= h)),
            'all((w[s] - w[u] >= g for u in range(s) if A[s] - A[u] >= h))',
        )
    r0 = m**10 << mu
    rz = z**10 << lam
    return dict(
        m=str(m),
        s=s,
        z=str(z),
        g=g,
        h=h,
        H0=H0,
        K1=K1,
        T=T,
        lambda0=mu,
        lambda_z=lam,
        smaller=z < m,
        profile_smaller=lam <= mu,
        anchor_rank_drop=rz < r0,
    )


def rational_check(row):
    m = Fraction(int(row['m_num']), int(row['m_den']))
    data = analyse(m, detail=True)
    require(data['first_rank_drop'] is None, "data['first_rank_drop'] is None")
    ns = list(map(Fraction, data['ns']))
    A = data['As']
    w = data['ws']
    mu = data['mus'][0]
    s = next((i for i in range(1, data['T'] + 1) if w[i] >= mu + 4))
    z = ns[s]
    g = w[s] - mu
    h = A[s] - data['H0']
    require(z.denominator == 1, 'z.denominator == 1')
    z = int(z)
    require(4 <= g <= 12 and 1 <= h <= 11, '4 <= g <= 12 and 1 <= h <= 11')
    require(
        all((w[i] <= mu + 3 for i in range(s))),
        'all((w[i] <= mu + 3 for i in range(s)))',
    )
    require(
        all((A[t] + H(ns[t], 16) >= A[s] for t in range(1, s + 1))),
        'all((A[t] + H(ns[t], 16) >= A[s] for t in range(1, s + 1)))',
    )
    for t in range(1, s + 1):
        q = A[t] + H(ns[t], 16) - A[s]
        require(
            data['mus'][t] - mu == g + profile(z, q),
            "data['mus'][t] - mu == g + profile(z, q)",
        )
    aa = [A[i + 1] - A[i] for i in range(s)]
    W = Word(aa)
    r, mod = W.residue()
    k = H(m, 1)
    require(not 2**k <= r < 2 ** (k + 1), 'not 2 ** k <= r < 2 ** (k + 1)')
    return dict(
        source_floor=m.numerator // m.denominator,
        source_denominator_power=next(
            (i for i in range(1, 500) if 3**i == m.denominator)
        ),
        original_anchor=row['z'],
        s=s,
        z=str(z),
        g=g,
        h=h,
        valuation=A[s],
        H0=data['H0'],
        T=data['T'],
        lambda0=mu,
        lambda_z=profile(z, H(z, 16)),
        binary_mod_power=A[s] + 1,
        binary_residue_bits=r.bit_length(),
        source_annulus=k,
        common_anchor_windows_checked=s,
    )


def run_checks():
    seeds = json.loads((EV / 'assets/glide_inputs.json').read_text())
    seeds += [
        1224961663,
        1837442495,
        51173735510107,
        100759293214567,
        6852539645233079741799,
        7219136416377236271195,
        30957503,
        21146727,
    ]
    rows = [r for m in seeds if (r := row(m)) is not None]
    require(len(rows) == 10, 'ten named nonimmediate first-crossing inputs')
    require(
        all(r['anchor_rank_drop'] for r in rows), 'finite crossing rank calibration'
    )
    for m, s, z, g, h in [
        (2081751768559, 416, 2643040165985, 5, 5),
        (51173735510107, 460, 54194779318049, 9, 1),
    ]:
        r = row(m)
        require(
            (r['s'], int(r['z']), r['g'], r['h']) == (s, z, g, h) and z > m,
            'earliest crossing need not lower ordinary height',
        )
    require(row(2788008987)['g'] == 12, 'first-comparison-domain gain ceiling attained')
    common = []
    for m in [1224961663, 51173735510107, 2081751768559, 7219136416377236271195]:
        data = analyse(m, detail=True)
        ns = list(map(int, data['ns']))
        A = data['As']
        w = data['ws']
        mu = data['mus'][0]
        s = next(t for t in range(1, data['T'] + 1) if w[t] >= mu + 4)
        z = ns[s]
        g = w[s] - mu
        checked = 0
        for t in range(1, s + 1):
            q = A[t] + H(ns[t], 16) - A[s]
            if t < data['first_rank_drop']:
                require(q >= 0, 'nondropping pre-anchor horizon contains anchor')
            if q >= 0:
                require(
                    data['mus'][t] - mu == g + profile(z, q),
                    'exact common anchor profile',
                )
                checked += 1
        common.append(dict(m=str(m), s=s, checked=checked, predecessor_gain=g - 9))
    rational = [
        rational_check(r)
        for r in json.loads((EV / 'assets/rational_bridge.json').read_text())
    ]
    require(
        [(r['s'], int(r['z']), r['g'], r['h']) for r in rational]
        == [(236, 28825743550745, 7, 5), (239, 102328708446629, 4, 7)],
        'rational anchor pins',
    )
    controls = []
    for d, b, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
        require(
            analyse(m, mult=d, add=b)['first_rank_drop'] is None,
            'native occupied failure',
        )
        controls.append(dict(d=d, b=b, m=m, crossing=row(m, d, b)))
    return dict(named=rows, common=common, rational=rational, native=controls)
