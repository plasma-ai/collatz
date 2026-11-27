"""Separate whole-pair arithmetic and exact endpoint-refresh fixtures; author checks."""

from fractions import Fraction as F
import math
from util.projective_envelope import ck


def run(refresh, near, rect, acq, projected):
    ck(
        (len(refresh), len(near), len(rect)) == (211, 70, 139),
        'complete declared finite domains',
    )
    ck(
        sum((r['head_exact'] for r in rect)) == 118,
        'exact triangle minima distinguished from intervals',
    )
    ck(
        len(acq['ranks']) == 1072
        and sum((r['rank'] < r['b'] for r in acq['ranks'])) == 61,
        'literal rank cases and actual early cycles',
    )
    ck(len(acq['banks']) == 18, 'actual acquired endpoint banks')
    for r in refresh + near:
        row = list(map(F, r['row']))
        h = len(row) // 2
        A, P = (row[:h], row[h:])
        D = math.lcm(*(x.denominator for x in row))
        raw = [int(D * x) for x in row]
        head = sum((x * 2**j for j, x in enumerate(raw[:h])))
        tail = sum((x * 2**j for j, x in enumerate(raw[h:])))
        content = math.gcd(head, tail)
        n = r['source']
        M = r['m']
        V = n * head + tail
        cost = n * sum((abs(x) * 2**j for j, x in enumerate(raw[:h]))) + sum(
            (abs(x) * 2**j for j, x in enumerate(raw[h:]))
        )
        ck(
            D % 2 and content == D and (V // content == 2**M),
            'independently cleared entire original pair',
        )
        ck(
            head // content % 2 and F(cost, content * 2**M) == F(r['price']),
            'primitive head parity, actual conductor and full bill',
        )
        a, offset = r['map']
        if isinstance(offset, int):
            x = n
            o = 0
            f = []
            for j in range(M):
                e = x % 2
                o += e
                f.append(F(offset * e, a**o))
                x = (a * x + offset) // 2 if e else x // 2
            for k in range(M):
                z = sum((A[j] * f[k - j] for j in range(min(k, h - 1) + 1)))
                ck(
                    z == (P[k] if k < h else 0),
                    'independently rebuilt full native contact',
                )
        ck(
            abs(F(r['price']) - F(r['old_price'])) <= F(r['correction']) / 2**M,
            'full integer-minimum transfer interval',
        )
    target = next(
        (
            r
            for r in refresh
            if r['source'] == 63728127
            and r['m'] == 192
            and (r['b'] == 1)
            and (r['mode'] == 'later')
        )
    )
    ck(
        target['Q'] == 98 and F(target['old_price']) == 1,
        'native old floor in exact rational arithmetic',
    )
    excess = F(target['price']) - 1
    ck(F(1, 2**166) < excess < F(1, 2**165), 'quoted new full primitive price interval')
    x = 63728127
    states = []
    for j in range(193):
        states.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    ck(len(set(states)) == len(states), 'quoted original prefix is distinct')
    target = next(
        (
            r
            for r in refresh
            if r['source'] == 63728127
            and r['m'] == 96
            and (r['b'] == 16)
            and (r['mode'] == 'later')
        )
    )
    ck(
        F(377, 100) < F(target['price']) < F(378, 100),
        'later-bank useful endpoint costs between 3.77 and 3.78',
    )
    ck(
        F(target['fixed_head_price']) > 10**12,
        'fixed original head does not get the optimized price',
    )
    for b, lo, hi, bits in [
        (24, F(106, 100), F(107, 100), 102),
        (48, F(121, 100), F(122, 100), 198),
        (72, F(158, 100), F(159, 100), 315),
    ]:
        r = next(
            (
                r
                for r in rect
                if r['source'] == 63728127 and r['m'] == 192 and (r['b'] == b)
            )
        )
        ck(
            lo < F(r['true_row_price']) < hi
            and int(r['primitive']['value_odd']).bit_length() == bits,
            'rectangular whole-value improvement retains its enormous odd endpoint',
        )
    ck(
        sum((F(r['price']) < F(r['old_price']) for r in near)) == 29,
        'both directions occur in near-balanced refresh',
    )
    ck(len(projected) == 56, 'complete eligible projected head progressions')
    r = next(
        (
            r
            for r in projected
            if r['source'] == 63728127
            and r['m'] == 96
            and (r['b'] == 16)
            and (r['mode'] == 'later')
        )
    )
    ck(
        F(14626, 1000) < F(r['balanced_progression']) < F(14627, 1000),
        'optimized entire head progression still pays balanced compression',
    )
    ck(
        514 < F(r['wide_at_projected']) < 515,
        'balanced optimum has a different wide coefficient bill',
    )
