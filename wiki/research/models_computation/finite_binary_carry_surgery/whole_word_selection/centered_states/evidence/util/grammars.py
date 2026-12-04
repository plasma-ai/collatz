"""Symbolic phase certificates and complete native grammar fixtures."""
from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from math import gcd

from .checks import require
from .states import partners, transduce
from .words import affine_phases, canon, decode, num, peak_num, phases

B = '11111101010100'
C = '10110110001111'
H = '10'


def cap_certificate():
    require(
        len(B) == len(C) == 14 and B.count('1') == C.count('1') == 9,
        "len(B) == len(C) == 14 and B.count('1') == C.count('1') == 9",
    )
    d = (1 << 14) - 3**9
    require(num(C) == 4 * num(B) - 3 * d, 'num(C) == 4 * num(B) - 3 * d')
    source = affine_phases(B)
    target = affine_phases(C, F(4), F(-3))
    peak = source[6]
    require(peak == (F(729, 64), F(665, 64)), 'peak == (F(729, 64), F(665, 64))')
    for a, b in source:
        require(peak[0] >= a and peak[1] >= b, 'peak[0] >= a and peak[1] >= b')
    strict = []
    for i, (a, b) in enumerate(target):
        da, db = (peak[0] - a, peak[1] - b)
        require(da > 0 and da + db > 0, 'da > 0 and da + db > 0')
        strict.append(
            dict(prefix=i, slope=str(da), constant=str(db), at_one=str(da + db))
        )
    a, b = source[-1]
    da, db = (peak[0] - 6 * a, peak[1] - 6 * b + 4)
    require(da > 0 and da + db > 0, 'da > 0 and da + db > 0')
    print('source numerator', num(B), 'target numerator', num(C), 'Dblock', d)
    print('source peak', tuple(map(str, peak)), 'endpoint', tuple(map(str, source[-1])))
    print('target-prefix differences', json.dumps(strict))
    print('following-H difference', str(da), str(db), 'at one', str(da + db))
    return (strict, (da, db))


def closed_checks():
    seen = set()
    checked = 0
    for length in range(1, 7):
        for bits in product('01', repeat=length):
            if '1' not in bits:
                continue
            macro = canon(''.join(bits))
            if macro in seen:
                continue
            seen.add(macro)
            w = ''.join(B if b == '1' else H for b in macro)
            v = ''.join(C if b == '1' else H for b in macro)
            d = (1 << len(w)) - 3 ** w.count('1')
            if d <= 0:
                continue
            require(num(v) == 4 * num(w) - 3 * d, 'num(v) == 4 * num(w) - 3 * d')
            s = d // gcd(num(w), d)
            require(s == d // gcd(num(v), d), 's == d // gcd(num(v), d)')
            iw = [x * s for x in phases(w, F(num(w), d))[:-1]]
            iv = [x * s for x in phases(v, F(num(v), d))[:-1]]
            require(
                all(x.denominator == 1 and x > 0 for x in iw + iv),
                'all((x.denominator == 1 and x > 0 for x in iw + iv))',
            )
            require(
                all((int(x) % 2 == int(b) for x, b in zip(iw, w))),
                'all((int(x) % 2 == int(b) for x, b in zip(iw, w)))',
            )
            require(
                all((int(x) % 2 == int(b) for x, b in zip(iv, v))),
                'all((int(x) % 2 == int(b) for x, b in zip(iv, v)))',
            )
            require(max(iv) < max(iw), 'max(iv) < max(iw)')
            require(len(v) < 2 * v.count('1'), "len(v) < 2 * v.count('1')")
            checked += 1
            if macro == '01':
                print(
                    'native example',
                    json.dumps(
                        dict(
                            source=w,
                            target=v,
                            offset=s,
                            source_phases=list(map(str, iw)),
                            target_phases=list(map(str, iv)),
                            source_max=str(max(iw)),
                            target_max=str(max(iv)),
                        )
                    ),
                )
    require(
        checked == 18, 'complete positive B/H macro-necklace domain through six blocks'
    )
    print('closed native macro-necklaces through six blocks', checked)


U = '011111110011111101000'
V0 = '110110110010011110101'
V1 = '111111111011011010010'


def native(word):
    d = (1 << len(word)) - 3 ** word.count('1')
    require(d > 0, 'd > 0')
    s = d // gcd(num(word), d)
    fixed = F(num(word), d)
    orbit = phases(word, fixed)
    require(orbit[-1] == fixed, 'complete native witness closure')
    values = [s * z for z in orbit[:-1]]
    require(
        all(z.denominator == 1 and z > 0 for z in values),
        'all((z.denominator == 1 and z > 0 for z in values))',
    )
    values = list(map(int, values))
    require(
        all((z % 2 == int(bit) for z, bit in zip(values, word))),
        'all((z % 2 == int(bit) for z, bit in zip(values, word)))',
    )
    return (s, values)


def formal_caps():
    require(partners(U) == (V0, V1), 'partners(U) == (V0, V1)')
    require(
        (num(U), num(V0), num(V1)) == (11180018, 9746719, 15479915),
        '(num(U), num(V0), num(V1)) == (11180018, 9746719, 15479915)',
    )
    e = num(U) + 3**14 - 2**21
    require(e == 13865835, 'e == 13865835')
    require(
        num(V0) + 3**13 - 2**21 == F(2, 3) * e,
        'num(V0) + 3 ** 13 - 2 ** 21 == F(2, 3) * e',
    )
    require(num(V1) + 3**15 - 2**21 == 2 * e, 'num(V1) + 3 ** 15 - 2 ** 21 == 2 * e')
    require(F(3**14, 2**21) > 1, 'F(3 ** 14, 2 ** 21) > 1')
    for start, expected, finish in [(F(2), V0, F(2, 3)), (F(2, 3), V1, F(2))]:
        target, states = transduce(U, start, 1 - start)
        require(
            target == expected and states[-1] == (finish, 1 - finish),
            'target == expected and states[-1] == (finish, 1 - finish)',
        )
    for j in (0, 1):
        a = U + H * j + U
        v = V1 + H * j + V0
        p, k = (len(a), a.count('1'))
        d = (1 << p) - 3**k
        require(
            d < 0 and len(v) == p and (v.count('1') == k),
            "d < 0 and len(v) == p and (v.count('1') == k)",
        )
        require(3 * num(v) == 2 * num(a) + d, '3 * num(v) == 2 * num(a) + d')
        target, states = transduce(a, F(2, 3), F(1, 3))
        require(
            target == v and states[-1] == (F(2, 3), F(1, 3)),
            'target == v and states[-1] == (F(2, 3), F(1, 3))',
        )
        src = affine_phases(a)
        tar = affine_phases(v, F(2, 3), F(1, 3))
        peak_index = len(U) + 2 * j + 16
        pa, pb = src[peak_index]
        require(
            all((pa >= c and pb >= f for c, f in src)),
            'all((pa >= c and pb >= f for c, f in src))',
        )
        diffs = [(pa - c, pb - f) for c, f in tar]
        require(
            all((c > 0 and f > 0 for c, f in diffs)),
            'all((c > 0 and f > 0 for c, f in diffs))',
        )
        print(
            'SYMBOLIC_CAP',
            json.dumps(
                dict(
                    j=j,
                    source=a,
                    target=v,
                    peak_index=peak_index,
                    peak=[str(pa), str(pb)],
                    min_slope=str(min((c for c, f in diffs))),
                    min_constant=str(min((f for c, f in diffs))),
                    prefix_count=len(diffs),
                )
            ),
        )


def native_grammar():
    checked = 0
    seen = set()
    for blocks in range(1, 4):
        for specs in product(list(product((0, 1), range(5, 9))), repeat=blocks):
            w = ''.join((U + H * j + U + H * h for j, h in specs))
            v = ''.join((V1 + H * j + V0 + H * h for j, h in specs))
            if canon(w) in seen:
                continue
            seen.add(canon(w))
            d = (1 << len(w)) - 3 ** w.count('1')
            if d <= 0:
                continue
            s, x = native(w)
            t, y = native(v)
            require(
                s == t and 3 * num(v) == 2 * num(w) + d,
                's == t and 3 * num(v) == 2 * num(w) + d',
            )
            require(3 * y[0] == 2 * x[0] + s, '3 * y[0] == 2 * x[0] + s')
            require(min(x) > s and min(y) > s, 'min(x) > s and min(y) > s')
            require(max(y) < max(x), 'max(y) < max(x)')
            require(len(w) < 2 * w.count('1'), "len(w) < 2 * w.count('1')")
            checked += 1
            if specs == ((0, 6),):
                print(
                    'GRAMMAR_WITNESS',
                    json.dumps(
                        dict(
                            offset=s,
                            source_start=x[0],
                            target_start=y[0],
                            source_max=max(x),
                            target_max=max(y),
                            source_period=len(w),
                            D=d,
                            S=num(w),
                            target_S=num(v),
                        )
                    ),
                )
    require(checked == 207, 'complete paired-grammar native example domain')
    print('NATIVE_GRAMMAR_CASES', checked)


def all_one_period_candidates(w):
    s, xs = native(w)
    maximum = max(xs)
    p, k = (len(w), w.count('1'))
    d = (1 << p) - 3**k
    successes = []
    checked = 0
    largest_m = 0
    for cut, x in enumerate(xs):
        require(x != s, 'x != s')
        r = w[cut:] + w[:cut]
        difference = abs(x - s)
        valuation = (difference & -difference).bit_length() - 1
        for m in range(1, valuation + 1):
            power = 1 << m
            y = s + (x - s) // power
            if not 0 < y < maximum:
                continue
            n = num(r) + (power - 1) * d
            if n % power:
                continue
            v = decode(n // power, p, k)
            checked += 1
            largest_m = max(largest_m, m)
            if v is not None and peak_num(v) * s < maximum * d:
                successes.append((cut, m, 'G', v))
        m = 1
        while True:
            power = 1 << m
            y = s + power * (x - s)
            if not 0 < y < maximum:
                break
            v = decode(power * num(r) - (power - 1) * d, p, k)
            checked += 1
            largest_m = max(largest_m, m)
            if v is not None and peak_num(v) * s < maximum * d:
                successes.append((cut, m, 'K', v))
            m += 1
    return (successes, checked, largest_m)


def winding_witness():
    w = '0110011111101000'
    v = '11010000111100011111011011010010'
    q, a = (1 << len(w), 3 ** w.count('1'))
    d = q - a
    require(d == 45853 and num(w) == 89806, 'd == 45853 and num(w) == 89806')
    require(
        len(v) == 2 * len(w) and v.count('1') == 2 * w.count('1'),
        "len(v) == 2 * len(w) and v.count('1') == 2 * w.count('1')",
    )
    require(
        num(v) == (q + a) * (2 * num(w) - d), 'num(v) == (q + a) * (2 * num(w) - d)'
    )
    s, x = native(w)
    t, y = native(v)
    require(
        s == t == 45853 and y[0] == 2 * x[0] - s == 133759,
        's == t == 45853 and y[0] == 2 * x[0] - s == 133759',
    )
    require(
        max(x) == 927362 and max(y) == 839090, 'max(x) == 927362 and max(y) == 839090'
    )
    require(
        len(set(x)) == len(w) and len(set(y)) == len(v),
        'len(set(x)) == len(w) and len(set(y)) == len(v)',
    )
    require(max(y) < max(x), 'max(y) < max(x)')
    one, checked, largest_m = all_one_period_candidates(w)
    print(
        'WINDING_WITNESS',
        json.dumps(
            dict(
                source=w,
                target=v,
                offset=s,
                source_phases=x,
                target_phases=y,
                D=d,
                S=num(w),
                target_D=q * q - a * a,
                target_S=num(v),
                factor=q + a,
                one_period_candidates=checked,
                max_scale_exponent=largest_m,
                one_period_descents=one,
            )
        ),
    )


def pinned_certificates():
    # Pin the proof's coefficients as well as positivity, so wrong constants
    # in a public statement cannot hide behind a weaker successful check.
    source = affine_phases(B)
    target = affine_phases(C, F(4), F(-3))
    peak = source[6]
    differences = [(peak[0] - a, peak[1] - b) for a, b in target]
    require(
        all(a > 0 and b > 0 for a, b in differences),
        'B: both coefficients strictly positive',
    )
    require(
        min(a for a, b in differences) == F(243, 64), 'B: minimum slope coefficient'
    )
    a, b = source[-1]
    require(
        (peak[0] - 6 * a, peak[1] - 6 * b + 4) == (F(34263, 8192), F(49815, 8192)),
        'free H certificate',
    )
    for j, expected in [
        (0, (F(3167547260859, 137438953472), F(8220553206075, 68719476736))),
        (1, (F(5044591558449, 549755813888), F(25641701739441, 274877906944))),
    ]:
        a = U + H * j + U
        v = V1 + H * j + V0
        peak = affine_phases(a)[37 + 2 * j]
        differences = [
            (peak[0] - c, peak[1] - d) for c, d in affine_phases(v, F(2, 3), F(1, 3))
        ]
        require(
            (min(c for c, d in differences), min(d for c, d in differences))
            == expected,
            ('two-state coefficient table', j),
        )
    s, x = native(B + H)
    t, y = native(C + H)
    require(
        (s, t, x[0], y[0], max(x), max(y))
        == (6487, 6487, 84457, 318367, 1029422, 636734),
        'B/H witness and inverse failure',
    )
    w = U + U + H * 6
    v = V1 + V0 + H * 6
    s, x = native(w)
    t, y = native(v)
    require((s, t) == (267443361963083,) * 2, 'paired grammar primitive offset')
    require(
        (x[0], y[0], max(x), max(y))
        == (
            14176562532090986,
            9540189475381685,
            836280317417986798,
            477561079933226206,
        ),
        'paired grammar witness',
    )
    w = U + H * 2 + U + H * 4
    v = V1 + H * 2 + V0 + H * 4
    s, x = native(w)
    t, y = native(v)
    require((s, t) == (267443361963083,) * 2, 'placement primitive offset')
    require(
        (x[0], y[0], max(x), max(y))
        == (
            17474094324548714,
            11738544003686837,
            582743917922106094,
            584521748470550878,
        ),
        'j=2 ordinary placement counterexample',
    )
    require(
        max(y) > max(x)
        and 3 * num(v) == 2 * num(w) + (2 ** len(w) - 3 ** w.count('1')),
        'placement fails cap but preserves full numerator',
    )
    successes, count, maxm = all_one_period_candidates('0110011111101000')
    require(
        (successes, count, maxm) == ([], 49, 5), 'complete one-period dyadic exclusion'
    )
    w = '0110011111101000'
    v, states = transduce(w * 2, F(2), F(-1))
    require(v == '11010000111100011111011011010010', 'literal winding output')
    require(
        states[16] == (F(2, 3), F(1, 3)) and states[32] == (F(2), F(-1)),
        'two-traversal state closure',
    )
    require(
        (v[:16].count('1'), v[16:].count('1')) == (8, 10),
        'intermediate odd-count change',
    )
