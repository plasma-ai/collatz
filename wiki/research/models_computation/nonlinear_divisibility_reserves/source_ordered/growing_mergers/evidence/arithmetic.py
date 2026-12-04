"""Exact arithmetic, independent literal replay, shadow and finite-seed checks."""
from fractions import Fraction as Q
from itertools import product

def require(ok, detail):
    if not ok:
        raise ValueError(str(detail))


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2

def trajectory(n):
    x, word = (n, [])
    for _ in range(10000):
        if x == 1:
            return ''.join(word)
        word.append(str(x % 2))
        x = step(x)
    raise AssertionError(('finite input did not halt within cap', n))

def replay(n, word, end=None):
    x = n
    for bit in word:
        require(x > 1 and x % 2 == int(bit), (n, word, x, bit))
        x = step(x)
    if end is not None:
        require(x == end, 'x == end')
    return x

def vp(n, p):
    require(n != 0, 'n != 0')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def affine(word):
    a, c, q = (1, 0, 1)
    for bit in word:
        if bit == '1':
            a, c = (3 * a, 3 * c + q)
        q *= 2
    return (a, c, q)

def inverse(y, word):
    a, c, q = affine(word)
    num = q * y - c
    if num <= 0 or num % a:
        return None
    x = num // a
    if x <= 1:
        return None
    replay(x, word, y)
    return x

def rational_step(x):
    require(x.denominator % 2, 'x.denominator % 2')
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2

def strip(a, n, word):
    """Audit the exact identity on one literal smaller-head example."""
    require(1 < a < n and n > 2, '1 < a < n and n > 2')
    replay(a, word, n)
    d, p, k = (vp(n - 1, 3), word.count('1'), len(word))
    require(d >= 1 and p > d, 'd >= 1 and p > d')
    e = p - d
    lam = Q(2 ** k, 3 ** p)
    b = a - lam * (n - 1)
    require(b < 1 and b.denominator == 3 ** e, 'b < 1 and b.denominator == 3 ** e')
    x, odd, cut = (b, 0, 0)
    for j, bit in enumerate(word):
        require(x.numerator % 2 == int(bit), 'x.numerator % 2 == int(bit)')
        x = rational_step(x)
        odd += int(bit)
        if odd == e:
            cut = j + 1
            break
    require(x.denominator == 1 and 1 <= x < 2 * Q(3, 2) ** e - 1, 'x.denominator == 1 and 1 <= x < 2 * Q(3, 2) ** e - 1')
    c = int(x)
    tail = trajectory(c)
    remaining = word[cut:]
    require(remaining.startswith(tail), 'remaining.startswith(tail)')
    loops = remaining[len(tail):]
    require(len(loops) % 2 == 0 and loops == '10' * (len(loops) // 2), "len(loops) % 2 == 0 and loops == '10' * (len(loops) // 2)")
    require(d == tail.count('1') + len(loops) // 2, "d == tail.count('1') + len(loops) // 2")
    out = {'source': a, 'endpoint': n, 'word': word, 'D': d, 'e': e, 'shadow': str(b), 'small_seed': c, 'cut': cut, 'loops': len(loops) // 2}
    return out

def fixed_excess_limits():
    rows = []
    for e in range(1, 11):
        amplitude = Q(3, 2) ** e
        cap = (2 * amplitude - 1).__ceil__() - 1
        words = {c: trajectory(c) for c in range(1, cap + 1)}
        odd_max = max((w.count('1') for w in words.values()))
        loop = 0
        while Q(4, 3) ** (loop + 1) < 2 * amplitude:
            loop += 1
        rows.append({'e': e, 'small_seed_cap': cap, 'odd_max': odd_max, 'loop_cap': loop, 'D_cap': odd_max + loop})
    return rows

def one_extra_checks():
    cases = []
    checked = 0
    for a in range(2, 4097):
        x, word = (a, '')
        for _ in range(500):
            if x == 1:
                break
            word += str(x % 2)
            x = step(x)
            if x > a and x % 3 == 1:
                d, p = (vp(x - 1, 3), word.count('1'))
                if p <= d + 1:
                    require(d == 1 and word == '110' and (9 * a == 8 * x - 5), "d == 1 and word == '110' and (9 * a == 8 * x - 5)")
                    if len(cases) < 5:
                        cases.append(strip(a, x, word))
                if p > d and p - d <= 8:
                    strip(a, x, word)
                    checked += 1
        else:
            raise AssertionError(('cap', a))
    return {'checked_shadow_pairs': checked, 'one_extra_examples': cases}

def window_checks():
    beta = Q(243, 128)
    lo, hi = ((beta - 1) / beta, 1 / beta)
    upper = (beta ** 2 - 1) / (beta ** 3 - 1)
    require(upper < lo and 1 - upper > hi, 'upper < lo and 1 - upper > hi')
    require(beta ** 3 - beta ** 2 - beta - 1 > 0, 'beta ** 3 - beta ** 2 - beta - 1 > 0')
    counts = []
    for m in range(1, 9):
        words = [''.join(('01' if x == 0 else '10' for x in bs)) for bs in product((0, 1), repeat=m)]
        require(len(set(words)) == 2 ** m, 'len(set(words)) == 2 ** m')
        require(all(('000' not in w and '111' not in w for w in words)), "all(('000' not in w and '111' not in w for w in words))")
        counts.append(len(words))
    bs = (0, 1, 1, 0, 0, 1, 1, 0)
    p, q, A, C, Q0 = (243, 128, 1, 0, 1)
    for b in bs:
        A, C, Q0 = (p * A, p * C + (106 + b) * Q0, q * Q0)
    source = -C * pow(A, -1, Q0) % Q0
    x, native = (source, [source])
    for b in bs:
        require((243 * x + 106 + b) % 128 == 0, '(243 * x + 106 + b) % 128 == 0')
        x = (243 * x + 106 + b) // 128
        native.append(x)
    return {'overlap': [str(lo), str(hi)], 'no_triples_upper': str(upper), 'lower_gap': str(lo - upper), 'pair_code_counts': counts, 'GE_binary_prefix': list(bs), 'GE_u_path': native, 'GE_window_integer_digits': list(range(105, 109)), 'eleven_window_integer_digits': list(range(-14, 16))}

def catalogue_test():
    seeds = [1, 2, 3, 4, 5, 7, 8, 9, 13, 17, 19, 23, 27, 31, 41, 47, 63, 73, 97, 121, 187, 211]
    certs = {c: trajectory(c) for c in seeds}
    sources = [2 * 3 ** d + 1 for d in [1, 5, 9, 13, 17, 21, 33, 41, 45, 65]]
    sources += [31, 187, 211, 258280327]
    rows = []
    for n in dict.fromkeys(sources):
        y, found, first_descent = (n, None, None)
        for j in range(32):
            if y < n:
                first_descent = j
                break
            if y > 2 and y % 3 == 1:
                d = vp(y - 1, 3)
                for c, w in certs.items():
                    o = w.count('1')
                    if o > d:
                        continue
                    suffix = w + '10' * (d - o)
                    for e in range(1, 13):
                        prefixes = ['1' * e] + ['1' * i + '0' + '1' * (e - i) for i in range(e)]
                        for pref in prefixes:
                            word = pref + suffix
                            a = inverse(y, word)
                            if a is not None and a < n and a % 3:
                                record = {'n': n, 'forward': j, 'endpoint': y, 'head': a, 'small_seed': c, 'prefix': pref, 'incoming': word, 'D': d}
                                if found is None or (j, len(word)) < (found['forward'], len(found['incoming'])):
                                    found = record
            y = step(y)
        rows.append({'n': n, 'height': n.bit_length(), 'first_descent_within_31': first_descent, 'merger': found})
    return {'seeds': seeds, 'source_rows': rows}

def controls():
    rows = []
    for a, b, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        seen, x, path = (set(), start, [])
        while x not in seen:
            seen.add(x)
            path.append(x)
            x = step(x, a, b)
            require(len(path) < 100, 'len(path) < 100')
        require(x == start, 'x == start')
        rows.append({'a': a, 'b': b, 'cycle': path, 'strict_payment_sum': len(path)})
    return rows
