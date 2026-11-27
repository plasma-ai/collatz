"""Exact paired return words, rational controls, finite ordinary lifts, and a forced-bit formal prefix."""
from util.arithmetic import require
from fractions import Fraction as F
A = '01'
AO = '10'
B = '1111111111101000000011'
BO = '0111111111100011101000'
ENTRANCE = '01000000011'
INITIAL_ONES = 16

def affine(w, q=3, c=1):
    a, b = (F(1), F(0))
    for e in map(int, w):
        a, b = (q ** e * a / 2, (q ** e * b + c * e) / 2)
    return (a, b)

def row(st, w, q=3, c=1):
    a, b = st
    out = ''
    states = [st]
    for e in map(int, w):
        delta = (e + b.numerator) % 2
        a = F(q) ** (delta - e) * a
        b = (q ** delta * b + c * delta - c * a * e) / 2
        require(b.denominator % 2, 'b.denominator % 2')
        out += str(delta)
        states.append((a, b))
    return ((a, b), out, states)

def cycle(z, w, q=3, c=1):
    vals = []
    for e in map(int, w):
        require(z.denominator % 2 and z.numerator % 2 == e, 'z.denominator % 2 and z.numerator % 2 == e')
        vals.append(z)
        z = (q ** e * z + c * e) / 2
    require(z == vals[0], 'z == vals[0]')
    return vals

def depth(z):
    a = z + 1
    return (a & -a).bit_length() - 1

def full_depth(z):
    ans = 0
    for h in range(13 * (z + 1).bit_length() + 1):
        ans = max(ans, 3 * depth(z) - 2 * h)
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    return ans

def finite_residue(word):
    r, z, p, t = (0, 0, 1, 0)
    for e in map(int, word):
        bit = (e - z) % 2
        r += bit * (1 << t)
        z += bit * p
        z = (3 ** e * z + e) // 2
        p *= 3 ** e
        t += 1
    return (r, z)

def orbit(n, steps):
    vals = []
    z = n
    for _ in range(steps):
        vals.append(z)
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    vals.append(z)
    return vals

def exact_witnesses():
    root = (F(1, 3), F(-2, 3))
    st, eo, es = row(root, ENTRANCE)
    require(st == (F(1), F(-1)), 'st == (F(1), F(-1))')
    all_states = set(es)
    for iw, ow in ((A, AO), (B, BO)):
        nxt, out, states = row(st, iw)
        require(nxt == st and out == ow, 'nxt == st and out == ow')
        aa, bb = affine(iw)
        ao, bo = affine(ow)
        require(aa == ao and bo - bb == aa - 1, 'aa == ao and bo - bb == aa - 1')
        all_states.update(states)
    lam, b = affine(B)
    x = b / (1 - lam)
    y = x - 1
    xs = cycle(x, B)
    ys = cycle(y, BO)
    require(not set(xs) & set(ys), 'not set(xs) & set(ys)')
    ae, be = affine(ENTRANCE)
    x1 = (x - be) / ae
    n = (2 * x1 - 1) / 3
    m = (n - 1) / 2
    require(n.denominator % 2 and n.numerator % 2 == 1, 'n.denominator % 2 and n.numerator % 2 == 1')
    prefix = '1' * INITIAL_ONES + ENTRANCE + B
    nn, xx = finite_residue(prefix)
    mm = (nn - 1) // 2
    xv = orbit(nn, len(prefix))
    yv = orbit(mm, len(prefix) - 1)
    require(''.join((str(v % 2) for v in xv[:-1])) == prefix, "''.join((str(v % 2) for v in xv[:-1])) == prefix")
    require(''.join((str(v % 2) for v in yv[:-1])) == '1' * (INITIAL_ONES - 1) + eo + BO, "''.join((str(v % 2) for v in yv[:-1])) == '1' * (INITIAL_ONES - 1) + eo + BO")
    require(xv[-1] == xx and yv[-1] == xx - 1, 'xv[-1] == xx and yv[-1] == xx - 1')
    require(len(prefix) >= nn.bit_length(), 'len(prefix) >= nn.bit_length()')
    require(len(prefix) - 1 >= mm.bit_length(), 'len(prefix) - 1 >= mm.bit_length()')
    out = {'entrance_input': ENTRANCE, 'entrance_output': eo, 'return_maps': {'A': list(map(str, affine(A))), 'B': list(map(str, affine(B)))}, 'palette_size_with_entrance': len(all_states), 'palette': [[str(a), str(b)] for a, b in sorted(all_states)], 'rational_cycles': {'input': str(x), 'output': str(y), 'period': len(B), 'disjoint': True, 'original_n': str(n), 'original_m': str(m)}, 'positive_finite': {'n': nn, 'm': mm, 't': len(prefix), 's': len(prefix) - 1, 'n_bits': nn.bit_length(), 'm_bits': mm.bit_length(), 'x': xx, 'y': xx - 1, 'Dx': full_depth(xx), 'Dy': full_depth(xx - 1), 'first_lower_order': next((t for t, z in enumerate(xv) if (z + 1 >> depth(z), depth(z)) < (nn + 1 >> depth(nn), depth(nn))), None)}, 'max_odd_runs': {'input': max((len(w) for iw in (A, B) for jw in (A, B) for w in (iw + jw).split('0'))), 'output': max((len(w) for iw in (AO, BO) for jw in (AO, BO) for w in (iw + jw).split('0')))}, 'controls': []}
    for iw, ow in ((A, AO), (B, BO)):
        nxt, actual, _ = row((F(1), F(1)), iw, 3, -1)
        require(nxt == (F(1), F(1)) and actual == ow, 'nxt == (F(1), F(1)) and actual == ow')
    sx = cycle(-x, B, 3, -1)
    sy = cycle(-y, BO, 3, -1)
    require(not set(sx) & set(sy) and min(sx + sy) > 0, 'not set(sx) & set(sy) and min(sx + sy) > 0')
    out['controls'].append({'q': 3, 'c': -1, 'positive_rational_cycles_disjoint': True})
    for iw, ow in (('001', '100'), ('10', '01')):
        nxt, actual, _ = row((F(1), F(-1)), iw, 5, 1)
        require(nxt == (F(1), F(-1)) and actual == ow, 'nxt == (F(1), F(-1)) and actual == ow')
        out['controls'].append({'q': 5, 'c': 1, 'input': iw, 'output': ow, 'multiplier': str(affine(iw, 5, 1)[0])})
    return out

def polynomial_tape(stop=70000):
    require(F(3, 4)**512 * 2**128 < 1, 'startup contraction reaches the controller band')
    require(F(3**17, 2**25) > 1, 'minimum entrance multiplier exceeds one')
    require(F(3**12, 2**20) * F(3**19, 2**27) > 1,
            'minimum first return-block prefix multiplier exceeds one')
    r = z = t = odd = 0
    p3 = 1
    p2 = 1
    forced = []
    boundary_count = 0

    def append(word):
        nonlocal r, z, t, odd, p3, p2
        first_bit = None
        for e in map(int, word):
            bit = (e - z) % 2
            if first_bit is None:
                first_bit = bit
            r += bit * p2
            z += bit * p3
            z = (3 ** e * z + e) // 2
            p3 *= 3 ** e
            p2 *= 2
            odd += e
            t += 1
        return first_bit
    append('1' * INITIAL_ONES + ENTRANCE)
    for _ in range(512):
        append(B)
    startup_clock = t
    require(1 < F(p3, p2 * (t + 1) ** 4) < 2 ** 128, '1 < F(p3, p2 * (t + 1) ** 4) < 2 ** 128')
    require(t + 1024 < 16384, 't + 1024 < 16384')
    growth = affine(B)[0]
    require(growth < F(23, 20), 'growth < F(23, 20)')
    require(growth / (1 + F(22, 1025)) ** 4 > F(26, 25), 'growth / (1 + F(22, 1025)) ** 4 > F(26, 25)')
    require(F(3, 4) / (1 + F(2, 1025)) ** 4 > F(37, 50), 'F(3, 4) / (1 + F(2, 1025)) ** 4 > F(37, 50)')
    require(F(37, 50) * F(3, 4) / (1 + F(2, 1025)) ** 4 > F(11, 20), 'F(37, 50) * F(3, 4) / (1 + F(2, 1025)) ** 4 > F(11, 20)')
    require(F(11, 20) * F(26, 25) ** 16 > 1, 'F(11, 20) * F(26, 25) ** 16 > 1')
    require(F(23, 20) * growth < F(33, 25), 'F(23, 20) * growth < F(33, 25)')
    next_forced = 16384
    recovered = False
    min_ratio = 2.0
    max_ratio = 0.0
    while t < stop:
        target = (t + 1) ** 4 * p2
        ratio = float(F(p3, target))
        if 50 * p3 >= 37 * target and 20 * p3 <= 23 * target:
            recovered = True
        if recovered:
            require(F(1, 2) <= F(p3, target) <= 2, 'F(1, 2) <= F(p3, target) <= 2')
            min_ratio = min(min_ratio, ratio)
            max_ratio = max(max_ratio, ratio)
        forced_now = t >= next_forced
        if forced_now:
            word = B if 1 - z % 2 else A
            at = t
        else:
            word = B if p3 < target else A
        bit = append(word)
        if forced_now:
            require(bit == 1, 'bit == 1')
            forced.append({'clock': at, 'source_bit': r >> at & 1, 'block': 'B' if word == B else 'A'})
            next_forced *= 2
        boundary_count += 1
    require(len(forced) >= 3, 'len(forced) >= 3')
    return {'checked_through': t, 'startup_clock': startup_clock, 'odd_count': odd, 'boundary_count': boundary_count, 'forced_source_bits': forced, 'ratio_bounds_observed': [min_ratio, max_ratio], 'all_exact_boundary_tests_passed': True, 'ordinary_infinite_realizer': False}
