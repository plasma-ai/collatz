"""Exact recursive-block arithmetic and the complete finite coverage control."""

import json
from fractions import Fraction
from functools import cache
from math import gcd

A = (3**12, 607537, 2**17)
B = (3**10, 70025, 2**16)
K = 111031013
WORDS = {
    'A': ([2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1],
          [1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1], A),
    'B': ([2, 1, 2, 1, 3, 1, 1, 3, 4, 1],
          [1, 1, 1, 1, 2, 2, 1, 2, 1, 1], B),
}


def after(f, g):
    """Chronological composition: first f, then g, unreduced coefficients."""
    p, c, q = f
    s, b, r = g
    return s * p, s * c + q * b, r * q


def cross(f, g):
    p, c, q = f
    s, b, r = g
    return c * (r - s) - b * (q - p)


def core(value):
    value = abs(value)
    if value == 0:
        return 0
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def check_pairs(require):
    require(cross(A, B) == 2**5 * 3**2 * K == 31976931744, 'recursive initial cross-difference')
    require(gcd(K, 6) == 1, 'recursive constant coprime to six')
    require(3**5 < 2**8 and 3**12 > 2**19, 'recursive exponent bounds')
    require(3**10 > 2**3 * 5**5, 'recursive quadratic exponential comparison')
    require(5**240 > 720**2 * K**2 * 2**240 * 240**28, 'recursive quadratic tail base')
    require(5 * 240**28 > 2 * 241**28, 'recursive quadratic tail induction')
    require(3**142 > 720 * K * 142**14, 'recursive one-power tail base')
    require(3 * 142**14 > 143**14, 'recursive one-power tail induction')
    first = A
    for _ in range(13):
        require(cross(after(first, B), B) == B[0] * cross(first, B), 'recursive seed construction')
        first = after(first, B)
    require(core(cross(first, after(first, B))) == K, 'regrouped L2107 pair has fixed core')
    layer = [(first, B)]
    pairs = positive = both_contract = 0
    for depth in range(6):
        following = []
        for f, g in layer:
            p, c, q = f
            s, b, r = g
            kap = cross(f, g)
            require(core(kap) == K, 'recursive pair core invariant')
            both_contract += int(q > p and r > s)
            for k in range(1, 6):
                for ell in range(1, 6):
                    den = q**k * r**ell - p**k * s**ell
                    if den <= 0:
                        continue
                    positive += 1
                    ek = (p**k - q**k) // (p - q)
                    hl = (r**ell - s**ell) // (r - s)
                    num = s**ell * c * ek + q**k * b * hl
                    require((r - s) * num - b * den == s**ell * kap * ek,
                            'recursive G-centered closure identity')
                    require((q - p) * num - c * den == -q**k * kap * hl,
                            'recursive F-centered closure identity')
                    require(den > K * min(ek, hl), 'recursive finite strict separation')
                    require(num % den != 0, 'recursive finite fixed point is noninteger')
            fg, gf = after(f, g), after(g, f)
            transforms = [(f, fg, q), (f, gf, p), (fg, g, s), (gf, g, r)]
            for x, y, multiplier in transforms:
                require(cross(x, y) == multiplier * kap, 'recursive concatenation identity')
                if depth < 5:
                    following.append((x, y))
            pairs += 1
        layer = following
    require(pairs == 1365 and both_contract > 0 and positive > 0, 'recursive declared finite domain')
    for d in (1, 2, 3, 5, 10, 50):
        power = (1, 0, 1)
        for _ in range(d):
            power = after(power, B)
        geometric = (B[0]**d - B[2]**d) // (B[0] - B[2])
        require(cross(A, power) == cross(A, B) * geometric, 'power operation cross-difference factor')
        require(gcd(geometric, 6) == 1 and core(cross(A, power)) == K * geometric,
                'power operation changes the coprime-to-six core')
        if d in (2, 3):
            require(core(cross(A, power)) == {2: 13832798754605, 3: 1293687503337421493}[d],
                    'power operation retained constants')
    print(f'Recursive pairs: {pairs} pairs, {positive} positive power closures; two uniform tails and both centerings pass')


@cache
def generated(u, v, powers):
    """Complete reverse test; every recursive call decreases total length."""
    if (u, v) in (('A', 'B'), ('B', 'A')):
        return True
    if not u or not v:
        return False
    if not powers and abs(u.count('A') * v.count('B') - u.count('B') * v.count('A')) != 1:
        return False
    if len(u) > len(v):
        if u.startswith(v) and generated(u[len(v):], v, powers):
            return True
        if u.endswith(v) and generated(u[:-len(v)], v, powers):
            return True
    if len(v) > len(u):
        if v.startswith(u) and generated(u, v[len(u):], powers):
            return True
        if v.endswith(u) and generated(u, v[:-len(u)], powers):
            return True
    if powers:
        for length in range(1, len(u)):
            if len(u) % length == 0 and u == u[:length] * (len(u) // length):
                if generated(u[:length], v, True):
                    return True
        for length in range(1, len(v)):
            if len(v) % length == 0 and v == v[:length] * (len(v) // length):
                if generated(u, v[:length], True):
                    return True
    return False


def coverage(word, powers):
    """Enumerate every cyclic cut and every pair of nonempty power runs."""
    for cut in range(len(word)):
        rotated = word[cut:] + word[:cut]
        for length in range(1, len(word)):
            u = rotated[:length]
            for k in range(1, len(word) // length + 1):
                prefix = u * k
                if not rotated.startswith(prefix):
                    break
                tail = rotated[len(prefix):]
                if not tail:
                    continue
                for second in range(1, len(tail) + 1):
                    if len(tail) % second:
                        continue
                    v, ell = tail[:second], len(tail) // second
                    if tail == v * ell and generated(u, v, powers):
                        return cut, u, v, k, ell
    return None


def check_coverage(require, assets):
    data = json.loads((assets / 'recursive_pair_control.json').read_text())
    runs = data['B_runs']
    require(runs == [12, 14, 16], 'recursive coverage declared source word')
    word = ''.join('A' + 'B' * count for count in runs)
    f = (1, 0, 1)
    ee, ff, boundaries = [], [], []
    for i, label in enumerate(word):
        boundaries.append(len(ee))
        e, g, macro = WORDS[label]
        f = after(f, macro)
        ee.extend(e if i % 2 == 0 else g)
        ff.extend(g if i % 2 == 0 else e)
    p, c, q = f
    require(q > p and len(word) == 45, 'recursive coverage positive odd macro closure')
    y = Fraction(c, q - p)
    start = 8 * y + 1
    full = ee + ff
    half = len(ee)
    total = sum(full) // 2
    require((half, total) == (456, 723), 'recursive coverage half totals')
    values = []
    x = start
    for exponent in full:
        require(exponent > 0 and x > 0 and x.numerator % 2 and x.denominator % 2,
                'recursive coverage positive odd rational phase')
        values.append(x)
        x = (3 * x + 1) / 2**exponent
    require(x == start and values[half] == y, 'recursive coverage two physical halves close')
    require(all(full != full[:d] * (len(full) // d) for d in range(1, len(full)) if len(full) % d == 0),
            'recursive coverage source has primitive exponent word')
    doubled = full + full
    prefix = [0]
    for exponent in doubled:
        prefix.append(prefix[-1] + exponent)
    heights, seeds = [], []
    for i, x in enumerate(values):
        h = prefix[i + half] - prefix[i] - total
        other = values[(i + half) % len(full)]
        u = x - 2**h * other if h >= 0 else 2**(-h) * x - other
        heights.append(abs(h))
        require(u.denominator == 1 and u != 0, 'recursive coverage ordinary nonzero difference')
        require(u.numerator % 2 == int(h != 0), 'recursive coverage difference parity')
        if h * u > 0 and 0 < 3 * abs(u) < 2**abs(h) - 1:
            seeds.append(i)
    require(max(heights) == 3 and len(set(heights)) > 1, 'recursive coverage changing bounded height')
    require(seeds == boundaries + [i + half for i in boundaries], 'recursive coverage intrinsic seed boundaries')
    require(y.denominator.bit_length() == 721 and (16 * y + 1).denominator == y.denominator,
            'recursive coverage missing ordinary sum integrality')
    require(coverage(word, False) is None, 'recursive concatenation grammar rejects every cut')
    require(coverage(word, True) is None, 'recursive power grammar rejects every cut')
    control = ''.join('A' + 'B' * count for count in data['concatenation_positive_control'])
    require(coverage(control, False) is not None, 'recursive concatenation grammar positive control')
    power_control = ''.join('A' + 'B' * count for count in data['power_positive_control'])
    require(coverage(power_control, False) is None and coverage(power_control, True) is not None,
            'recursive power rule is exercised by its positive control')
    print('Recursive coverage: all 912 rational phases and every cut checked; concatenation and power grammars both fail on (12,14,16)')
