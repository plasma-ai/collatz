"""Exact finite checks of carry cylinders, lazy normalization, and native transducers."""
from collections import Counter
from itertools import product, combinations
import json

def T(n, a=3, b=1):
    return n // 2 if not n % 2 else (a * n + b) // 2

def residue(s):
    m = 1 << len(s)
    a = 0
    carry = 0
    for j, bit in enumerate(s):
        if bit:
            carry = 3 * carry + (1 << j)
            a += 1
    return -carry * pow(3, -a, m) % m

def v(n, p):
    if not n > 0:
        raise ValueError('Failed exact obligation: n > 0')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def rho(n):
    n >>= v(n, 2)
    a = v(n + 1, 3)
    return (n + 1) // 3 ** a * 2 ** a

def parity_potential(n, A=3, B=1, c=2):
    if n == 1:
        return 0
    L = n.bit_length()
    x, score, peak = (n, 0, 0)
    for _ in range(L):
        if x == 1:
            break
        score += A if x % 2 else -B
        peak = max(peak, score)
        x = T(x)
    return c * L + peak
BINARY = {'f', 't'}
BOUNDARY = {0: ['t'], 1: ['f', 'f'], 2: ['f', 't']}
CARRY = {('f', 0): (0, 'f'), ('f', 1): (0, 't'), ('f', 2): (1, 'f'), ('t', 0): (1, 't'), ('t', 1): (2, 'f'), ('t', 2): (2, 't')}

def value(w):
    x = 1
    for s in w:
        x = 2 * x + (s == 't') if s in BINARY else 3 * x + s
    return x

def canon3(n):
    d = []
    while n:
        d.append(n % 3)
        n //= 3
    d.reverse()
    return ([] if d[0] == 1 else ['f']) + d[1:]

def expose(w):
    p = len(w) - 1
    q = p
    while q > 0 and w[q - 1] not in BINARY:
        q -= 1
    shift = 0
    for r in range(q, p + 1):
        r += shift
        if r == 0:
            d = w[0]
            w[0:1] = BOUNDARY[d]
            shift += len(BOUNDARY[d]) - 1
        else:
            w[r - 1], w[r] = CARRY[w[r - 1], w[r]]

def lazy(n, steps):
    w = ['t' if c == '1' else 'f' for c in bin(n)[3:]]
    L = len(w)
    x = n
    for j in range(steps):
        if not w:
            if not x == 1:
                raise ValueError('Failed exact obligation: x == 1')
            break
        if w[-1] not in BINARY:
            expose(w)
        if not value(w) == x:
            raise ValueError('Failed exact obligation: value(w) == x')
        if w[-1] == 'f':
            w.pop()
        else:
            w[-1] = 2
        x = T(x)
        if not value(w) == x:
            raise ValueError('Failed exact obligation: value(w) == x')
        if j + 1 >= L:
            if not w == canon3(x):
                raise ValueError((n, j, x, w, canon3(x)))
    return (x, w)

def handoff_preimage(m):
    """For a ternary unit with leading trit one, build O^a E^h -> m."""
    if not (m % 3 and canon3(m)[:1] != ['f']):
        raise ValueError("Failed exact obligation: m % 3 and canon3(m)[:1] != ['f']")
    if m == 1:
        return (2, 1, 0)
    a, q = (0, 1)
    while q * 3 <= m:
        q *= 3
        a += 1
    h = 0
    u = m % q
    while u != q - 1:
        u = 2 * u % q
        h += 1
        if not h <= 2 * q:
            raise ValueError('Failed exact obligation: h <= 2 * q')
    period = 2 * 3 ** (a - 1)
    while True:
        L = a + h
        n = 2 ** a * ((2 ** h * m + 1) // q) - 1
        if n.bit_length() == L + 1:
            break
        h += period
    y = n
    for j in range(L):
        if not y % 2 == (j < a):
            raise ValueError('Failed exact obligation: y % 2 == (j < a)')
        if not y > 1:
            raise ValueError('Failed exact obligation: y > 1')
        y = T(y)
    if not y == m:
        raise ValueError('Failed exact obligation: y == m')
    if not lazy(n, L)[0] == m:
        raise ValueError('Failed exact obligation: lazy(n, L)[0] == m')
    return (n, L, a)

def diagnostics():
    report = {}
    L = 10
    for parity in (0, 1):
        words = [w for w in product((0, 1), repeat=L) if sum(w) % 2 == parity]
        for r in (1, 2, 3, L - 1):
            for positions in combinations(range(L), r):
                counts = Counter((tuple((w[j] for j in positions)) for w in words))
                if not len(counts) == 2 ** r:
                    raise ValueError('Failed exact obligation: len(counts) == 2 ** r')
                if not set(counts.values()) == {2 ** (L - r - 1)}:
                    raise ValueError('Failed exact obligation: set(counts.values()) == {2 ** (L - r - 1)}')
        report[f'parity_{parity}'] = {'words': len(words), 'exp_scalar': 1 + (1 - parity) * 2 ** L, 'poly_scalar': (L + 1) * (2 - parity)}
    report['exponential_g_zero_counterexample'] = {'function': 'length + 1 + 2**initial_zero_run', 'all_zero_length_20': 21 + 2 ** 20}
    nwords = 0
    for k in range(1, 11):
        for s in product((0, 1), repeat=k):
            r = residue(s)
            x = r
            for bit in s:
                if not x % 2 == bit:
                    raise ValueError('Failed exact obligation: x % 2 == bit')
                x = T(x)
            if not 0 <= x < 3 ** sum(s):
                raise ValueError('Failed exact obligation: 0 <= x < 3 ** sum(s)')
            y = (1 << k) + r
            for bit in s:
                if not (y > 1 and y % 2 == bit):
                    raise ValueError('Failed exact obligation: y > 1 and y % 2 == bit')
                y = T(y)
            if not y == 3 ** sum(s) + x:
                raise ValueError('Failed exact obligation: y == 3 ** sum(s) + x')
            nwords += 1
    report['exact_small_cylinders'] = nwords
    report['e3_boundary'] = []
    for k in (8, 16, 32):
        r = (1 << k) - 1
        x = r
        for _ in range(k):
            if not x % 2:
                raise ValueError('Failed exact obligation: x % 2')
            x = T(x)
        if not x == 3 ** k - 1:
            raise ValueError('Failed exact obligation: x == 3 ** k - 1')
        report['e3_boundary'].append({'k': k, 'top_two_trits': x // 3 ** (k - 2)})
    for n in range(2, 4096):
        lazy(n, n.bit_length() + 50)
    count = 0
    for m in range(2, 512):
        if m % 3 == 0:
            continue
        target = 2 * m if canon3(m)[:1] == ['f'] else m
        n, L, a = handoff_preimage(target)
        x, w = lazy(n, L + (target != m))
        if not (x == m and w == canon3(m)):
            raise ValueError('Failed exact obligation: x == m and w == canon3(m)')
        count += 1
    report['lazy'] = {'starts_checked': 4094, 'canonical_unit_reachability': count}
    for base, offset in ((3, 1), (3, -1), (5, 1)):
        for n in range(2, 4096):
            ds, x = ([], n)
            while x:
                ds.append(x % base)
                x //= base
            carry, quotient = (0, 0)
            for digit in reversed(ds):
                qdigit, carry = divmod(base * carry + digit, 2)
                quotient = base * quotient + qdigit
            if not (quotient == n // 2 and carry == n % 2):
                raise ValueError('Failed exact obligation: quotient == n // 2 and carry == n % 2')
            y = quotient if carry == 0 else base * quotient + (base + offset) // 2
            if not y == T(n, base, offset):
                raise ValueError('Failed exact obligation: y == T(n, base, offset)')
    report['native_transducer_inputs'] = 3 * 4094
    report['controls'] = []
    for a, b, cycle in ((3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])):
        for i, n in enumerate(cycle):
            if not T(n, a, b) == cycle[(i + 1) % len(cycle)]:
                raise ValueError('Failed exact obligation: T(n, a, b) == cycle[(i + 1) % len(cycle)]')
        report['controls'].append({'a': a, 'b': b, 'cycle': cycle, 'word': ''.join(('O' if x % 2 else 'E' for x in cycle))})
    report['calibrations'] = []
    for n, word in ((1317690363, 'OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE'), (950880807, 'OOOEO'), (48127, 'OOOOOOOOOOEOOEEEOEEEO'), (48125, 'OEEOOOOOOOEOOOEOEOOEE'), (105374785, 'OEOE'), (15400959, 'O' * 16 + 'EO' + 'E' * 7), (5057989717, 'O' + 'E' * 7)):
        y = n
        failures = []
        for j, bit in enumerate(word):
            if not y % 2 == (bit == 'O'):
                raise ValueError("Failed exact obligation: y % 2 == (bit == 'O')")
            z = T(y)
            if parity_potential(z) >= parity_potential(y):
                failures.append([j, y, z, parity_potential(y), parity_potential(z)])
            y = z
        report['calibrations'].append({'n': n, 'end': y, 'G_n': parity_potential(n), 'G_end': parity_potential(y), 'failures': failures[:4]})
    if not (rho(17) == 8 and rho(26) == 14):
        raise ValueError('Failed exact obligation: rho(17) == 8 and rho(26) == 14')
    report['inverse_rank_direct_failure'] = [17, 26, rho(17), rho(26)]
    return report
