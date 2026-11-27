"""Exact carry decoder, literal pd fixtures and variable-word CRT tests.

No claim is made that a finite quinary trajectory has global pd starts.
Finite phase bins are diagnostics, not distribution or independence claims.
"""

from util.common import need
from collections import Counter
from fractions import Fraction as F
from itertools import product
import math


def prefix(word, q=3):
    p, e, d = (1, 0, 1)
    for bit in word:
        if bit:
            p *= q
            e *= q
        else:
            e += d
        d *= 2
    return (p, e, d)


def decode(c, t, q=3):
    out = []
    for _ in range(t):
        need(c.denominator % 2, 'c.denominator % 2')
        even_step = c.numerator % 2
        out.append(1 - even_step)
        c = (c - 1) / 2 if even_step else q * c / 2
    need(c == 0, 'c == 0')
    return tuple(out)


def v2(n):
    return (n & -n).bit_length() - 1


def ilog_fraction(num, den, q):
    ell = max(0, int((math.log(num) - math.log(den)) / math.log(q)))
    while q ** (ell + 1) * den <= num:
        ell += 1
    while q**ell * den > num:
        ell -= 1
    return ell


def orbit(x0, q, max_steps):
    x, p, e, d = (x0, 1, 0, 1)
    z0 = (q - 2) * x0 + 1
    rows, word = ([], [])
    for t in range(max_steps + 1):
        z = (q - 2) * x + 1
        need(d * z == p * z0 + e, 'd * z == p * z0 + e')
        c = F(e, p)
        need(
            (c.numerator + z0 * c.denominator) % d == 0,
            '(c.numerator + z0 * c.denominator) % d == 0',
        )
        ell = ilog_fraction(p + e, d, q)
        mantissa = F(p + e, d * q**ell)
        theta = math.log(float(mantissa), q)
        rows.append(dict(t=t, x=x, z=z, d=v2(z), p=p, e=e, ell=ell, theta=theta))
        if q == 3 and x == 1:
            break
        bit = x % 2
        word.append(bit)
        if bit:
            x = (q * x + 1) // 2
            p *= q
            e *= q
        else:
            x //= 2
            e += d
        d *= 2
    high = None
    pd = []
    for r in reversed(rows):
        score = 3 * r['d'] - 2 * r['t']
        if high is None or score >= high:
            pd.append(r['t'])
            high = score
    pd.reverse()
    need(
        decode(F(rows[-1]['e'], rows[-1]['p']), len(rows) - 1, q)
        == tuple(word[: len(rows) - 1]),
        "decode(F(rows[-1]['e'], rows[-1]['p']), len(rows) - 1, q) == tuple(word[:len(rows) - 1])",
    )
    return (rows, word, pd)


def joint_fixture(x0, q, steps):
    rows, word, pd = orbit(x0, q, steps)
    counts = Counter(
        (
            (min(7, int(8 * rows[t]['theta'])), rows[t]['z'] % 8)
            for t in pd
            if t < len(rows) - 8
        )
    )
    return (
        dict(
            q=q,
            x0=x0,
            steps=len(rows) - 1,
            pd_kind='global, complete convergent orbit'
            if q == 3
            else 'finite-horizon D3 only',
            pd_count=len(pd),
            occupied_joint_cells=len(counts),
            joint=[[a, b, n] for (a, b), n in sorted(counts.items())],
        ),
        (rows, word, pd),
    )


def variable_returns(fixture):
    rows, word, pd = fixture
    records = []
    for a, b in zip(pd, pd[1:]):
        w = tuple(word[a:b])
        p, e, d = prefix(w)
        need(
            d * rows[b]['z'] == p * rows[a]['z'] + e,
            "d * rows[b]['z'] == p * rows[a]['z'] + e",
        )
        records.append(
            dict(
                t=a,
                next=b,
                word=''.join(map(str, w)),
                source=rows[a]['z'],
                center=rows[b]['z'],
                p=p,
                e=e,
                d=d,
            )
        )
    frequencies = Counter((r['word'] for r in records))
    alphabet = [
        w
        for w, _ in frequencies.most_common()
        if prefix(tuple(map(int, w)))[0] > prefix(tuple(map(int, w)))[2]
    ][:3]
    chosen = [r for r in records if r['word'] in alphabet]
    inversion = next(
        (
            (a, b)
            for a, b in product(chosen, repeat=2)
            if a['source'] < b['source'] and a['center'] > b['center']
        ),
        None,
    )
    crt_checks = []
    for i in range(len(records) - 1):
        left, right = records[i : i + 2]
        if left['word'] not in alphabet or right['word'] not in alphabet:
            continue
        z = left['center']
        a, b = (left['p'], right['d'])
        past = left['e'] * pow(left['d'], -1, a) % a if a > 1 else 0
        future = -right['e'] * pow(right['p'], -1, b) % b
        crt = past + a * ((future - past) * pow(a, -1, b) % b)
        need(z % (a * b) == crt, 'z % (a * b) == crt')
        source, rem = divmod(left['d'] * z - left['e'], left['p'])
        need(
            rem == 0 and source == left['source'],
            "rem == 0 and source == left['source']",
        )
        total_word = tuple(map(int, left['word'] + right['word']))
        p, e, d = prefix(total_word)
        need(
            source % d == -e * pow(p, -1, d) % d, 'source % d == -e * pow(p, -1, d) % d'
        )
        crt_checks.append(
            dict(
                past_word=left['word'],
                future_word=right['word'],
                source=source,
                center=z,
                crt=crt,
                modulus=a * b,
            )
        )
    return dict(
        alphabet=alphabet,
        frequencies=dict(frequencies),
        inversion=inversion,
        crt_checks=crt_checks,
    )


def critical_formal_control(length=1000):
    odds, o, power = ([], 0, 1)
    for t in range(length + 6):
        while power * 3 <= 2**t:
            power *= 3
            o += 1
        need(power <= 2**t < 3 * power, 'power <= 2 ** t < 3 * power')
        odds.append(o)
    word = [b - a for a, b in zip(odds, odds[1:])]
    need(all((e in (0, 1) for e in word)), 'all((e in (0, 1) for e in word))')
    need('111' not in ''.join(map(str, word)), "'111' not in ''.join(map(str, word))")
    z0 = 3
    p, e, d = prefix(word[:length])
    z = F(p * z0 + e, d)
    even = length - odds[length]
    need(F(1, 3) < F(p, d) <= 1, 'F(1, 3) < F(p, d) <= 1')
    need(F(z0 + even, 3) < z <= z0 + 3 * even, 'F(z0 + even, 3) < z <= z0 + 3 * even')
    depths = []
    for t in range(length + 3):
        k = 0
        while word[t + k]:
            k += 1
        depths.append(k)
    pd = []
    for t in range(length):
        if all((3 * depths[t + k] - 2 * k <= 3 * depths[t] for k in range(4))):
            pd.append(t)
    need(
        pd == [t for t in range(length) if word[t]],
        'pd == [t for t in range(length) if word[t]]',
    )
    lifts = []
    for n in (12, 24, 48, 96):
        pp, ee, dd = prefix(word[:n])
        lift = -ee * pow(pp, -1, dd) % dd
        if lift < 2:
            lift += dd
        zz = lift
        for bit in word[:n]:
            need((zz + 1) % 2 == bit, '(zz + 1) % 2 == bit')
            zz = (3 * zz if bit else zz + 1) // 2
        need(dd * zz == pp * lift + ee, 'dd * zz == pp * lift + ee')
        lifts.append(dict(length=n, z0=lift))
    return dict(
        length=length,
        odd_count=odds[length],
        pd_count=len(pd),
        max_depth=max(depths),
        final_z=str(z),
        positive_lifts=lifts,
        scope='Formal real recurrence, not one infinite integer orbit',
    )


def run():
    exhaustive = []
    for q in (3, 5):
        seen = set()
        for word in product((0, 1), repeat=12):
            p, e, d = prefix(word, q)
            c = F(e, p)
            need(decode(c, 12, q) == word, 'decode(c, 12, q) == word')
            seen.add(c)
        need(len(seen) == 2**12, 'len(seen) == 2 ** 12')
        exhaustive.append(dict(q=q, length=12, decoded=len(seen)))
    row3, fixture3 = joint_fixture(8**150 - 5, 3, 20000)
    row5, _ = joint_fixture(7, 5, 1200)
    small, fixture27 = joint_fixture(27, 3, 200)
    rr, ww, _ = fixture27
    kk = [sum(ww[:t]) - rr[t]['ell'] for t in range(len(rr))]
    code = lambda t: [
        (rr[t + s]['z'] // 3 ** rr[t + s]['ell'], kk[t + s] - kk[t]) for s in range(3)
    ]
    need(code(27) == code(46), 'code(27) == code(46)')
    original_words = [''.join(map(str, ww[t : t + 3])) for t in (27, 46)]
    need(original_words == ['110', '001'], "original_words == ['110', '001']")
    eps = F(1, 1000)
    minus = [(1 if s == 0 else 5) * int((F(404) - eps) / 2**s) for s in range(3)]
    plus = [(1 if s == 0 else 5) * int((F(404) + eps) / 2**s) for s in range(3)]
    jump = [b - a for a, b in zip(minus, plus)]
    need(jump == [1, 5, 5], 'jump == [1, 5, 5]')
    out = dict(
        carry_decoder=exhaustive,
        joint_fixtures=[row3, row5, small],
        quinary_nonverbatim_jump=jump,
        normalized_repeat_control=dict(
            starts=[27, 46], code=code(27), original_words=original_words
        ),
        variable_returns=variable_returns(fixture27),
        critical_formal_control=critical_formal_control(),
    )
    return out
