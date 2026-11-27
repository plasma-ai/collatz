"""Exact formal controls checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run():
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction as Q
    from math import gcd
    from pathlib import Path

    from completion import bank_data
    from forks import fork_data
    from histories import history, odd, pd_times, v2
    from two_row import certified_factor

    H = history(704, 3, 1000)
    ds, pd = pd_times(H[0], len(H[0]) - 1)
    R = [fork_data(H, 3, d, *abc) for d, abc in [(1, (13, 22, 46)), (2, (12, 37, 41))]]
    K = [bank_data(H, r)['K'] for r in R]
    if H[0][-1] not in (2, 3):
        raise AssertionError('Exact obligation: H[0][-1] in (2, 3)')
    for r in R:
        if not all((pd[t] and pd[t + 1] for t in r['starts'])):
            raise AssertionError(
                "Exact obligation: all((pd[t] and pd[t + 1] for t in r['starts']))"
            )
        if not r['gw1'] == r['gw2'] == 1:
            raise AssertionError("Exact obligation: r['gw1'] == r['gw2'] == 1")
    w = [2, -17, -1, 2]
    rows = [R[0]['F'], R[1]['F'], K[0], K[1]]
    J = [sum((c * f[j] for c, f in zip(w, rows))) for j in (0, 1)]
    e = 704 * J[0] + J[1]
    content = gcd(*J)
    q = odd(e)
    A0 = w[0] * rows[0][0] + w[1] * rows[1][0]
    k1, k2 = (K[0][0], K[1][0])
    if not (e // content == 2**49 and q == 20520621):
        raise AssertionError(
            'Exact obligation: e // content == 2 ** 49 and q == 20520621'
        )
    if not (A0 - k1 + 2 * k2) % q == 0:
        raise AssertionError('Exact obligation: (A0 - k1 + 2 * k2) % q == 0')
    if not gcd(q, k1, k2) == gcd(q, gcd(k1, k2)):
        raise AssertionError('Exact obligation: gcd(q, k1, k2) == gcd(q, gcd(k1, k2))')
    joint = dict(
        weights=w,
        raw=J,
        content=content,
        primitive=[x // content for x in J],
        primitive_value=e // content,
        ratio=str(Q(2**49, sum(map(abs, J)) // content)),
        q=q,
        q_factors=certified_factor(q),
        zero_multipliers=[k1, k2],
        zero_gcd=gcd(k1, k2),
        joint_obstruction=gcd(q, k1, k2),
        leading_residue=A0 % q,
        zero_cost=3,
        near_cycle_contents=[r[k] for r in R for k in ['gw1', 'gw2']],
    )
    small = []
    for t in range(-3, 4):
        for s in range(-3, 4):
            if abs(t) + abs(s) <= 3 and (A0 + t * k1 + s * k2) % q == 0:
                small.append([t, s])
    joint['zero_completions_through_cost_3'] = small
    interval = (Q(19, 11), Q(5))

    def fa(x):
        return (5 + 8 * x) / 9

    def fb(x):
        return (19 + 16 * x) / 27

    IA = tuple(map(fa, interval))
    IB = tuple(map(fb, interval))
    if not (IA == (Q(23, 11), Q(5)) and IB == (Q(19, 11), Q(11, 3))):
        raise AssertionError(
            'Exact obligation: IA == (Q(23, 11), Q(5)) and IB == (Q(19, 11), Q(11, 3))'
        )
    if not IB[1] >= IA[0]:
        raise AssertionError('Exact obligation: IB[1] >= IA[0]')
    addresses = []
    for j in range(33):
        target = Q(2) + Q(j, 32)
        value = target
        word = ''
        blocks = []
        for _ in range(80):
            if IA[0] <= value <= IA[1]:
                blocks.append('110')
                word += '110'
                value = (9 * value - 5) / 8
            else:
                if not IB[0] <= value <= IB[1]:
                    raise AssertionError('Exact obligation: IB[0] <= value <= IB[1]')
                blocks.append('1110')
                word += '1110'
                value = (27 * value - 19) / 16
            if not interval[0] <= value <= interval[1]:
                raise AssertionError(
                    'Exact obligation: interval[0] <= value <= interval[1]'
                )
        o = 0
        s = Q(0)
        for t, b in enumerate(word):
            if b == '1':
                o += 1
                s += Q(2**t, 3**o)
        if not s + Q(2 ** len(word), 3**o) * value == target:
            raise AssertionError(
                'Exact obligation: s + Q(2 ** len(word), 3 ** o) * value == target'
            )
        for b in blocks:
            if b not in ('110', '1110'):
                raise AssertionError("Exact obligation: b in ('110', '1110')")
        addresses.append(dict(target=str(target), word=word, residual=str(value)))
    ifs = dict(
        interval=list(map(str, interval)),
        image_110=list(map(str, IA)),
        image_1110=list(map(str, IB)),
        targets=len(addresses),
        addresses=addresses,
    )
    boundary = []
    for d in range(5):
        for H0 in (8, 16, 32):
            h = H0
            run = d + 2 * h // 3 + 1
            if not 3 * run - 2 * h > 3 * d:
                raise AssertionError('Exact obligation: 3 * run - 2 * h > 3 * d')
            boundary.append(
                dict(depth=d, common_prefix=H0, forbidden_horizon=h, run=run)
            )
    adjacency = []
    for z in (3, 4, 5):
        hz = history(z, 3, 100)
        if hz[0][-1] not in (2, 3):
            raise AssertionError('Exact obligation: hz[0][-1] in (2, 3)')
        if not all((v2(n) <= 2 for n in hz[0])):
            raise AssertionError('Exact obligation: all((v2(n) <= 2 for n in hz[0]))')
        adjacency.append(dict(seed=z, orbit=hz[0], max_depth=max(map(v2, hz[0]))))
    shadow = []
    t = 0
    ones = 0
    length = 0
    for j in range(1, 101):
        k = j * j
        kn = (j + 1) ** 2
        gap = 3 * kn // 2 - j
        h = 3 * k - 2 * t
        tn = t + k + gap
        hn = 3 * kn - 2 * tn
        eps = kn % 2
        mindepth = (2 * j + eps + 4) // 5
        if not hn - h == -5 * k + 2 * j + eps < 0:
            raise AssertionError('Exact obligation: hn - h == -5 * k + 2 * j + eps < 0')
        predicted = [i for i in range(k) if k - i >= mindepth]
        computed = [i for i in range(k) if h - 5 * i >= hn]
        if not predicted == computed:
            raise AssertionError('Exact obligation: predicted == computed')
        if not hn > -2 * (t + k):
            raise AssertionError('Exact obligation: hn > -2 * (t + k)')
        ones += k
        length += k + gap
        if j in (1, 2, 5, 10, 20, 50, 100):
            shadow.append(
                dict(
                    j=j,
                    min_pd_depth=mindepth,
                    ones=ones,
                    length=length,
                    density=str(Q(ones, length)),
                )
            )
        t = tn
    fast = []
    ones = 0
    t = 0
    for j in range(1, 8):
        k = 2**2**j
        kn = 2**2 ** (j + 1)
        gap = 3 * kn // 2 - k
        h = 3 * k - 2 * t
        tn = t + k + gap
        hn = 3 * kn - 2 * tn
        if not hn - h == -3 * k < 0:
            raise AssertionError('Exact obligation: hn - h == -3 * k < 0')
        ones += k
        fast.append(
            dict(
                j=j,
                min_pd_depth=(2 * k + 4) // 5,
                density_before_next_run=str(Q(ones, tn)),
            )
        )
        t = tn
    out = dict(
        joint=joint,
        ifs=ifs,
        boundary=boundary,
        adjacency=adjacency,
        shadow_regular=shadow,
        shadow_fast=fast,
    )
    return out
