"""Exact two-pump exclusion boxes and bounded cousin scans. L328 is an external premise of the written reduction."""
from util.arithmetic import require
from fractions import Fraction as F
from math import log

def data(w, multiplier=3, sign=1):
    a, b, d = (1, 0, 1)
    for e in map(int, w):
        a *= multiplier ** e
        b = multiplier ** e * b + sign * e * d
        d *= 2
    return (a, b, d)

def power(st, k):
    a, b, d = st
    ak, dk = (a ** k, d ** k)
    require(a != d, 'a != d')
    return (ak, b * ((dk - ak) // (d - a)), dk)

def compose(u, v):
    a, b, d = u
    aa, bb, dd = v
    return (aa * a, aa * b + bb * d, dd * d)

def test(x, word, multiplier, sign):
    require(x > 0 and x % 2 == 0, 'x > 0 and x % 2 == 0')
    y = x - sign
    require(y > 0, 'y > 0')
    start = y
    for e in map(int, word):
        require(y % 2 == e, 'y % 2 == e')
        y = (multiplier ** e * y + sign * e) // 2
        require(y > 0, 'y > 0')
    require(y == x // 2 - sign, 'y == x // 2 - sign')
    return (start, y)

def full_depth(z):
    ans = 0
    for h in range(13 * (z + 1).bit_length() + 1):
        v = z + 1
        depth = (v & -v).bit_length() - 1
        ans = max(ans, 3 * depth - 2 * h)
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    return ans

def scan(multiplier, sign, cap):
    vword = '110'
    wword = '10' if multiplier == 3 else '100'
    v = data(vword, multiplier, sign)
    w = data(wword, multiplier, sign)
    require(v[0] > v[2] and w[0] < w[2], 'v[0] > v[2] and w[0] < w[2]')
    wcache = {}
    hits = []
    tried = 0
    largest_rational = None
    for p in range(1, cap + 1):
        vp = power(v, p)
        if sign == 1:
            q = max(1, int((p * log(F(v[0], v[2])) + log(2)) / log(F(w[2], w[0]))))

            def total(qq):
                if qq not in wcache:
                    wcache[qq] = power(w, qq)
                return compose(vp, wcache[qq])
            while q > 1:
                a, b, d = total(q - 1)
                if 2 * a >= d:
                    break
                q -= 1
            while True:
                a, b, d = total(q)
                if 2 * a < d:
                    break
                q += 1
        else:
            q = 1
        while True:
            if q not in wcache:
                wcache[q] = power(w, q)
            a, b, d = compose(vp, wcache[q])
            denominator = d - 2 * a
            if sign == -1 and denominator > 0:
                break
            require(denominator != 0, 'denominator != 0')
            x = F(2 * sign * (d - a) + 2 * b, denominator)
            tried += 1
            if x > 0 and (largest_rational is None or x > largest_rational[0]):
                largest_rational = (x, p, q)
            if x.denominator == 1 and x > 0:
                xx = int(x)
                start, end = test(xx, vword * p + wword * q, multiplier, sign)
                item = {'p': p, 'q': q, 'x': xx, 'y': start, 'output_end': end, 'output_clock': 3 * p + len(wword) * q}
                if multiplier == 3 and sign == 1:
                    item.update(D_start=full_depth(start), D_end=full_depth(end))
                hits.append(item)
            if sign == 1:
                if multiplier == 3:
                    require(x > 4, 'x > 4')
                    if x < 8:
                        break
                elif x < 3:
                    require(x > F(8, 3), 'x > F(8, 3)')
                    break
            q += 1
    return {'multiplier': multiplier, 'sign': sign, 'p_cap': cap, 'V': vword, 'W': wword, 'rational_candidates': tried, 'integer_hits': hits, 'largest_positive_rational': {'x': str(largest_rational[0]), 'p': largest_rational[1], 'q': largest_rational[2]}}

def reverse_scan(cap):
    """W**q V**p: exact source divisibility terminates the q scan."""
    hits = []
    candidates = 0
    for p in range(1, cap + 1):
        mu = F(9, 8) ** p
        q = max(1, int((p * log(F(9, 8)) + log(2)) / log(F(4, 3))))
        while q > 1 and 2 * mu * F(3, 4) ** (q - 1) < 1:
            q -= 1
        while 2 * mu * F(3, 4) ** q >= 1:
            q += 1
        while True:
            nu = F(3, 4) ** q
            x = 2 + (12 * mu - 10) / (1 - 2 * mu * nu)
            candidates += 1
            if x - 2 < 4 ** q:
                break
            if x.denominator == 1:
                xx = int(x)
                start, end = test(xx, '10' * q + '110' * p, 3, 1)
                hits.append({'p': p, 'q': q, 'x': xx, 'y': start, 'output_end': end, 'output_clock': 3 * p + 2 * q, 'D_start': full_depth(start), 'D_end': full_depth(end)})
            q += 1
    return {'order': 'W^q V^p', 'p_cap': cap, 'rational_candidates': candidates, 'integer_hits': hits}

def zero_certificate():
    """Finite arithmetic certificate for L9338; the logarithmic reduction is in its proof."""
    require(2**79 < 3**50 and 3**5 < 2**8, 'strict elementary log2(3) window')
    require(8 ** 1000 > 23040 ** 10 * 300 ** 133, '8 ** 1000 > 23040 ** 10 * 300 ** 133')
    require(3 ** 1000 > 8640 ** 10 * 700 ** 133, '3 ** 1000 > 8640 ** 10 * 700 ** 133')
    require(101 ** 14 < 2 * 100 ** 14, '101 ** 14 < 2 * 100 ** 14')
    boxes = []
    for reverse, pstop, qstop in ((False, 99, 56), (True, 299, 99)):
        checked = 0
        for p in range(1, pstop + 1):
            vp = power(data('110'), p)
            for q in range(1, qstop + 1):
                wq = power(data('10'), q)
                a, b, d = compose(wq, vp) if reverse else compose(vp, wq)
                denominator = d - 2 * a
                require(denominator != 0, 'denominator != 0')
                numerator = 2 * d - 2 * a + 2 * b
                if numerator % denominator == 0:
                    x = numerator // denominator
                    require(x < 2 or x % 2 == 1, 'x < 2 or x % 2 == 1')
                checked += 1
        boxes.append({'order': 'W^q V^p' if reverse else 'V^p W^q', 'p_max': pstop, 'q_max': qstop, 'checked': checked, 'positive_even_integer_candidates': 0})
    return {'external_premise': 'L328, including its published-source rider', 'exact_threshold_checks': True, 'monotonicity_check': '101^14 < 2*100^14', 'boxes': boxes, 'claim': 'No positive ordinary reset of either two-pump form, p,q>=1'}
