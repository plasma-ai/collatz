"""Exact finite checks of joint source bounds and failed sufficient suppliers.

Author evidence only; the selected integers carry no record-table premise.
"""

import json
from pathlib import Path

from util.source_cells import analyse, H, step
from util.integer_profiles import profile
from util.critical_supports import cap, CORE
from util.deep_sources import coarse, require, first_envelope

HERE = Path(__file__).resolve().parent


def raw_reverse_levels(z, depth=8, mult=3, add=1):
    """No source/rank/height cuts: literal divisibility and strict ballot only."""
    front = [(z, 0)]
    levels = []
    for j in range(1, depth + 1):
        new = []
        for n, B in front:
            for a in range(1, (19 * j - 1) // 10 - B + 1):
                if ((n << a) - add) % mult:
                    continue
                m = ((n << a) - add) // mult
                require(
                    mult * m + add == n << a and m > 0 and m % 2, 'native odd inverse'
                )
                new.append((m, B + a))
        levels.append(len(new))
        front = new
        if not front:
            break
    return levels


def weighted_glide(m):
    n = m
    t = 0
    while True:
        n, _ = step(n)
        t += 1
        if n < m:
            break
        require(t < 10000, 'glide input cap')
    # For t<glide, n_t>=m.  For t>=glide, n_t>=1 and the following
    # monotone exponential already exceeds m^10.  Thus no weighted drop
    # occurs at ANY time, including after the known glide.
    require((1 << (19 * t)) > m**10 * 3 ** (10 * t), 'all-time weighted-glide tail')
    require((1 << 19) > 3**10, 'positive weighted drift')
    d = analyse(m, detail=True)
    require(d['first_rank_drop'] is not None, 'actual P16 holds at counterexample')
    return dict(
        m=str(m),
        glide=t,
        first_drop=d['first_rank_drop'],
        all_time_weighted_nondrop=True,
    )


def greedy_certificate():
    words = [
        [1, 2, 2, 1, 1, 1, 3, 1, 1, 2, 2, 4, 2, 3, 2, 2],
        [1, 2, 2, 1, 1, 1, 3, 1, 3, 3, 2, 1, 2, 2, 3, 1, 2],
    ]
    rows = []
    for no, word in enumerate(words):
        n = 137
        B = 0
        for j, a in enumerate(word, 1):
            old = n
            require(((old << a) - 1) % 3 == 0, 'greedy witness divisibility')
            n = ((old << a) - 1) // 3
            if no == 0:
                choices = []
                for b in range(1, (19 * j - 1) // 10 - B + 1):
                    if ((old << b) - 1) % 3 == 0:
                        x = ((old << b) - 1) // 3
                        if x >= 33 and x % 3:
                            choices.append((B + b, x, b))
                require(a == min(choices)[2], 'actual greedy choice')
            B += a
            require(
                n >= 33 and n % 2 and 10 * B < 19 * j, 'strict literal reverse path'
            )
        rows.append(dict(word=word, n=n, B=B))
    require((rows[0]['n'], rows[0]['B']) == (3265, 30), 'greedy terminal prefix')
    require(
        ((3265 << 2) - 1) // 3 == 4353 and 4353 % 3 == 0,
        'greedy cannot continue beyond depth17',
    )
    require((rows[1]['n'], rows[1]['B']) == (2201, 31), 'alternative inverse path')
    require(
        ((2201 << 3) - 1) // 3 == 5869 and 5869 % 3 != 0 and 19 * 18 - 10 * 34 == 2,
        'discarded branch continues through depth18',
    )
    return rows


def cut_replay(m, d=3, b=1):
    data = analyse(m, mult=d, add=b, detail=True)
    ns = list(map(int, data['ns']))
    A, w, mu = data['As'], data['ws'], data['mus']
    s = data['argmax'][1]
    z = ns[s]
    g = mu[1] - mu[0]
    premises = (
        all(33 * (d * x + b) < 100 * x for x in ns[:s])
        and data['H0'] < A[s] <= data['H0'] + 11
        and 4 <= g <= 99
    )
    out = dict(
        m=str(m),
        mult=d,
        add=b,
        s=s,
        z=str(z),
        g=g,
        literal_bound_premises=premises,
        first_drop=data['first_rank_drop'],
    )
    if not premises:
        return out
    for t in range(1, s + 1):
        Rt = ns[t] ** 10 << (mu[t] - w[t])
        if Rt >= m**10 << mu[0]:
            require(
                ns[t] ** 225 << (19 * t + 15) > m**225,
                ('tilted necessary barrier', m, t),
            )
    G = 99
    cuts = []
    for j in range(s):
        t = s - j
        B = A[s] - A[t]
        credit = 19 * j - 10 * B
        if B >= 11:
            G = min(G, credit)
            require(g <= G, ('shell gain preserves actual source', m, j, g, G))
        lam = mu[t] - w[t]
        Dj = (lam - credit + 3 * j + G - 1) // 3
        Rt = ns[t] ** 10 << lam
        # If either new necessary cut is reversed, the EXACT rank at this
        # original positive time must drop.  This tests the implication.
        time_fails = s > Dj
        size_fails = m**225 * z**95 >= Rt**8 << (8 * G)
        if time_fails or size_fails:
            require(Rt < m**10 << mu[0], ('cut must imply actual rank drop', m, t))
            cuts.append(t)
        if (d, b) == (3, -1):
            require(not time_fails and not size_fails, 'native minus failure retained')
    out.update(gain_cap=G, cut_times=len(cuts), first_cut=min(cuts) if cuts else None)
    return out


def run_checks():
    require(100**1563 < (1 << 2500) * 33**1563, 'exact logarithm upper bound')
    inputs = json.loads((HERE.parent / 'assets' / 'glide_inputs.json').read_text())
    original = [dict(x=str(m)) for m in inputs if cap(m, profile(m, H(m, 16))) >= CORE]
    require(len(original) == 20, 'declared input count')
    require(all(int(r['x']) % 3 != 2 for r in original), 'original anchors ineligible')
    eligible = []
    for r in original:
        x = int(r['x'])
        z, a = step(x)
        require(a == 1, 'eligible successor is literal valuation-one image')
        levels = raw_reverse_levels(z)
        require(
            levels[-1] == 0 and len(levels) <= 7, 'complete short reverse extinction'
        )
        for shift in (1, 17):
            require(
                raw_reverse_levels(z + 2 * 3**7 * shift) == levels,
                'ternary cylinder calibration',
            )
        eligible.append(
            dict(x=str(x), z=str(z), lam=profile(z, H(z, 16)), levels=levels)
        )
    glides = [weighted_glide(m) for m in (63728127, 2081751768559, 1008932249296231)]
    c2 = analyse(2081751768559, detail=True)
    cert = first_envelope(c2)
    require(
        cert is not None and cert['deep'] and cert['extra'] == 142,
        'deep support counterexample',
    )
    s = c2['argmax'][1]
    z = int(c2['ns'][s])
    require(
        (s, z, c2['first_rank_drop']) == (420, 3345097710077, 28),
        'C2 counterexample source',
    )
    require(
        (c2['H0'], c2['J0'], c2['As'][s], c2['mus'][0], c2['mus'][s] - c2['ws'][s])
        == (654, 411, 665, 1309, 66),
        'C2 exact profile',
    )
    require(
        z > 2081751768559 and z**10 << 66 < 2081751768559**10 << 1309,
        'C2 fails but rank drops',
    )
    for m in (12235060455, 1008932249296231):
        d = analyse(m, detail=True)
        require(
            min(map(int, d['ns'][: d['T'] + 1])) == m and d['first_rank_drop'] == 1,
            'necessary tilted-floor converse refuted',
        )
    cuts = []
    for m in (
        30957503,
        21146727,
        1224961663,
        51173735510107,
        100759293214567,
        6852539645233079741799,
        7219136416377236271195,
        2081751768559,
    ):
        cuts.append(cut_replay(m))
    for d, b, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        row = cut_replay(m, d, b)
        require(row['first_drop'] is None, 'native rank failure')
        if d == 5:
            require(
                not row['literal_bound_premises'],
                'five control violates literal premises',
            )
        cuts.append(row)
    for z in (7, 91):
        require(
            raw_reverse_levels(z, mult=3, add=-1)[-1] > 0,
            'native inverse tree survives',
        )
    # The side supplier and surviving exit-rank supplier get exact first
    # tests on every newly selected glide input, without assuming coverage.
    q32 = []
    exits = []
    first_drops = []
    envelopes = []
    for m in inputs:
        d = analyse(m, detail=True)
        first_drops.append(d['first_rank_drop'])
        cert = first_envelope(d)
        require(cert is not None, 'complete finite prefix envelope')
        envelopes.append(cert)
        c = coarse(m)
        require(c is not None, 'finite Q32 first test')
        q32.append(dict(m=str(m), t=c['t']))
        if d['first_rank_drop'] > 1:
            e = d['J0'] + 1
            y = int(d['ns'][e])
            require(
                e <= d['T']
                and y**10 << (d['mus'][e] - d['ws'][e]) < m**10 << d['mus'][0],
                'finite exit-rank comparison',
            )
            exits.append(dict(m=str(m), exit=e, y=str(y)))
    require(
        first_drops.count(1) == 28 and sorted(first_drops)[-2:] == [2, 28],
        'thirty complete rank tests',
    )
    out = dict(
        exact_log_bound=True,
        eligible_flat_anchors=eligible,
        greedy_counterexample=greedy_certificate(),
        weighted_glide_refutations=glides,
        cut_checks=cuts,
        Q32=q32,
        exit_rank_checks=exits,
    )
    require(
        sum(row['deep'] for row in envelopes) == 13, 'thirteen deep selected inputs'
    )
    out['first_rank_drops'] = first_drops
    out['envelopes'] = envelopes
    out['support_counterexample'] = dict(
        m='2081751768559', z=str(z), s=s, first=c2['first_rank_drop']
    )
    return out
