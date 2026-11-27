"""Finite rational profiles supporting the uniform mixed-group arguments."""

from collections import Counter
from fractions import Fraction as F
from .common import require
from .core import N0, PERIOD, RET, T, word, rank, v3, pi, Q
from .algebra import original, replay, ap, C


def profile(w, center=None, content=None):
    a = c = 0
    rows = []
    for t in range(len(w) + 1):
        if t == len(w) or w[t] == 'O':
            constant = c + 2**t if center is None else c + 2**t - center * 3**a
            require(constant != 0, 'nonzero ternary profile constant')
            s = v3(abs(constant))
            require(
                s <= a if center is None else s < a + content,
                'source ternary content fixes the profile valuation',
            )
            slope = F(2, 3) ** s * F(3**a, 2**t)
            intercept = F(2, 3) ** s * F(c + 2**t, 2**t)
            require(intercept > 0, 'positive rank intercept')
            rows.append(dict(t=t, s=s, a=a, slope=str(slope), intercept=str(intercept)))
        if t < len(w) and w[t] == 'O':
            a += 1
            c = 3 * c + 2**t
    return rows


def run_suite():
    prefix = word(N0, 53)[0]
    pp = profile(prefix + RET['D']['U'] + RET['P']['U'])
    for row in pp:
        a, b = F(row['slope']), F(row['intercept'])
        require(a >= 1 and a * N0 + b >= N0 + 1, 'entire initial DP rank profile')
    tables = {
        c: profile(w, 61, 7)
        for c, w in (
            ('P', RET['P']['U']),
            ('DP', RET['D']['U'] + RET['P']['U']),
            ('E', RET['E']['U']),
        )
    }
    expected = {'P': F(9, 32), 'DP': F(59049, 524288), 'E': F(81, 512)}
    for c, rows in tables.items():
        require(
            min(F(r['slope']) for r in rows) == expected[c], c + ' minimum coefficient'
        )
    require(
        16 * expected['DP'] > 1 and 16 * expected['E'] > 1,
        'large group profile margins',
    )
    require(16 * F(3**15, 2**25) * expected['P'] > 1, 'interior P profile margin')
    require(ap(13) * (1 + C / 4619) < F(19, 20), 'all small group contraction')
    require(3**700 < 2**1111, 'uniform growth exponent')
    require(1164 * F(101, 100) ** 4 < 1212, 'bounded-large logarithmic coefficient')
    require(ap(13) < 1 < ap(14), 'exact contraction threshold')
    families = [[14] * 5, [14, 15] * 5, [14] * 20, [15, 14, 40, 20] * 8]
    actual = []
    for ps in families:
        code = ''.join('D' + 'P' * p for p in ps)
        for lift in (0, 1):
            n = original(code, 3075, 15, lift)
            row = replay(n, code + 'E')
            require(
                row['minimum_rank'] == n + 1, 'large code has no original rank descent'
            )
            r, S = len(ps), sum(ps)
            qs = (20 + 3 * r + 2 * S, 14 + 3 * r + 2 * S)
            counts = Counter()
            for source, q, sign in ((n, qs[0], 1), ((3 * n + 11) // 4, qs[1], -1)):
                st = pi(source)
                for _ in range(q):
                    counts[st] += sign
                    st = Q(*st)
                require(st == pi(row['z']), 'large code exact Q endpoint')
            g = sum(abs(c) for c in counts.values())
            require(
                9**g * rank((3 * n + 11) // 4) ** 8 > 8**g * (n + 1) ** 8,
                'specified fixed eighth-power payment fails',
            )
            actual.append(dict(groups=r, lift=lift, source_bits=n.bit_length(), cost=g))
    small = []
    for ps in ([0] * 48, [1] * 48, [13] * 48, [0, 14, 1, 40, 13, 15, 1, 20, 0]):
        code = ''.join('D' + 'P' * p for p in ps)
        n = original(code, 3075, 15)
        row = replay(n, code + 'E')
        z = word(n, 53)[3]
        for p in ps:
            u = F(z + 61, 4)
            require(u.denominator == 1 and u % 8192 == 4619, 'integer D input')
            for letter in 'D' + 'P' * p:
                z = word(z, len(RET[letter]['U']))[3]
            new = F(z + 61, 4)
            require(new == ap(p) * (u + C), 'group recurrence')
            require(
                new.denominator == 1 and v3(int(new)) == 7 * p, 'group ternary content'
            )
            require(
                2 ** (11 * p) <= F(6561 * u + 152597, 16384) < u, 'integer group fuel'
            )
            if p <= 13:
                require(20 * new < 19 * u, 'small group contracts')
        small.append(dict(groups=len(ps), bits=n.bit_length(), endpoint=str(row['z'])))
    # A cycle retains quadratic energy; an injective ray retains linear energy.
    for N in (16, 32, 127):
        ray = Counter(range(N))
        require(
            sum(x * x for x in ray.values()) == N, 'ray diagonal cannot be discarded'
        )
    return dict(
        initial_profile=pp,
        profiles=tables,
        large_originals=actual,
        changing_groups=small,
    )
