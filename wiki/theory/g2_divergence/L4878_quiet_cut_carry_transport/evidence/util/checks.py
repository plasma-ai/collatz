"""Exact phase conjugations and native maps; no ineffective constant is computed."""

import runpy
from fractions import Fraction
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
LIB = runpy.run_path(str(AREA / 'L4874_half_source_normalized_price/evidence/util/checks.py'))
require, step, v2 = LIB['require'], LIB['step'], LIB['v2']


def native(v, C, J):
    """Follow to a lock or the next zero beyond the J allowed zeros."""
    initial = v
    zeros = ones = elapsed = 0
    phases = []
    if v == 0:
        return dict(initial=0, lock=0, phases=[], zeros=0, ones=0)
    while True:
        j = v2(v)
        old = v
        v = 3**j*(v//2**j)
        elapsed += j
        ones += j
        phases.append(dict(k=zeros, j=j, before=old, after=v))
        if zeros == J:
            return dict(initial=initial, lock=None, phases=phases,
                        zeros=zeros, ones=ones, maximum_length=elapsed)
        require(v % 2 == 1, 'next native letter is an interruption')
        v = (v+C)//2
        zeros += 1
        elapsed += 1
        if v == 0:
            return dict(initial=initial, lock=elapsed, phases=phases,
                        zeros=zeros, ones=ones)


def verify_conjugation(row, C, J):
    V = row['initial']
    B = C*(2**J-1)+1
    if V >= 2:
        sign, shift = 1, 1
        z = V-1
    elif V < -B:
        sign, shift = -1, B
        z = -V-B
    else:
        return 'central'
    require(z > 0 and row['lock'] is None, 'positive fixed-phase original')
    for phase in row['phases']:
        k, j = phase['k'], phase['j']
        offset = C*(2**k-1)
        if sign == 1:
            transformed_before = 2**k*phase['before']-offset-1
            transformed_after = 2**k*phase['after']-offset-1
            center = 1+offset
        else:
            transformed_before = 2**k*(-phase['before'])+offset-B
            transformed_after = 2**k*(-phase['after'])+offset-B
            center = B-offset
        require(center > 0 and transformed_before == z and z > 0,
                'fixed positive center and whole transformed prefix')
        expected = Fraction(3, 2)**j*(z+center)-center
        require(expected.denominator == 1 and expected == transformed_after,
                'integer fixed-phase affine identity')
        z = transformed_after
    return 'positive' if sign == 1 else 'negative'



def phase_conjugations():
    domain = []
    expected = [(1849, 0), (1867, 4), (2099, 7), (4990, 11)]
    for K in range(4):
        C, J = 3**K, 2*K
        B = C*(2**J-1)+1
        counts = dict(positive=0, negative=0, central=0, locks=0)
        maximum_lock_delay = 0
        values = set(range(-B, B+1))
        values.update(range(-12000, 12001, 13))
        for V in sorted(values):
            row = native(V, C, J)
            counts[verify_conjugation(row, C, J)] += 1
            if row['lock'] is not None:
                counts['locks'] += 1
                require(-C*(2**J-1) <= V <= 0, 'bounded original of a lock')
                maximum_lock_delay = max(maximum_lock_delay, row['lock'])
        require((len(values), maximum_lock_delay) == expected[K],
                'complete central set and specified outer samples')
        domain.append(dict(K=K, tested=len(values), L_K=maximum_lock_delay,
                           counts=counts))
    return domain


def actual_scaled_updates():
    sources = [27, 23547, 111, 167, 5535, 269082880852794390897586022395]
    sources += [LIB['original'](LIB['feedback'](length))
                for length in (64, 128, 256, 512, 1024)]
    total = odd_steps = 0
    for n in sources:
        states, tail = LIB['complete_pair'](n, cap=20000)
        require(len(states)-tail == 2, 'certified full ordinary pair tail')
        K = max(abs(a) for _, _, a in states)
        C = 3**K
        G = (C*C+C)//2
        for t, (x, y, a) in enumerate(states):
            q, p = 3**max(-a, 0), 3**max(a, 0)
            c = q*(x+1)-p*(y+1)
            require(C*c % q == 0, 'integer scaled carry')
            V = C*c//q
            xx, yy, aa = states[t+1] if t+1 < len(states) else states[tail]
            qq, pp = 3**max(-aa, 0), 3**max(aa, 0)
            cc = qq*(xx+1)-pp*(yy+1)
            VV = C*cc//qq
            f, e = x % 2, y % 2
            expected = Fraction(3**f*V, 2) + Fraction(C, 2)*(1-f-Fraction(pp, qq)*(1-e))
            require(expected == VV, 'all-sign general scaled recurrence')
            require(abs(VV) <= Fraction(3, 2)*abs(V)+G, 'uniform forcing bound')
            if e:
                require(V % 2 == 1-f, 'native parity from actual original')
                native_next = (V+C)//2 if V % 2 else 3*V//2
                require(VV == native_next, 'native recurrence during output ones')
                odd_steps += 1
            total += 1
    require((len(sources), total, odd_steps) == (11, 14983, 8059),
            'complete actual source domain')
    return dict(sources=len(sources), states=total, output_odd_steps=odd_steps)


def signed_controls():
    require(3**33 < 2**53, 'ternary discount certificate')
    require(5**33 > 2**53, 'quinary failure of the same discount')
    require([(v+1)//2 if v % 2 else 3*v//2 for v in (-9, -4, -6)]
            == [-4, -6, -9], 'signed native shadow cycle')
    require([step(x, 3, -1) for x in (10, 5, 7)] == [5, 7, 10],
            'positive 3x-1 cycle')
    for n, t, expected in ((2815, 17, (5710, 17131, -1, 1)),
                           (111, 29, (122, 377, -1, -9))):
        states, _ = LIB['complete_pair'](n, cap=20000)
        x, y, a = states[t]
        c = 3**max(-a, 0)*(x+1)-3**max(a, 0)*(y+1)
        require((x, y, a, c) == expected, 'actual sign-control endpoints')
        require(min([n]+[xx for xx, _, _ in states[:t+1]]) == n,
                'complete original floor for the sign control')
    return dict(ternary=True, quinary=False, signed_floor_sources=[2815, 111])
