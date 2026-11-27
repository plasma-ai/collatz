"""Exact finite evidence for coupled excursions and their scoped claims.

The universal return lemmas are proved in their prose arguments. This module
checks the retained controls, exceptional forms, and compact counterexample.
All obligations remain active under optimized Python.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path

from tools import Checker

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
CHECKER = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Record each obligation and stop at the first failed premise."""
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def v2(n: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    require(n != 0, 'valuation input is nonzero')
    n = abs(n)
    return (n & -n).bit_length() - 1


def rho(word, forcing=None, multiplier=3):
    """Return the unrolled numerator, allowing a specified forcing list."""
    if forcing is None:
        forcing = [1] * len(word)
    require(len(word) == len(forcing), 'forcing length')
    out = total = 0
    for exponent, value in zip(word, forcing, strict=True):
        out = multiplier * out + value * 2**total
        total += exponent
    return out


def rot(word, i):
    i %= len(word)
    return word[i:] + word[:i]


def cyc(word, forcing=1):
    den = 2 ** sum(word) - 3 ** len(word)
    return [F(forcing * rho(rot(word, i)), den) for i in range(len(word))]


def anti(word, signs):
    start = F(-rho(word, signs), 2 ** sum(word) + 3 ** len(word))
    values = [start]
    for exponent, sign in zip(word, signs, strict=True):
        values.append((3 * values[-1] + sign) / 2**exponent)
    require(values[-1] == -start, 'antiperiodic boundary')
    return values[:-1]


def coupled(word, forcing=1):
    k, total = len(word), sum(word)
    require(k % 2 == total % 2 == 0, 'even source totals')
    t, a = k // 2, total // 2
    den, other = 2**a - 3**t, 2**a + 3**t
    x = cyc(word, forcing)
    twice = word + word
    h = [sum(twice[i:i + t]) - a for i in range(k)]
    heights, negative = [abs(v) for v in h], [min(v, 0) for v in h]
    al = [word[i] + negative[(i + 1) % k] - negative[i] for i in range(k)]
    be = [al[i] + heights[(i + 1) % k] - heights[i] for i in range(k)]
    require(min(al + be) >= 1, 'positive normalized words')
    require(al[t:] == al[:t] and be[t:] == be[:t], 'normalized half periods')
    require(sum(al[:t]) == sum(be[:t]) == a, 'normalized half totals')
    signs = [(v > 0) - (v < 0) for v in h]
    for i in range(t):
        if h[i] == 0:
            signs[i], signs[i + t] = 1, -1
    sums = [2**(-negative[i]) * (x[i] + F(2)**h[i] * x[(i + t) % k]) for i in range(k)]
    differences = [2**(-negative[i]) * (x[i] - F(2)**h[i] * x[(i + t) % k]) for i in range(k)]
    za, zb = cyc(al[:t], forcing), cyc(be[:t], forcing)
    ya = anti(al[:t], [forcing * s for s in signs[:t]])
    yb = anti(be[:t], [forcing * s for s in signs[:t]])
    for i in range(t):
        require(sums[i] == za[i] + 2**heights[i] * zb[i], 'sum decomposition')
        require(differences[i] == ya[i] - 2**heights[i] * yb[i], 'difference decomposition')
        require(sums[i + t] == sums[i] and differences[i + t] == -differences[i], 'coupled closure')
    for i in range(k):
        j = (i + 1) % k
        require(2**al[i] * sums[j] == 3 * sums[i] + forcing * (1 + 2**heights[i]), 'sum recurrence')
        require(2**al[i] * differences[j] == 3 * differences[i] - forcing * signs[i] * (2**heights[i] - 1), 'difference recurrence')
        require(den % sums[i].denominator == 0 and other % differences[i].denominator == 0, 'two conductors')
    require(gcd(den, other) == 1, 'coprime conductors')
    return dict(t=t, a=a, D=den, M=other, x=x, h=h, H=heights,
                alpha=al[:t], beta=be[:t], S=sums, U=differences)


def fixtures():
    return json.loads((ASSETS / 'control_words.json').read_text())


def pump():
    data = json.loads((ASSETS / 'zero_pump_witness.json').read_text())
    hs = data['prefix_h'] + data['cycle_h'] * data['count'] + data['suffix_h']
    al = data['prefix_a'] + data['cycle_a'] * data['count'] + data['suffix_a']
    return data, hs, al


def path_data(r, s, hs, al):
    """Validate the difference path and return its affine light-value map."""
    require(len(hs) == len(al) + 1 and min(hs) >= 0, 'path shape and heights')
    require(hs[0] > 0 and hs[-1] > 0, 'positive endpoint heights')
    require(r > 0 and s > 0 and r % 2 and s % 2, 'positive odd outputs')
    u = r
    values = [u]
    for height, next_height, exponent in zip(hs, hs[1:], al, strict=False):
        require(exponent >= 1 and exponent + next_height - height >= 1, 'positive alpha and beta')
        numerator = 3 * u - (2**height - 1)
        require(numerator % 2**exponent == 0, 'difference division integral')
        u = numerator // 2**exponent
        require(u % 2 == int(next_height > 0), 'difference parity at next height')
        values.append(u)
    require(u == -s and al[-1] > hs[-2], 'final difference and reversal')
    n, total = len(al), sum(al)
    gain = F(3**n, 2**(total + hs[-1] - hs[0]))
    eta = F(3**n * r + rho(al), 2**(total + hs[-1]))
    return gain, eta, values


def lift(r, s, hs, al, *, second=False):
    """Construct a full inverse lift, then check both actual integer orbits."""
    gain, eta, _ = path_data(r, s, hs, al)
    n = len(al)
    ee = al[:-1] + [al[-1] + hs[-1]]
    ff = [al[i] + hs[i + 1] - hs[i] for i in range(n)]
    ff[-1] -= hs[-1]
    require(min(ee + ff) > 0, 'physical exponents positive')
    total_f = sum(ff)
    modulus = 2**(total_f + hs[-1] + 1)
    b = ((2**total_f * (s + 2**hs[-1]) - rho(ff)) * pow(3**n, -1, modulus)) % modulus
    require(0 < b < modulus and b % 2, 'least positive odd lift')
    b3 = b if b >= 3 else b + modulus
    starts = [b3, b3 + modulus] if second else [b]
    ends = []
    for start in starts:
        x, y = 2**hs[0] * start + r, start
        for e, f in zip(ee, ff, strict=True):
            require(v2(3 * x + 1) == e and v2(3 * y + 1) == f, 'both exact source valuations')
            x, y = (3 * x + 1) // 2**e, (3 * y + 1) // 2**f
            require(x > 0 and y > 0 and x % 2 and y % 2, 'positive odd lift throughout')
        require(y - 2**hs[-1] * x == s, 'full final inverse lift')
        require(x == gain * start + eta, 'affine endpoint equals actual source')
        ends.append(x)
    return b, b3, modulus, gain, eta, ends


def compositions(length, total):
    for cuts in combinations(range(1, total), length - 1):
        boundaries = (0, *cuts, total)
        yield [boundaries[i + 1] - boundaries[i] for i in range(length)]


def decode(numerator, length, total):
    """Invert rho from its successive forced binary valuations."""
    current, word = numerator, []
    for remaining in range(length, 1, -1):
        value = current - 3**(remaining - 1)
        if value <= 0:
            return None
        exponent = v2(value)
        if exponent < 1:
            return None
        word.append(exponent)
        current = value // 2**exponent
    last = total - sum(word)
    if current != 1 or last < 1:
        return None
    word.append(last)
    require(rho(word) == numerator and sum(word) == total, 'decoded word reproduces input')
    return word


def check_decomposition():
    expected = {
        'W1016': (6487, 1), 'W915': (2617, 1),
        'W2337': (43295774645, 1), 'L1081': (1, 499),
    }
    for name, word in fixtures()['words'].items():
        c = coupled(word)
        if name in expected:
            require((c['S'][0].denominator, c['U'][0].denominator) == expected[name], 'control coordinate denominators')
        if name in ('W1016', 'W915', 'W2337', 'L1081'):
            require(min(c['x']) > 1, 'rational control exceeds ordinary lower bound')
        print(name, 'half totals', (c['t'], c['a']), 'den(S,U)',
              (c['S'][0].denominator, c['U'][0].denominator))
    for word in fixtures()['forcing_59']:
        c = coupled(word, 59)
        require(all(x.denominator == 1 and x > 0 for x in c['x']), 'forcing-59 integer source')
        require(max(c['H']) <= 2, 'forcing-59 small heights')
    require(all(rho(v) % 13 for v in compositions(5, 8)), 'counterfeit has no integral half target')
    require(all(rho(v) % 5 for v in compositions(3, 5)), 'forcing-59 half cell has no literal integral target')
    print('L2100: both decompositions, all rational and forcing-59 controls replayed')


def check_defects():
    count = 0
    for word in fixtures()['words'].values():
        c = coupled(word)
        t = c['t']
        for i in range(t):
            for n in range(1, t + 1):
                al = [c['alpha'][(i + j) % t] for j in range(n)]
                be = [c['beta'][(i + j) % t] for j in range(n)]
                hs = [c['H'][(i + j) % t] for j in range(n + 1)]
                forcing = rho(al, [1 + 2**h for h in hs[:-1]])
                require(forcing == rho(al) + 2**hs[0] * rho(be), 'complete block forcing')
                start, end = c['S'][i], c['S'][(i + n) % t]
                out = (3**n * start / (1 + 2**hs[0]) + rho(al)) / 2**sum(al)
                delta = F(3**n, 2**sum(al)) * start * (F(1, 1 + 2**hs[0]) - F(1, 1 + 2**hs[-1]))
                delta += (rho(al) - forcing / F(1 + 2**hs[-1])) / 2**sum(al)
                require(out - end / (1 + 2**hs[-1]) == delta, 'full nonreturning defect')
                if hs[0] == hs[-1]:
                    expected = F(2**hs[0] * (rho(al) - rho(be)), (1 + 2**hs[0]) * 2**sum(al))
                    require(delta == expected, 'returning source-independent defect')
                count += 1
    al, be, target = [1, 2, 1, 1], [2, 1, 1, 1], [1, 1, 1, 2]
    require(rho(al) + 8 * rho(be) == 909 == 17 * rho(target) + (32 - 81) * 4, 'nonzero-offset block equation')
    require(sorted(rho(v) for v in compositions(4, 5)) == [65, 73, 85, 103], 'unchanged numerator 101 absent')
    x, y, h, d, offset = 8027, 1001, 3, 0, F(4)
    zs, ds, cs = [], [d], [offset]
    for i in range(5):
        sums = x + 2**h * y
        z = (F(2)**d * sums - offset) / 17
        zs.append(z)
        if i == 4:
            break
        require(v2(3 * x + 1) == al[i] and v2(3 * y + 1) == be[i], 'offset source valuations')
        require(z.denominator == 1 and v2(3 * z.numerator + 1) == target[i], 'offset target valuations')
        offset = (3 * offset + F(2)**d * (1 + 2**h) - 17) / 2**target[i]
        d += al[i] - target[i]
        x, y = (3 * x + 1) // 2**al[i], (3 * y + 1) // 2**be[i]
        h += be[i] - al[i]
        ds.append(d)
        cs.append(offset)
    require(zs == [943, 1415, 2123, 3185, 2389], 'offset changed integer values')
    require(ds == [0, 0, 1, 1, 0] and cs == [4, 2, 3, 5, 4], 'closed local coefficients')
    fillers = 0
    for n in range(6):
        for filler in product(range(1, 5), repeat=n):
            for last in range(4, 9):
                value = F(4)
                for e in (*filler, last):
                    value = (3 * value - 8) / 2**e
                    require(value < 4, 'unchanged complement cannot restore offset')
                fillers += 1
    require(fillers == 6825, 'declared complement domain')
    print('L2101:', count, 'complete blocks and 6825 complement tests; nonzero offset replayed')


def check_floor():
    count = low = changing = 0
    for h0 in range(3, 8):
        for r in range(1, (2**h0 - 1) // 3 + 1, 2):
            states = [(r, h0, [], [h0])]
            for n in range(1, 6):
                next_states = []
                for u, h, al, hs in states:
                    numerator = 3 * u - (2**h - 1)
                    if numerator == 0:
                        continue
                    exponent = v2(numerator)
                    following = numerator // 2**exponent
                    for hn in range(3, 8):
                        if exponent + hn - h < 1:
                            continue
                        word, heights = al + [exponent], hs + [hn]
                        floor = min(2**v - 1 for v in hs)
                        s = -following
                        if exponent > h and s > 0 and r + 2 * s < floor:
                            beta = [word[j] + heights[j + 1] - heights[j] for j in range(n)]
                            total, num = sum(word), rho(word)
                            gain = F(3**n, 2**total)
                            weighted = rho(word, [2**v - 1 for v in hs])
                            require(weighted == 3**n * r + 2**total * s, 'weighted forcing difference equation')
                            require(weighted == 2**h0 * rho(beta) - num, 'weighted forcing beta identity')
                            require(gain < F(1, 2), 'floor return gain below half')
                            threshold = (gain * r + F(num, 2**total)) / (1 - gain)
                            require(threshold < 2**h0, 'floor weighted potential threshold')
                            count += 1
                            low += num < 3**n
                            changing += len(set(heights)) > 1
                        if n < 5 and abs(following) < 100000:
                            next_states.append((following, hn, word, heights))
                states = next_states
    require((count, low, changing) == (315, 15, 314), 'declared floor-return census')
    print('L2102: 315 qualifying paths, 15 exceptional prefixes, 314 changing-height paths')


POSITIVE_EXAMPLES = [
    (1, 1, [3, 2, 2, 1, 1, 3], [2, 1, 2, 1, 4]),
    (25, 3, [7, 6, 6, 4, 4], [2, 1, 3, 5]),
    (39, 19, [7, 7, 7, 6, 6, 5, 4, 4, 1, 1, 6], [1, 1, 2, 1, 2, 2, 1, 4, 2, 2]),
]


def check_cone():
    outside = second = 0
    for h in range(2, 13):
        for z in range(1, 2**h, 2):
            x = F(2**(h + 1) - z)
            if x <= 3 * z + 2**h - 1:
                continue
            outside += 1
            a = v2(3 * z + 2**h - 1)
            require(a < h, 'first exceptional state cannot reverse')
            for hp in range(max(1, h - a + 1), 14):
                zp, xp = (3 * z + 2**h - 1) // 2**a, (3 * x + 1) / 2**a
                if xp <= 3 * zp + 2**hp - 1:
                    continue
                second += 1
                k, q = h - a, (3 * z - 1) // 2**a
                require(hp == k + 1 and q > 0 and q % 2 and 4 * q < 2**k + 1, 'second exceptional form')
                require((zp, xp) == (2**k + q, 6 * 2**k - q), 'second exceptional exact values')
                b = v2(3 * zp + 2**hp - 1)
                require(b == v2(3 * q - 1) and b < k, 'second exceptional state cannot reverse')
                for hpp in range(max(1, hp - b + 1), 14):
                    zpp, xpp = (3 * zp + 2**hp - 1) // 2**b, (3 * xp + 1) / 2**b
                    require(xpp <= 3 * zpp + 2**hpp - 1, 'cone entered after second exception')
    require((outside, second) == (1024, 346), 'declared exceptional-form census')
    for example, reference, endpoints in zip(POSITIVE_EXAMPLES,
            [F(163, 512), F(49, 128), F(39337, 65536)],
            [(223, 53), (319, 101), (2559, 1153)], strict=True):
        r, s, hs, al = example
        gain, eta, us = path_data(*example)
        require(0 < 3 * r < 2**hs[0] - 1 and 0 < 3 * s < 2**hs[-1] - 1, 'small endpoints')
        require(gain + eta == reference < 1, 'cone reference endpoint')
        require(reference <= F(3 * s, 2**hs[-1]) + F(1, 2**(al[-1] + hs[-1])), 'cone terminal bound')
        x, entered = F(2**hs[0] + r), None
        for i, a in enumerate(al):
            if us[i] < 0 and x <= -3 * us[i] + 2**hs[i] - 1 and entered is None:
                entered = i
            x = (3 * x + 1) / 2**a
        require(entered is not None and entered <= 3, 'cone entered before reversal')
        b, _, _, _, _, ends = lift(*example)
        require((b, ends[0]) == endpoints, 'displayed least integer lift')
    print('L2103: 1024 exceptional starts, 346 second exceptions, three exact integer returns')


def check_pump():
    data, hs, al = pump()
    r, s = data['r'], data['s']
    gain, eta, us = path_data(r, s, hs, al)
    require((len(al), sum(al), hs[0], hs[-1], r, s) == (325, 507, 3, 13, 1, 2727), 'compact pump totals')
    require(0 < 3 * r < 2**hs[0] - 1 and 0 < 3 * s < 2**hs[-1] - 1, 'pump small endpoints')
    first, width = len(data['prefix_a']), len(data['cycle_a'])
    for j in range(data['count'] + 1):
        index = first + j * width
        require((us[index], hs[index]) == (-46, 0), 'exact repeated difference state')
    word = data['cycle_a']
    den = 2**sum(word) - 3**len(word)
    require((len(word), sum(word), den, rho(word)) == (17, 27, 5077565, 866006063), 'pump affine block')
    require(F(rho(word), den) > 3 * 46, 'pump fixed point outside zero cone')
    x = F(2**hs[0] + r)
    for exponent in al:
        x = (3 * x + 1) / 2**exponent
    x /= 2**hs[-1]
    require(0 < gain < 1 and gain + eta == x > 1, 'reference-at-one bound refuted')
    threshold = eta / (1 - gain)
    require(1 < threshold < 3, 'reference-at-three repair survives witness')
    b, _, _, _, _, ends = lift(r, s, hs, al)
    require(b.bit_length() == 518 and ends[0] < b, 'pump ordinary integer lift decreases')
    print('L2104: exact 325-step counterexample; reference > 1, threshold in (1,3), integer lift decreases')


def check_residue():
    data, hs, al = pump()
    examples = [POSITIVE_EXAMPLES[0],
                (1, 9, [3, 2, 2, 1, 1, 0, 0, 5], [2, 1, 2, 1, 2, 1, 1]),
                (data['r'], data['s'], hs, al)]
    for example, bits in zip(examples, [8, 13, 518], strict=True):
        b, b3, modulus, gain, eta, ends = lift(*example, second=True)
        require(b.bit_length() == bits, 'declared least representative size')
        require(0 < gain < 1 and b3 > eta / (1 - gain), 'least admissible integer exceeds threshold')
        require(ends[0] < b3 and ends[1] < b3 + modulus, 'least and next integer lifts descend')
    print('L2105: least and next full inverse lifts checked for 5-, 7-, and 325-step returns')


def check_controls():
    for multiplier, forcing, start, expected_word in [
        (3, -1, 5, [1, 2]), (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (3, 1, -1, [1]), (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]), (5, 1, 17, [1, 3, 3]),
    ]:
        x, values, word = start, [], []
        while not values or x != start:
            require(x not in values and len(values) < 100, 'control primitive cycle closes')
            values.append(x)
            numerator = multiplier * x + forcing
            exponent = v2(numerator)
            word.append(exponent)
            x = numerator // 2**exponent
        require(word == expected_word, 'control exact exponent word')
        require(len(word) % 2 or sum(word) % 2, 'control lacks primitive even-even totals')
        doubled = word + word
        require(all(sum((doubled + doubled)[i:i + len(word)]) == sum(word) for i in range(len(doubled))), 'doubling produces zero height')
        if multiplier == 3:
            require(2**sum(word) - 3**len(word) < 0, 'sign control negative conductor')
        print('Sign/multiplier control', multiplier, forcing, start, word, values)
    al, be, target = [1, 2, 1, 1], [2, 1, 1, 1], [1, 1, 1, 2]
    for multiplier in (3, 5):
        residual = rho(al, multiplier=multiplier) + 8 * rho(be, multiplier=multiplier)
        residual -= 17 * rho(target, multiplier=multiplier) + 4 * (32 - multiplier**4)
        require(residual == 4 * (multiplier - 3) * (multiplier**3 + multiplier**2 + 3 * multiplier + 10), 'multiplier-dependent offset residual')
        require(residual == (0 if multiplier == 3 else 1400), 'multiplier-five block control')
    x, y, h = 229, 31, 3
    rows = [(x, y, h)]
    for ex, ey in [(4, 1), (1, 1), (2, 1)]:
        require((v2(3 * x + 1), v2(3 * y + 1)) == (ex, ey), 'zero-growth exact valuations')
        x, y, h = (3 * x + 1) // 2**ex, (3 * y + 1) // 2**ey, h + ey - ex
        rows.append((x, y, h))
    require(rows == [(229, 31, 3), (43, 47, 0), (65, 71, 0), (49, 107, -1)], 'zero-growth integer witness')
    require(all(x % 3 and y % 3 for x, y, _ in rows), 'zero-growth entries prime to three')
    require(rows[1][1] < rows[-1][0], 'local zero value rises from 47 to 49')
    x, y, h, hs, us = 329, 41, 3, [], []
    for _ in range(9):
        hs.append(h)
        us.append(2**max(-h, 0) * x - 2**max(h, 0) * y)
        ex, ey = v2(3 * x + 1), v2(3 * y + 1)
        x, y, h = (3 * x + 1) // 2**ex, (3 * y + 1) // 2**ey, h + ey - ex
    require(hs == [3, 3, 3, 3, 1, 0, -1, 0, -1] and us == [1, -1, -5, -11, -5, -4, -3, -2, -3], 'local 329,41 boundary control')
    for name in ('W1016', 'W915', 'W2337'):
        c = coupled(fixtures()['words'][name])
        k, t = len(c['x']), c['t']
        for i in range(t):
            if c['H'][i] or c['H'][(i - 1) % k] == 0:
                continue
            length = 1
            while c['H'][(i + length) % k] == 0:
                length += 1
            al = [c['alpha'][(i + j) % t] for j in range(length)]
            total, end = sum(al), (i + length) % k
            require(c['U'][i].denominator == 1, 'zero control ordinary difference')
            u0 = c['U'][i].numerator
            require(total == v2(u0), 'zero passage consumes binary valuation')
            require(c['U'][end] == 3**length * (u0 // 2**total), 'zero passage odd-part law')
            require(2**total * c['S'][end] == 3**length * c['S'][i] + 2 * rho(al), 'zero passage sum law')
    print('Controls: both signs, multiplier five, local zero growth, 329/41, and rational zero passages')


def check_zero_offset_selection():
    """Finite divisor search, never a claim about nonzero affine offsets."""
    from sympy import divisors

    for name, word in fixtures()['words'].items():
        c, found = coupled(word), []
        for i in range(c['t']):
            num = c['D'] * c['S'][i]
            require(num.denominator == 1, 'integral sum numerator at every cut')
            for divisor in divisors(num.numerator):
                if num.numerator // divisor < 3**c['t'] - 2**c['t']:
                    continue
                target = decode(int(num.numerator // divisor), c['t'], c['a'])
                if target is not None:
                    found.append((i, int(divisor), target))
        if name == 'L1077':
            require(len(found) == 9 and all(n == 9 and gcd(n, c['D']) == 1 for _, n, _ in found), 'successful padded family nine exact folds')
        else:
            require(not found, 'specified rational control has no zero-offset divisor fold')
        print('Zero-offset selection', name, 'number of cuts', len(found))


def check_integer_returns():
    """Finite first test of the open reference-at-three repair."""
    tested = small = zero_small = prime_to_three = 0
    largest = F(0)
    for h0 in range(3, 11):
        for r in range(1, min(64, (2**h0 - 1) // 3 + 1), 2):
            if 3 * r >= 2**h0 - 1:
                continue
            for y0 in range(3, 2002, 2):
                tested += 1
                x, y, h = 2**h0 * y0 + r, y0, h0
                ee, saw_zero = [], False
                for _ in range(100):
                    ex, ey = v2(3 * x + 1), v2(3 * y + 1)
                    x, y, h = (3 * x + 1) // 2**ex, (3 * y + 1) // 2**ey, h + ey - ex
                    ee.append(ex)
                    saw_zero |= h == 0
                    if min(x, y) == 1:
                        break
                    if h < 0:
                        s = y - 2**(-h) * x
                        if 0 < 3 * s < 2**(-h) - 1:
                            small += 1
                            zero_small += saw_zero
                            prime_to_three += y0 % 3 != 0 and (2**h0 * y0 + r) % 3 != 0
                            gain = F(3**len(ee), 2**(sum(ee) - h0))
                            eta = F(3**len(ee) * r + rho(ee), 2**sum(ee))
                            require(gain * y0 + eta == x, 'finite integer return affine identity')
                            require(3 * gain + eta < 3 and x < y0, 'finite reference-at-three and actual descent')
                            largest = max(largest, F(x, y0))
                        break
    require((tested, small, zero_small, prime_to_three) == (135000, 3600, 792, 1576), 'declared actual-integer test domain')
    require(largest == F(349, 871), 'largest finite actual return ratio')
    print('Open repair first test: 135000 starts, 3600 small returns, 792 through zero, max ratio 349/871')


def check_repeated_pump():
    """Certify the reference-at-three formula for the whole repetition family."""
    data, _, _ = pump()
    prefix, block, suffix = (data[key] for key in ('prefix_a', 'cycle_a', 'suffix_a'))
    q = F(3**len(block), 2**sum(block))
    fixed = F(rho(block), 2**sum(block) - 3**len(block))
    start = F(3**len(prefix) * (3 * 2**3 + 1) + rho(prefix), 2**sum(prefix))
    last_gain = F(3**len(suffix), 2**(sum(suffix) + 13))
    last_offset = F(rho(suffix), 2**(sum(suffix) + 13))
    limit, first = last_gain * fixed + last_offset, last_gain * start + last_offset
    require(limit == F(214688960442408409, 174463804946513920), 'repeated pump exact limit')
    require(first == F(17469840698385866428839635, 9671406556917033397649408), 'repeated pump zero-repeat endpoint')
    require(0 < q < 1 and 1 < limit < first < 3, 'all repetition endpoints below three by geometric formula')
    initial_gain = None
    for count, bits in zip((0, 1, 16, 64, 128), (85, 112, 518, 1812, 3538), strict=True):
        hs = data['prefix_h'] + data['cycle_h'] * count + data['suffix_h']
        al = prefix + block * count + suffix
        gain, eta, _ = path_data(data['r'], data['s'], hs, al)
        if initial_gain is None:
            initial_gain = gain
        require(0 < gain == initial_gain * q**count < 1, 'repetition gain formula')
        require(3 * gain + eta == limit + (first - limit) * q**count, 'repetition endpoint formula')
        b, b3, modulus, _, _, ends = lift(data['r'], data['s'], hs, al, second=True)
        require(b.bit_length() == bits and b3 > eta / (1 - gain), 'repetition ordinary residue threshold')
        require(ends[0] < b3 and ends[1] < b3 + modulus, 'repetition least and next integer lifts descend')
    print('Repeated zero pump: all repetition counts pass reference-at-three; five full inverse lifts checked')


def inspect_integer_cone(hs, al, r, start):
    """Reconstruct the physical pair and check the rounded cone at each edge."""
    n = len(al)
    u, differences = r, [r]
    for h, hn, exponent in zip(hs, hs[1:], al, strict=False):
        numerator = 3 * u - (2**h - 1)
        require(numerator % 2**exponent == 0, 'integer-cone difference division')
        u = numerator // 2**exponent
        require(u < 0 and u % 2 == int(hn > 0), 'integer-cone signed parity')
        differences.append(u)
    require(0 < 3 * r < 2**hs[0] - 1 and 0 < -3 * u < 2**hs[-1] - 1, 'integer-cone small endpoints')
    require(start > 0 and start % 2, 'integer-cone positive odd lift')
    ee = al[:-1] + [al[-1] + hs[-1]]
    ff = [a + hn - h for h, hn, a in zip(hs, hs[1:], al, strict=False)]
    ff[-1] -= hs[-1]
    require(min(ee + ff) >= 1, 'integer-cone positive physical letters')
    x, y = 2**hs[0] * start + r, start
    normalized, reference = [x], [F(2**hs[0] + r)]
    for j, (e, f, a) in enumerate(zip(ee, ff, al, strict=True)):
        require(v2(3 * x + 1) == e and v2(3 * y + 1) == f, 'integer-cone exact physical valuations')
        x, y = (3 * x + 1) // 2**e, (3 * y + 1) // 2**f
        normalized.append(x * (2**hs[-1] if j == n - 1 else 1))
        reference.append((3 * reference[-1] + 1) / 2**a)
    require(y == 2**hs[-1] * x - u, 'integer-cone final inverse lift')
    require(all(2**a * normalized[j + 1] == 3 * normalized[j] + 1
                for j, a in enumerate(al)), 'integer-cone scaled physical recurrence')
    require(all(F(v, start) <= ref for v, ref in zip(normalized, reference, strict=True)), 'reference dominates actual normalized X')
    entries = [j for j in range(1, n) if reference[j] <= -3 * differences[j] + 2**hs[j] - 1]
    require(bool(entries), 'integer-cone entry before final reversal')
    entry = entries[0]
    require(entry <= 3 and min(hs[:entry + 1]) > 0, 'integer-cone entry before zero')
    for j in range(entry, n):
        require(normalized[j] <= start * (-3 * differences[j] + 2**hs[j] - 1), 'integer-cone weak bound')
        residual = normalized[j + 1] + 3 * start * differences[j + 1]
        require(2**al[j] * residual <= 1 and residual <= 0, 'integer residual rounds down')
    require(normalized[-1] <= -3 * start * u and x < start, 'integer-cone terminal descent')
    return 0 in hs, entry


def check_integer_rounding():
    """Finite actual paths and long pump lifts, including the rational guard."""
    data, hs, al = pump()
    for count in (0, 1, 2, 16, 64, 128):
        hh = data['prefix_h'] + data['cycle_h'] * count + data['suffix_h']
        aa = data['prefix_a'] + data['cycle_a'] * count + data['suffix_a']
        b, _, modulus, _, _, _ = lift(data['r'], data['s'], hh, aa)
        for start in (b, b + modulus):
            inspect_integer_cone(hh, aa, data['r'], start)
    counts = {}
    for h0 in range(3, 10):
        for r in range(1, (2**h0 - 2) // 3 + 1, 2):
            for start in range(1, 258, 2):
                x, y, h = 2**h0 * start + r, start, h0
                hh, aa = [h], []
                for _ in range(80):
                    e, f = v2(3 * x + 1), v2(3 * y + 1)
                    xn, yn, hn = (3 * x + 1) // 2**e, (3 * y + 1) // 2**f, h + f - e
                    if hn < 0:
                        s = yn - 2**(-hn) * xn
                        if 0 < 3 * s < 2**(-hn) - 1:
                            hh.append(-hn)
                            aa.append(e + hn)
                            key = inspect_integer_cone(hh, aa, r, start)
                            counts[key] = counts.get(key, 0) + 1
                        break
                    hh.append(hn)
                    aa.append(e)
                    x, y, h = xn, yn, hn
    require(counts == {(False, 1): 277, (False, 2): 168, (False, 3): 32,
                       (True, 1): 127, (True, 2): 37}, 'declared rounded-cone scan')
    u, ref = data['r'], F(2**hs[0] + data['r'])
    first_failure = None
    for j, (h, hn, a) in enumerate(zip(hs, hs[1:], al, strict=False)):
        inside = ref <= -3 * u + 2**h - 1
        u = (3 * u - (2**h - 1)) // 2**a
        ref = (3 * ref + 1) / 2**a
        if inside and ref > -3 * u + 2**hn - 1:
            require(hn == 0 and 0 < ref + 3 * u <= F(1, 2**a), 'rational residual defeats rounding')
            if first_failure is None:
                first_failure = j
    require(first_failure == 298, 'retained first rational cone loss')
    print('Integer zero cone: 641 actual returns, 164 through zero, twelve pump lifts; rational rounding guard fails as expected')


def check_seed_counterexample():
    """A consecutive-seed integer interval with an earlier height reversal."""
    expected = [(10225, 639, 4, 1), (7669, 959, 3, -3),
                (719, 1439, -1, -1), (1079, 2159, -1, -1),
                (1619, 3239, -1, -1), (2429, 4859, -1, -1),
                (911, 7289, -3, -1)]
    x, y, h, _ = expected[0]
    actual = []
    for _ in expected:
        u = x - 2**h * y if h >= 0 else 2**(-h) * x - y
        actual.append((x, y, h, u))
        e, f = v2(3 * x + 1), v2(3 * y + 1)
        x, y, h = (3 * x + 1) // 2**e, (3 * y + 1) // 2**f, h + f - e
    require(actual == expected, 'seed-counterexample literal states')
    seeds = [i for i, (_, _, h, u) in enumerate(actual)
             if h * u > 0 and 0 < 3 * abs(u) < 2**abs(h) - 1]
    require(seeds == [0, 6] and actual[-1][0] > actual[0][1], 'consecutive seed light value increases')
    require(any(row[2] < 0 for row in actual[1:-1]), 'counterexample fails nonnegative-interior guard')


def check_two_run_macros():
    """Exact arithmetic below the published-source-qualified L328 input."""
    p, q, r, s = 3**12, 2**17, 2**16, 3**10
    d, e, ca, cb = p - q, r - s, 607537, 70025
    constant = e * ca + d * cb
    require((d, e, constant) == (400369, 6487, 31976931744), 'two-run constants')
    macros = [([2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1],
               [1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1], p, q, ca, 703),
              ([2, 1, 2, 1, 3, 1, 1, 3, 4, 1],
               [1, 1, 1, 1, 2, 2, 1, 2, 1, 1], s, r, cb, 31)]
    for ee, ff, num, den, offset, start in macros:
        n = len(ee)
        require(F(8 * 3**n, 2**sum(ee)) == F(num, den), 'macro affine slope')
        require(F(3**n + rho(ee), 2**sum(ee)) == F(offset, den), 'macro affine offset')
        require(F(3**n, 2**sum(ff)) == F(8 * num, den), 'macro swapped slope')
        require(F(rho(ff), 2**sum(ff)) == F(8 * offset, den) + 1, 'macro swapped offset')
        x, y, h = 8 * start + 1, start, 3
        seed_indices = []
        xc, xd, yc, yd = F(8), F(1), F(1), F(0)
        for i in range(n + 1):
            u = x - 2**h * y if h >= 0 else 2**(-h) * x - y
            uc = xc - 2**h * yc if h >= 0 else 2**(-h) * xc - yc
            ud = xd - 2**h * yd if h >= 0 else 2**(-h) * xd - yd
            require(uc == 0 and ud == u and ud.denominator == 1, 'macro difference independent of light and integral')
            require(abs(h) <= 3, 'macro absolute height bound')
            if h * u > 0 and 0 < 3 * abs(u) < 2**abs(h) - 1:
                seed_indices.append(i)
            if i == n:
                break
            ex, ey = ee[i], ff[i]
            require(v2(3 * x + 1) == ex and v2(3 * y + 1) == ey, 'literal macro ordinary example')
            xc, xd, yc, yd = 3 * xc / 2**ex, (3 * xd + 1) / 2**ex, 3 * yc / 2**ey, (3 * yd + 1) / 2**ey
            x, y, h = (3 * x + 1) // 2**ex, (3 * y + 1) // 2**ey, h + ey - ex
        require(seed_indices == [0, n] and h == -3 and y == 8 * x + 1, 'macro first-next seed boundary')
    require(3**12 > 2**19, 'two-run elementary slope lower bound')
    require(d * 3**130 > 720 * constant * 143**14, 'two-run uniform tail base')
    require(3**10 > 2**14, 'two-run uniform tail induction ratio')
    for k in range(1, 65):
        for ell in range(1, 16 * k + 1):
            u, v = 17 * k + 16 * ell, 12 * k + 10 * ell
            conductor = 2**u - 3**v
            if conductor <= 0:
                continue
            geometric = (p**k - q**k) // d
            require(d * geometric == p**k - q**k, 'two-run integer quotient')
            require(ell > 12 * k and v < 11 * ell, 'two-run size implication')
            require(conductor > constant * geometric, 'two-run finite conductor comparison')
    for k, ell in ((1, 14), (2, 27), (3, 42), (1, 13), (7, 94)):
        slope, offset = F(1), F(0)
        for num, den, add, count in ((p, q, ca, k), (s, r, cb, ell)):
            for _ in range(count):
                slope, offset = num * slope / den, (num * offset + add) / den
        fixed = offset / (1 - slope)
        conductor = q**k * r**ell - p**k * s**ell
        require(conductor * (e * fixed - cb) == s**ell * constant * ((p**k - q**k) // d), 'two-run exact fixed-point identity')
        require(fixed.denominator > 1, 'retained macro fixed points nonintegral')
    def composite_offset(length):
        return ca * s**length + q * cb * ((r**length - s**length) // e)

    pp, qq, rr, ss = 3**142, 2**225, 2**241, 3**152
    cc, bb = composite_offset(13), composite_offset(14)
    dd, ee = pp - qq, rr - ss
    new_constant = ee * cc + dd * bb
    require(dd > 0 and ee > 0 and 3**53 > 2**84, 'regrouped slope signs and floor')
    require(dd * 3**304 > 10**27 * 720 * new_constant * 778**14, 'regrouped uniform tail base and stated margin')
    require(3**152 > 2**14, 'regrouped uniform tail induction')
    base_den, base_num = qq * rr - pp * ss, ss * cc + qq * bb
    require(base_den.bit_length() == 460 and gcd(base_den, base_num) == 1, 'regrouped one-point finite base')
    for k in range(1, 41):
        for ell in range(1, 2 * k + 1):
            conductor = qq**k * rr**ell - pp**k * ss**ell
            if conductor <= 0:
                continue
            require(5 * ell > 3 * k, 'regrouped slope implication')
            if ell >= 2:
                require(conductor > new_constant * ((pp**k - qq**k) // dd), 'regrouped finite conductor comparison')
            else:
                require(k == 1, 'regrouped only finite exception')
    print('Two grouped macro families: literal maps, both uniform tails, finite bases and conductor scans pass; L328 remains an external premise')


def check_interleaved_macros():
    """First tests of the full numerator with separated expanding runs."""
    cases = [([13, 14], 460, 261), ([13, 14, 15], 721, 503),
             ([13, 14] * 4 + [15], 2119, 1902)]
    constant = 31976931744
    for runs, dbits, rbits in cases:
        labels = [label for length in runs for label in ['A'] + ['B'] * length]
        u = v = numerator = 0
        slope, offset = F(1), F(0)
        for label in labels:
            b, a, c = (12, 17, 607537) if label == 'A' else (10, 16, 70025)
            numerator = 3**b * numerator + (2**u if label == 'A' else 0)
            u, v = u + a, v + b
            slope, offset = 3**b * slope / 2**a, (3**b * offset + c) / 2**a
        conductor = 2**u - 3**v
        require(conductor > 0, 'interleaved positive conductor')
        fixed = offset / (1 - slope)
        require(conductor * (6487 * fixed - 70025) == constant * numerator, 'interleaved full closure identity')
        tail = 3**(10 * runs[-1])
        require(numerator % tail == 0, 'interleaved terminal power cancellation')
        reduced = numerator // tail
        require((conductor.bit_length(), (constant * reduced).bit_length()) == (dbits, rbits), 'interleaved declared numerator sizes')
        require(conductor > constant * reduced, 'interleaved finite size separation')
        if runs == [13, 14]:
            require(reduced == 531441 * 59049**13 + 131072 * 65536**13, 'separated-A exact replacement numerator')
            require(reduced != 531441 + 131072, 'grouped geometric quotient does not extend')


def unit_transfers(word):
    """All positive words obtained by one unit transfer, with donor and receiver."""
    for i, exponent in enumerate(word):
        if exponent < 2:
            continue
        for j in range(len(word)):
            if j != i:
                target = list(word)
                target[i] -= 1
                target[j] += 1
                yield tuple(target), i, j


def check_letter_moves():
    """Exact near-miss and subgroup controls, without a subgroup-to-word inference."""
    expected = {'W1016': (3994, 28, 226), 'W915': (12006, 25, 181),
                'W2337': (11248617090, 221, 11375), 'L1081': (3, 5, 15),
                'L1077': (50494, 31, 276)}
    full_counts = {'W1016': 5005, 'W915': 3003, 'L1081': 35, 'L1077': 19448}
    for name, word in fixtures()['words'].items():
        data = coupled(word)
        t, a, den = data['t'], data['a'], data['D']
        seed_rows = []
        for cut, h in enumerate(data['h']):
            if h < 0:
                continue
            base = tuple(word[(cut + t + j) % (2 * t)] + (h if j == t - 1 else 0) for j in range(t))
            numerator = rho(base)
            require(numerator == den * data['x'][(cut + t) % (2 * t)] + 2**(a - h) * data['U'][cut], 'half-window exact near miss')
            prefix = [sum(base[:i]) for i in range(t)]
            group = den
            level1 = {base}
            for target, i, j in unit_transfers(base):
                low, high = sorted((i, j))
                subtotal = sum(3**(t - 1 - k) * 2**prefix[k] for k in range(low + 1, high + 1))
                predicted = -subtotal // 2 if i < j else subtotal
                difference = rho(target) - numerator
                require(difference == predicted, 'positive transfer exact numerator change')
                group = gcd(group, difference)
                level1.add(target)
            require(group == 1, 'transfer additive subgroup is full')
            level2 = set(level1)
            for target in level1:
                level2.update(other for other, _, _ in unit_transfers(target))
            require(all(rho(target) % den for target in level2), 'no integral target in two-transfer control')
            if h > 0 and 0 < 3 * data['U'][cut] < 2**h - 1:
                seed_rows.append((numerator % den, len(level1), len(level2)))
        require(seed_rows == [expected[name]], 'declared seed transfer counts')
        if name in full_counts:
            total = 0
            for target in compositions(t, a):
                total += 1
                require(rho(target) % den != 0, 'complete small target cell nonintegral')
            require(total == full_counts[name], 'declared complete target-cell count')
    print('Letter transfers: full additive subgroups at every checked cut, no literal zero residue within two transfers; four complete small cells checked')


def logarithm_series(inverse, terms):
    """Certified interval for log((1+z)/(1-z)), z=1/inverse."""
    z = F(1, inverse)
    low = 2 * sum((z**(2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * z**(2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return low, low + tail


def check_bounded_run_barrier():
    """Check the compressed counterword by exact log intervals, not expansion."""
    data = json.loads((ASSETS / 'bounded_run_counterword.json').read_text())
    k, ell, terms = int(data['k']), int(data['ell']), data['log_series_terms']
    require(k > 0 and ell > 0 and ell % 2 and terms == 180, 'compressed counterword domain')
    require((14 * k + 15 * ell) % 2 == 1, 'compressed source swaps physical paths')
    l2, u2 = logarithm_series(3, terms)
    l15, u15 = logarithm_series(5, terms)
    ulo, uhi = -83 * u2 + 142 * l15, -83 * l2 + 142 * u15
    vlo, vhi = 89 * l2 - 152 * u15, 89 * u2 - 152 * l15
    require(0 < ulo < uhi and 0 < vlo < vhi, 'compressed expanding and contracting logarithm signs')
    slope, offset = F(3**12, 2**17), F(607537, 2**17)
    for _ in range(14):
        slope, offset = 3**10 * slope / 2**16, (3**10 * offset + 70025) / 2**16
    require(0 < slope == F(3**152, 2**241) < 1, 'compressed contracting slope')
    b = offset / (1 - slope)
    target = F(3**140 + 70025, 6487)
    low, high = ell * vlo - k * uhi, ell * vhi - k * ulo
    require(0 < low < high < b / (2 * target), 'compressed positive small logarithmic defect')
    require(ell * vlo > u2, 'compressed contracting power below one half')
    lower = b / (2 * high)
    require(lower > target and 6487 * lower - 70025 > 3**140, 'all macro cuts defeat size dominance')
    require(lower.numerator // lower.denominator == 1226229765716664919548869815687069544082172769079999524902679014, 'compressed retained lower floor')
    # The two finite macro tables establish all difference/height/seed data;
    # the huge repetition counts enter only the certified scalar inequalities.
    check_two_run_macros()
    print('Compressed bounded-run counterword: exact log intervals and every-cut size obstruction pass; no ordinary S-integrality is asserted')


def run_checks(selected=None):
    """Run selected claim checks, or the complete declared research battery."""
    global CHECKER
    CHECKER = Checker(quiet=True)
    checks = {
        'L2100': check_decomposition, 'L2101': check_defects,
        'L2102': check_floor, 'L2103': check_cone,
        'L2104': check_pump, 'L2105': check_residue,
        'L2106': check_integer_rounding,
        'L2107': check_two_run_macros,
        'L2108': check_bounded_run_barrier,
        'L2109': lambda: run_path(str(Path(__file__).with_name('regrouping.py')))['check_pairs'](require),
        'L2110': lambda: run_path(str(Path(__file__).with_name('regrouping.py')))['check_coverage'](require, ASSETS),
    }
    try:
        for key in selected if selected is not None else checks:
            checks[key]()
        if selected is None:
            check_controls()
            check_zero_offset_selection()
            check_repeated_pump()
            check_integer_returns()
            check_seed_counterexample()
            check_interleaved_macros()
            check_letter_moves()
    except ValueError as error:
        print('Stopped at:', error)
    return CHECKER.finish()
