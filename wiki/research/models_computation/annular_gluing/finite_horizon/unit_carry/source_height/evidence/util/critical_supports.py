"""Exact critical-anchor bounds retaining the original source height."""

import json
from fractions import Fraction
from util.deep_sources import analyse, H, require, test_rank
from util.dual_cells import ROOT, Word
from util.integer_profiles import profile

CORE = 3080831


def iroot(n, k):
    if n < 1:
        return 0
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    require(lo**k <= n < (lo + 1) ** k, 'exact root floor')
    return lo


def cap(z, lam):
    return iroot(((1 << (8 * (lam + 99))) - 1) // z**15, 225)


def inspect(m, d=3, b=1):
    data = analyse(m, mult=d, add=b, detail=True)
    ns = list(map(int, data['ns']))
    A = data['As']
    w = data['ws']
    mu = data['mus']
    s = data['argmax'][1]
    z = ns[s]
    g = mu[1] - mu[0]
    lam = profile(z, H(z, 16), d, b)
    require(lam == mu[s] - w[s], 'same source and endpoint rank profile')
    drift = all(33 * (d * n + b) <= 100 * n for n in ns[:s])
    after = A[s] > data['H0']
    guard = (m**225 * z**15 >= 1 << (8 * (lam + g))) if lam + g >= 0 else True
    row = dict(
        m=str(m),
        mult=d,
        add=b,
        s=s,
        A=A[s],
        z=str(z),
        gain=g,
        source_lambda=mu[0],
        support_lambda=lam,
        minimum=min(ns[: s + 1]),
        drift=drift,
        after_original_horizon=after,
        guard=guard,
        source_cap=str(cap(z, lam)),
        reverse_depth_cap=(lam + 98) // 3,
        time_guard=3 * s >= lam + g,
        first_drop=data['first_rank_drop'],
    )
    if drift and after:
        # Strict lower bound on the original rank, proved without logarithms.
        left = m**80 << (8 * (mu[0] + g))
        right = m**225 * z**95
        require(left > right, 'original-height lower rank bound')
        if guard:
            require(
                test_rank(m, z, A[s], s, mu[s] - mu[0]), 'critical guard forces drop'
            )
        if 3 * s >= lam + g:
            require(
                test_rank(m, z, A[s], s, mu[s] - mu[0]), 'time discount forces drop'
            )
    if (d, b) == (3, 1):
        require(data['first_rank_drop'] > 1, 'selected nonimmediate source')
        require(4 <= g <= 99 and after and s <= data['T'], 'literal supporting shell')
        require(
            w[s] > max(w[:s])
            and all(10 * (A[s] - A[s - j]) < 19 * j for j in range(1, s + 1)),
            'strict reverse ballot constraints',
        )
        require(min(ns[: s + 1]) >= 33 and drift, 'literal large-state drift')
        require(guard, 'finite critical-anchor calibration')
        require(z < m and lam <= mu[0], 'finite separated support comparison')
        require(m > cap(z, lam), 'uniform-in-g source cap excludes this source')
        require(3 * s >= lam + g, 'finite time-discount calibration')
    else:
        require(data['first_rank_drop'] is None, 'native cycle failure')
        require(not (drift and after and guard), 'native arithmetic not falsely pruned')
    return row


def rational_cells():
    out = []
    items = [
        (
            'L5013',
            ROOT
            / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json',
            207410787791,
        ),
        (
            'L5722',
            ROOT
            / 'wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/assets/late_period_witness.json',
            10383226991,
        ),
    ]
    for tag, path, m in items:
        data = json.loads(path.read_text())
        word = list(map(int, data['closure_word'])) if tag == 'L5013' else data['word']
        W = Word(word)
        failed, T, js, mus = W.failure(m)
        require(failed, 'retained relaxed failing cell')
        s = max(range(1, js[1] + 1), key=lambda j: W.w[j])
        z = Fraction(W.P[s] * m + W.C[s], 1 << W.A[s])
        lam = mus[s] - W.w[s]
        out.append(
            dict(
                tag=tag,
                m=m,
                s=s,
                z_num=str(z.numerator),
                z_den=str(z.denominator),
                support_smaller=z < m,
                source_lambda=mus[0],
                support_lambda=lam,
            )
        )
        require(not (z < m and lam <= mus[0]), 'rational support comparison must fail')
        require(z.denominator > 1, 'these new supports are not literal integer states')
    late = out[1]
    require(
        late['support_smaller'] and late['support_lambda'] > late['source_lambda'],
        'late rational obstruction defeats profile domination despite smaller height',
    )
    return out


def run_checks():
    require(100**5 < 256 * 33**5, 'literal rational drift estimate')
    require(
        3**16 > (1 << 25) and 50**16 < (1 << 10) * 33**16, 'exact first-shell width'
    )
    require(
        (1 << 15) < 3**10 and 100**10 < (1 << 16) * 33**10,
        'exact first-comparison threshold',
    )
    require(100**16 < (1 << 26) * 33**16, 'nested horizon when first letter >=2')
    out = dict(literal=[], native=[], anchor_caps=[], rational=rational_cells())
    for m in (
        30957503,
        21146727,
        1224961663,
        1837442495,
        1451806415,
        51173735510107,
        100759293214567,
        268360655214719480367,
        6852539645233079741799,
        7219136416377236271195,
    ):
        r = inspect(m)
        out['literal'].append(r)
        print(
            'literal',
            m,
            'support',
            r['z'],
            'lambda',
            r['support_lambda'],
            'gain',
            r['gain'],
            'source cap',
            r['source_cap'],
            flush=True,
        )
    for d, b, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        out['native'].append(inspect(m, d, b))
    anchors = sorted(
        {27, 41, 118097, 252233, 425645, *[int(r['z']) for r in out['literal']]}
    )
    for z in anchors:
        lam = profile(z, H(z, 16))
        M = cap(z, lam)
        out['anchor_caps'].append(
            dict(
                z=str(z),
                lambda_value=lam,
                M=str(M),
                below_core=M < CORE,
                max_reverse_depth=(lam + 98) // 3,
                max_reverse_cost=H(M, 16) + 11 if M else 0,
            )
        )
    print('PASS critical original-source bounds, rational obstruction, native controls')

    return out
