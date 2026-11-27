"""Exact local lifts, arbitrary-depth discrepancy, native controls and adaptive rotations."""
import json
import math
import sys
from fractions import Fraction as F
from itertools import accumulate
from pathlib import Path
from paths import OUTPUT, ASSETS
HERE = OUTPUT
HERE.mkdir(exist_ok=True)
sys.set_int_max_str_digits(100000)
DATA = json.loads((ASSETS / 'sources.json').read_text())
SOURCES = DATA['sources']
CTRL = DATA['controls']

def source(word, mu=3, c=1):
    k, a = (len(word), sum(word))
    d = 2 ** a - mu ** k
    s, b = (0, 0)
    for e in word:
        s = mu * s + 2 ** b
        b += e
    n, bits = ([], [])
    x = c * s
    for e in word:
        n.append(x)
        bits.append(1)
        y = mu * x + c * d
        for r in range(1, e):
            if not y % 2 ** r == 0:
                raise AssertionError('Failed exact obligation: y % 2 ** r == 0')
            n.append(y >> r)
            bits.append(0)
        if not y % 2 ** e == 0:
            raise AssertionError('Failed exact obligation: y % 2 ** e == 0')
        x = y >> e
    if not x == c * s:
        raise AssertionError('Failed exact obligation: x == c * s')
    if not all((y % 2 == bit for y, bit in zip(n, bits))):
        raise AssertionError('Failed exact obligation: all((y % 2 == bit for y, bit in zip(n, bits)))')
    if d < 0:
        d, n = (-d, [-y for y in n])
    return (n, bits, d)

def core(n, primes=(2, 3)):
    n = abs(n)
    if not n:
        raise AssertionError('Failed exact obligation: n')
    val = []
    for p in primes:
        v = 0
        if p == 2:
            v = (n & -n).bit_length() - 1
            n >>= v
        else:
            powers = [p]
            while n % powers[-1] ** 2 == 0:
                powers.append(powers[-1] ** 2)
            for j in reversed(range(len(powers))):
                if n % powers[j] == 0:
                    n //= powers[j]
                    v += 1 << j
        val.append(v)
    return (n, val)

def power_threshold(bound):
    h = max(0, bound.numerator.bit_length() - bound.denominator.bit_length())
    while F(2) ** h <= bound:
        h += 1
    if not (F(2) ** h > bound and (h == 0 or F(2) ** (h - 1) <= bound)):
        raise AssertionError('Failed exact obligation: F(2) ** h > bound and (h == 0 or F(2) ** (h - 1) <= bound)')
    return h

def affine(bits, t):
    a, b = (F(1), F(0))
    if t >= 0:
        for j in range(t):
            if bits[j % len(bits)]:
                a, b = (3 * a / 2, (3 * b + 1) / 2)
            else:
                a, b = (a / 2, b / 2)
    else:
        for j in range(-1, t - 1, -1):
            mu = 3 if bits[j % len(bits)] else 1
            a, b = (2 * a / mu, (2 * b - (mu == 3)) / mu)
    return (a, b)

def forward_residue(bits, h, mu=3, c=1):
    r, y, a = (0, 0, 1)
    for j in range(h):
        bit = bits[j % len(bits)]
        lift = (bit - y) % 2
        r += lift << j
        y += a * lift
        if not y % 2 == bit:
            raise AssertionError('Failed exact obligation: y % 2 == bit')
        if bit:
            y = (mu * y + c) // 2
            a *= mu
        else:
            y //= 2
    return r

def joint(bits, h, z):
    r2 = forward_residue(bits, h)
    start, odds = (0, 0)
    while odds < z:
        start -= 1
        odds += bits[start % len(bits)]
    a, b = affine(bits, start)
    mod3 = 3 ** z
    if not (a * mod3).denominator == (b * mod3).denominator == 1:
        raise AssertionError('Failed exact obligation: (a * mod3).denominator == (b * mod3).denominator == 1')
    r3 = -int(b * mod3) * pow(int(a * mod3), -1, mod3) % mod3
    mod2 = 2 ** h
    r = r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)
    return (r, mod2 * mod3, start)

def shortcut_from_bits(bits, mu, c):
    a, b = (F(1), F(0))
    for bit in bits:
        if bit:
            a, b = (a * mu / 2, (b * mu + c) / 2)
        else:
            a, b = (a / 2, b / 2)
    x0 = b / (1 - a)
    labels = [x0]
    for bit in bits[:-1]:
        y = labels[-1]
        labels.append((mu * y + c) / 2 if bit else y / 2)
    y = labels[-1]
    if not ((mu * y + c) / 2 if bits[-1] else y / 2) == x0:
        raise AssertionError('Failed exact obligation: ((mu * y + c) / 2 if bits[-1] else y / 2) == x0')
    for y, bit in zip(labels, bits):
        if not (y.denominator % 2 == 1 and y.numerator % 2 == bit):
            raise AssertionError('Failed exact obligation: y.denominator % 2 == 1 and y.numerator % 2 == bit')
    return labels

def ordinary_prefix(m, rows):
    x, B, word, labels = (m, 0, [], [m])
    while B < rows:
        y = 3 * x + 1
        e = (y & -y).bit_length() - 1
        x = y >> e
        word.append(e)
        labels.append(x)
        B += e
        if not 2 ** B < 3 ** len(word):
            raise AssertionError((m, word, 'nonballot prefix'))
        if not x >= m:
            raise AssertionError('Failed exact obligation: x >= m')
    return (word, labels)

def ordinary_suffix(m, odds):
    x, backwards, labels = (m, [], [m])
    for _ in range(odds):
        for e in range(2, 10):
            y, r = divmod(2 ** e * x - 1, 3)
            if r == 0 and y % 2 and y % 3 and (y > x):
                break
        else:
            raise AssertionError('no growing native predecessor')
        backwards.append(e)
        x = y
        labels.append(x)
    return (backwards[::-1], labels[::-1])

def depth_height(word):
    A, K = (sum(word), len(word))
    D, B = (2 ** A - 3 ** K, 0)
    if not (D > 0 and math.gcd(A, K) == 1):
        raise AssertionError('Failed exact obligation: D > 0 and math.gcd(A, K) == 1')
    depths = []
    for t, e in enumerate(word):
        depths.append(A * t // K - B)
        B += e
    if not min(depths) == 0:
        raise AssertionError('Failed exact obligation: min(depths) == 0')
    mass = sum((F(2) ** (-v) for v in depths))
    return (F(2 ** A, 3 * D) * mass, mass, depths)

def compatible_lifts(bits, xs, mu=3, c=1):
    """Test the proved consistency lemma; these U are not exclusion premises."""
    if not all((x > 0 for x in xs)):
        raise AssertionError('Failed exact obligation: all((x > 0 for x in xs))')
    U = [2 * x for x in xs]
    hs = [power_threshold(max(U[i], 2 * U[(i + 1) % len(U)])) for i in range(len(U))]
    rs = [forward_residue(bits[i:] + bits[:i], hs[i], mu, c) for i in range(len(bits))]
    failed = [i for i, r in enumerate(rs) if r > U[i]]
    ordinary = all((x.denominator == 1 for x in xs))
    if not bool(failed) != ordinary:
        raise AssertionError('Failed exact obligation: bool(failed) != ordinary')
    if not failed:
        if not all((F(r) == x for r, x in zip(rs, xs))):
            raise AssertionError('Failed exact obligation: all((F(r) == x for r, x in zip(rs, xs)))')
        for i, bit in enumerate(bits):
            image = (mu * rs[i] + c) // 2 if bit else rs[i] // 2
            if not image == rs[(i + 1) % len(rs)]:
                raise AssertionError('Failed exact obligation: image == rs[(i + 1) % len(rs)]')
    return {'ordinary': ordinary, 'local_failed_count': len(failed), 'max_rows': max(hs), 'compatible_iff_ordinary': True}

def make(A, K, m, forward_rows, backward_odds):
    p, plab = ordinary_prefix(m, forward_rows)
    s, slab = ordinary_suffix(m, backward_odds)
    mid = K - len(p) - len(s) - 1
    if not mid >= 1:
        raise AssertionError('Failed exact obligation: mid >= 1')
    E = A - sum(p) - sum(s) - mid
    if not E >= 1:
        raise AssertionError('Failed exact obligation: E >= 1')
    w = p + [1] * mid + [E] + s
    if not (sum(w) == A and len(w) == K):
        raise AssertionError('Failed exact obligation: sum(w) == A and len(w) == K')
    B = 0
    for t, e in enumerate(w[:-1], 1):
        B += e
        if not 2 ** B < 3 ** t:
            raise AssertionError('Failed exact obligation: 2 ** B < 3 ** t')
    n, bits, D = source(w)
    if not (n[0] == min(n) and len(set(n)) == A):
        raise AssertionError('Failed exact obligation: n[0] == min(n) and len(set(n)) == A')
    q = D // math.gcd(n[0], D)
    if not q > 1:
        raise AssertionError('Failed exact obligation: q > 1')
    H0 = F(K * 2 ** A, 3 * D)
    Hmass, mass, depths = depth_height(w)
    mass_low = mass * F(3 ** K, 6 * D)
    low = F(3 ** (K - 1), D)
    actual = F(n[0], D)
    if not low < actual < Hmass < H0:
        raise AssertionError('Failed exact obligation: low < actual < Hmass < H0')
    if not mass_low < actual:
        raise AssertionError('Failed exact obligation: mass_low < actual')
    h, z = (sum(p), len(s))
    R, Q, start = joint(bits, h, z)
    if not (R == m and Q > H0):
        raise AssertionError('Failed exact obligation: R == m and Q > H0')
    if not start == -sum(s):
        raise AssertionError('Failed exact obligation: start == -sum(s)')
    if not (n[0] - m * D) % Q == 0:
        raise AssertionError('Failed exact obligation: (n[0] - m * D) % Q == 0')
    if not low < m < H0:
        raise AssertionError('Failed exact obligation: low < m < H0')
    witnesses = []
    k = 0
    for i, bit in enumerate(bits):
        H = F(2 ** A * 3 ** k, 3 ** K * 2 ** i) * Hmass
        if not F(n[i], D) < H:
            raise AssertionError('Failed exact obligation: F(n[i], D) < H')
        L = power_threshold(4 * H)
        R_i = forward_residue(bits[i:] + bits[:i], L)
        if R_i > H:
            theta = F(n[i], D) + (1 << L) - R_i
            if not 0 < theta < 1 << L:
                raise AssertionError('Failed exact obligation: 0 < theta < 1 << L')
            if not theta.numerator % (1 << L) == 0:
                raise AssertionError('Failed exact obligation: theta.numerator % (1 << L) == 0')
            cleared = q * theta
            if not (cleared.denominator == 1 and core(cleared.numerator)[0] >= 1):
                raise AssertionError('Failed exact obligation: cleared.denominator == 1 and core(cleared.numerator)[0] >= 1')
            a, b = affine(bits, i)
            if not a * actual + b == F(n[i], D):
                raise AssertionError('Failed exact obligation: a * actual + b == F(n[i], D)')
            if not ((a * m + b).denominator == 1 or i >= h):
                raise AssertionError('Failed exact obligation: (a * m + b).denominator == 1 or i >= h')
            witnesses.append({'phase': i, 'future_rows': L, 'upper_height': str(H), 'upper_height_display': float(H), 'least_residue': str(R_i), 'coefficient_constant_bits': ((1 << L) - R_i).bit_length(), 'phase_alpha': str(a), 'phase_beta': str(b), 'first_source_window_ends': i + L})
            break
        k += bit
    if not witnesses:
        raise AssertionError('Failed exact obligation: witnesses')
    return {'A': A, 'K': K, 'ordinary_local_minimum': m, 'word': w, 'prefix': p, 'suffix': s, 'middle_ones': mid, 'closing_jump': E, 'ordinary_prefix_labels': plab, 'ordinary_suffix_labels': slab, 'window': [start, h], 'modulus_bits': Q.bit_length(), 'least_residue': R, 'H0_display': float(H0), 'Hmass': str(Hmass), 'Hmass_display': float(Hmass), 'mass_lower_display': float(mass_low), 'low_display': float(low), 'actual_minimum': str(actual), 'actual_minimum_display': float(actual), 'mass': str(mass), 'max_depth': max(depths), 'H0_local_class_survives': True, 'mass_local_class_survives': m < Hmass, 'mass_interval_class_survives': mass_low < m < Hmass, 'witnesses': witnesses}

def near_unit(K, A):
    for d in range(A):
        for p in [K] if d == 0 else [K - d, K + d]:
            if 0 < p < A and math.gcd(p, A) == 1:
                return p
    raise AssertionError('no unit step')

def cf_data(p, A):
    n, d, cf = (p, A, [])
    while d:
        a, n, d = (n // d, d, n % d)
        cf.append(a)
    pm, pp, qm, qp = (0, 1, 1, 0)
    conv = []
    for a in cf:
        pn, qn = (a * pp + pm, a * qp + qm)
        conv.append((pn, qn))
        pm, pp, qm, qp = (pp, pn, qp, qn)
    if not conv[-1] == (p, A):
        raise AssertionError('Failed exact obligation: conv[-1] == (p, A)')
    for pn, qn in conv[:-1]:
        if not qn * abs(p * qn - A * pn) < A:
            raise AssertionError('Failed exact obligation: qn * abs(p * qn - A * pn) < A')
    return (cf, conv)

def parameters(bits, mu=3, c=1):
    A, K = (len(bits), sum(bits))
    p = near_unit(K, A)
    J = {-p * i % A for i, b in enumerate(bits) if b}
    if not len(J) == K:
        raise AssertionError('Failed exact obligation: len(J) == K')
    if not bits == [int(-p * i % A in J) for i in range(A)]:
        raise AssertionError('Failed exact obligation: bits == [int(-p * i % A in J) for i in range(A)]')
    d = sum(((v in J) != ((v - 1) % A in J) for v in range(A)))
    if not (d > 0 and d % 2 == 0):
        raise AssertionError('Failed exact obligation: d > 0 and d % 2 == 0')
    cf, conv = cf_data(p, A)
    C = sum(cf[1:])
    E = math.ceil(F(3 * d * A * C, 2 * K))
    k = 0
    max_discrepancy = F(0)
    for i, b in enumerate(bits):
        delta = F(k) - F(K * i, A)
        if not abs(delta) < F(3 * d * C, 2):
            raise AssertionError('Failed exact obligation: abs(delta) < F(3 * d * C, 2)')
        max_discrepancy = max(max_discrepancy, abs(delta))
        if not F(A * k, K) - i <= E:
            raise AssertionError('Failed exact obligation: F(A * k, K) - i <= E')
        k += b
    D = 2 ** A - mu ** K
    if not (D > 0 and c > 0):
        raise AssertionError('Failed exact obligation: D > 0 and c > 0')
    H0 = F(c * K * 2 ** A, mu * D)
    lam = F(2 ** A, mu ** K)
    height = H0 * lam
    L = E + power_threshold(height)
    if not 2 ** L > 2 ** E * height:
        raise AssertionError('Failed exact obligation: 2 ** L > 2 ** E * height')
    return ({'A': A, 'K': K, 'p': p, 'boundary_count': d, 'continued_fraction': cf, 'C': C, 'E': E, 'L': L, 'upper_complexity': d * L, 'forced': A > d * L, 'H0_display': float(H0), 'max_discrepancy': str(max_discrepancy)}, height * 2 ** E)

def words_from_J(A, K, components):
    J, at = (set(), 0)
    for j in range(components):
        ones = K // components + int(j < K % components)
        zeros = (A - K) // components + int(j < (A - K) % components)
        J.update(range(at, at + ones))
        at += ones + zeros
    if not (at == A and len(J) == K and (math.gcd(A, K) == 1)):
        raise AssertionError('Failed exact obligation: at == A and len(J) == K and (math.gcd(A, K) == 1)')
    bits = [int(-K * i % A in J) for i in range(A)]
    pos = [i for i, b in enumerate(bits) if b]
    word = [v - u for u, v in zip(pos, pos[1:] + [pos[0] + A])]
    n, _, D = source(word)
    oddpos = list(accumulate(word, initial=0))[:-1]
    root = min(range(K), key=lambda j: n[oddpos[j]])
    return word[root:] + word[:root]

def check(name, word, mu=3, c=1, want_force=False):
    n, bits, D = source(word, mu, c)
    pos = list(accumulate(word, initial=0))[:-1]
    root = min(range(len(word)), key=lambda j: n[pos[j]])
    word = word[root:] + word[:root]
    n, bits, D = source(word, mu, c)
    row, H = parameters(bits, mu, c)
    if not min(n) == n[0]:
        raise AssertionError(name)
    if not F(max(n), D) < H:
        raise AssertionError('Failed exact obligation: F(max(n), D) < H')
    q = D // math.gcd(D, n[0])
    if want_force:
        if not row['forced']:
            raise AssertionError(row)
    if row['forced']:
        L = row['L']
        seen = {}
        pair = None
        for i in range(len(bits)):
            w = bytes((bits[(i + j) % len(bits)] for j in range(L)))
            if w in seen:
                pair = (seen[w], i)
                break
            seen[w] = i
        if not pair:
            raise AssertionError('Failed exact obligation: pair')
        i, j = pair
        if not (n[i] != n[j] and (n[i] - n[j]) % 2 ** L == 0):
            raise AssertionError('Failed exact obligation: n[i] != n[j] and (n[i] - n[j]) % 2 ** L == 0')
        gap = F(n[i] - n[j], D)
        if not 0 < abs(gap) < H < 2 ** L:
            raise AssertionError('Failed exact obligation: 0 < abs(gap) < H < 2 ** L')
        if not core(gap.numerator)[0] < gap.denominator:
            raise AssertionError('Failed exact obligation: core(gap.numerator)[0] < gap.denominator')
        cleared = q * gap
        if not (cleared.denominator == 1 and core(cleared.numerator)[0] >= 1):
            raise AssertionError('Failed exact obligation: cleared.denominator == 1 and core(cleared.numerator)[0] >= 1')
        row['repeated_pair'] = pair
        row['v2_difference'] = core(gap.numerator)[1][0]
        row['cleared_L'] = row['E'] + power_threshold(H / F(2) ** row['E'] * q)
        if not row['A'] <= row['boundary_count'] * row['cleared_L']:
            raise AssertionError("Failed exact obligation: row['A'] <= row['boundary_count'] * row['cleared_L']")
    if q == 1:
        if not not row['forced']:
            raise AssertionError((name, row))
    row['name'] = name
    row['minimum_odd_rotation'] = root
    if math.gcd(row['A'], row['K']) == 1:
        try:
            _, mass, depths = depth_height(word)
            row['max_profile_depth'] = max(depths)
        except AssertionError:
            row['max_profile_depth'] = None
    return row

def exhaustive_small():
    checks = 0
    for A in range(3, 11):
        for p in range(1, A):
            if math.gcd(p, A) > 1:
                continue
            cf, conv = cf_data(p, A)
            C = sum(cf[1:])
            coins = sorted({q for _, q in conv[:-1]}, reverse=True)
            for N in range(A):
                rem, count = (N, 0)
                for q in coins:
                    z, rem = divmod(rem, q)
                    count += z
                if not (rem == 0 and count <= C):
                    raise AssertionError('Failed exact obligation: rem == 0 and count <= C')
            for lo in range(A):
                for length in range(1, A):
                    J = {(lo + j) % A for j in range(length)}
                    for pp, q in conv[:-1]:
                        for start in range(A):
                            count = sum(((start - p * j) % A in J for j in range(q)))
                            if not abs(F(count) - F(q * length, A)) < 3:
                                raise AssertionError('Failed exact obligation: abs(F(count) - F(q * length, A)) < 3')
                            checks += 1
    return checks

def one(name, w):
    n, bits, D = source(w)
    pos = list(accumulate(w, initial=0))[:-1]
    t = min(range(len(w)), key=lambda j: n[pos[j]])
    w = w[t:] + w[:t]
    n, bits, D = source(w)
    A, K = (len(bits), len(w))
    packed = sum((b << i for i, b in enumerate(bits)))
    mask = (1 << A) - 1
    h = power_threshold(F(K * 2 ** (2 * A), 3 * D * 3 ** K))
    k = 0
    peak = 0
    for i, b in enumerate(bits):
        peak = max(peak, A * k - K * i)
        k += b
    E_actual = (peak + K - 1) // K
    best = None
    min_d = None
    count = 0
    for lag in range(1, A):
        if math.gcd(lag, A) > 1:
            continue
        p = pow(lag, -1, A)
        shifted = packed << lag & mask | packed >> A - lag
        d = (packed ^ shifted).bit_count()
        cf, _ = cf_data(p, A)
        C = sum(cf[1:])
        E = (3 * d * A * C + 2 * K - 1) // (2 * K)
        score = d * (E + h)
        item = (score, p, lag, d, C, E)
        if best is None or item < best:
            best = item
        if min_d is None or (d, p, lag) < min_d:
            min_d = (d, p, lag)
        count += 1
    Hmass, mass, depths = depth_height(w)
    Lroot = power_threshold(Hmass) + 4
    R = forward_residue(bits, Lroot)
    row = {'name': name, 'A': A, 'K': K, 'unit_steps_tested': count, 'best_CF_certificate': {'score': best[0], 'p': best[1], 'lag': best[2], 'd': best[3], 'C': best[4], 'E': best[5], 'forced': A > best[0]}, 'minimum_boundary': {'d': min_d[0], 'p': min_d[1], 'lag': min_d[2]}, 'actual_discrepancy_E': E_actual, 'actual_height_L': E_actual + h, 'minimum_boundary_actual_height_forces': A > min_d[0] * (E_actual + h), 'mass_height_display': float(Hmass), 'root_window': Lroot, 'root_residue': str(R), 'root_crossing': R > Hmass}
    return row

def main():
    shadows = [make(485, 306, 32767, 20, 12), make(485, 306, 511, 12, 12), make(485, 306, 1279, 16, 12)]
    if not not shadows[0]['mass_interval_class_survives']:
        raise AssertionError("Failed exact obligation: not shadows[0]['mass_interval_class_survives']")
    if not not shadows[1]['mass_interval_class_survives']:
        raise AssertionError("Failed exact obligation: not shadows[1]['mass_interval_class_survives']")
    if not shadows[2]['mass_interval_class_survives']:
        raise AssertionError("Failed exact obligation: shadows[2]['mass_interval_class_survives']")
    out = {'shadows': shadows, 'block_checks': exhaustive_small(), 'sources': [], 'controls': [], 'adaptive': [], 'compatible_lifts': []}
    for row in shadows:
        n, bits, D = source(row['word'])
        out['compatible_lifts'].append(compatible_lifts(bits, [F(x, D) for x in n]))
    for A, K, beta in [(1539, 971, 2), (24727, 15601, 7)]:
        w = words_from_J(A, K, beta)
        row = check('constructed intervals ' + str(beta), w, want_force=True)
        row['word'] = w
        out['sources'].append(row)
        print('constructed', A, K, row['E'], row['L'], row['upper_complexity'], flush=True)
    for name, w in [('noncoprime 20/12', [1, 1, 3, 1, 1, 2, 1, 1, 3, 1, 1, 4]), ('noncoprime 32/20', [1, 1, 1, 1, 4, 1, 1, 1, 1, 3, 1, 1, 1, 1, 4, 1, 1, 1, 1, 5])]:
        out['sources'].append(check(name, w))
    for name, w, mu, c in SOURCES:
        if name in ['original 306', 'modified 306', 'third 306']:
            out['sources'].append(check(name, w))
            out['adaptive'].append(one(name, w))
        elif len(w) < 11:
            n, bits, D = source(w, mu, c)
            if min(n) > 0 and c > 0:
                out['controls'].append(check(name, w, mu, c))
                out['compatible_lifts'].append(compatible_lifts(bits, [F(x, D) for x in n], mu, c))
            else:
                ordinary = [x // D for x in n if x % D == 0 and x]
                if not all((core(x, (2, mu))[0] >= 1 for x in ordinary)):
                    raise AssertionError('Failed exact obligation: all((core(x, (2, mu))[0] >= 1 for x in ordinary))')
                out['controls'].append({'name': name, 'mu': mu, 'c': c, 'outside_positive_height_domain': True})
    for row in DATA['profiles']:
        out['sources'].append(check('depth one ' + str(row['K']), row['word']))
    for row in DATA['long']:
        name = 'long ' + str(row['trial'])
        out['sources'].append(check(name, row['word']))
        out['adaptive'].append(one(name, row['word']))
    for s in CTRL['short_interleaved_words']:
        bits = list(map(int, s))
        xs = shortcut_from_bits(bits, 3, 1)
        q = math.lcm(*(x.denominator for x in xs))
        row, H = parameters(bits, 3, q)
        if not (all((q * x < H for x in xs)) and (not row['forced'])):
            raise AssertionError("Failed exact obligation: all((q * x < H for x in xs)) and (not row['forced'])")
        out['compatible_lifts'].append(compatible_lifts(bits, [q * x for x in xs], 3, q))
        out['controls'].append({'word': s, 'native_c': q, 'forced': False})
    hc = CTRL['high_control']
    bits = list(map(int, hc['word']))
    xs = shortcut_from_bits(bits, 3, hc['c'])
    row, H = parameters(bits, 3, hc['c'])
    if not (all((x < H for x in xs)) and (not row['forced'])):
        raise AssertionError("Failed exact obligation: all((x < H for x in xs)) and (not row['forced'])")
    out['compatible_lifts'].append(compatible_lifts(bits, xs, 3, hc['c']))
    out['controls'].append({'name': 'offset 5077565', 'forced': False})
    row = one('two-sided ordinary lift 1279', shadows[-1]['word'])
    if not (not row['root_crossing'] and (not row['best_CF_certificate']['forced'])):
        raise AssertionError("Failed exact obligation: not row['root_crossing'] and (not row['best_CF_certificate']['forced'])")
    if not not row['minimum_boundary_actual_height_forces']:
        raise AssertionError("Failed exact obligation: not row['minimum_boundary_actual_height_forces']")
    out['adaptive'].append(row)
    q, p, r, d = (1054, 665, 24, 14)
    if not (2 ** q < 3 ** p and 20 * q * (3 ** p - 2 ** q) < 2 ** q):
        raise AssertionError('Failed exact obligation: 2 ** q < 3 ** p and 20 * q * (3 ** p - 2 ** q) < 2 ** q')
    if not F(1, 20) + F(7 * q * q * (r + 1), 15 * 2 ** r) < 1:
        raise AssertionError('Failed exact obligation: F(1, 20) + F(7 * q * q * (r + 1), 15 * 2 ** r) < 1')
    if not F(3 * d * d, q) < 1:
        raise AssertionError('Failed exact obligation: F(3 * d * d, q) < 1')
    if not (1 - F(3 * d * d, q)) * 3 * 2 ** (r - 1) > d * (2 * q + 18437 + 7 * (r + 1)):
        raise AssertionError('Failed exact obligation: (1 - F(3 * d * d, q)) * 3 * 2 ** (r - 1) > d * (2 * q + 18437 + 7 * (r + 1))')
    out['conditional_constants'] = {'q': q, 'p': p, 'd': d, 'minimum_K': 2 ** r, 'checked': True}
    (HERE / 'local_lifts.json').write_text(json.dumps(out, indent=2))
    print('PASS', out['block_checks'], 'block checks', len(out['sources']), 'sources', len(out['controls']), 'controls', len(out['adaptive']), 'adaptive tests', len(out['compatible_lifts']), 'local consistency tests', flush=True)
if __name__ == '__main__':
    main()
