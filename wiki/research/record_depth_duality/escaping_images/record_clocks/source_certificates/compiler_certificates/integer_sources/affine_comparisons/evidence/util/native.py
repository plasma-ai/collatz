"""Exact native cylinders, Hankel determinants and source-price fixtures."""
def determinant(a):
    a = [row[:] for row in a]
    n = len(a)
    if not n:
        return 1
    old, sign = (1, 1)
    for k in range(n - 1):
        if not a[k][k]:
            p = next((p for p in range(k + 1, n) if a[p][k]), None)
            if p is None:
                return 0
            a[k], a[p] = (a[p], a[k])
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = pivot * a[i][j] - a[i][k] * a[k][j]
                if not num % old == 0:
                    raise ArithmeticError('Certificate obligation failed: num % old == 0')
                a[i][j] = num // old
            a[i][k] = 0
        old = pivot
    return sign * a[-1][-1]

def valuation_two(x):
    if not x:
        return None
    x = abs(x)
    return (x & -x).bit_length() - 1

def native(g, limit=1000):
    states, digits, inc = ([g], [], [])
    for _ in range(limit):
        e = -g % 8
        if e > 1:
            return (states, digits, inc)
        new = (9 * g + e) // 8
        digits.append(e)
        inc.append(new - g)
        states.append(new)
        g = new
    raise AssertionError('native test exceeded its finite limit')

def source_of(bits):
    modulus, numerator = (1, 0)
    for bit in bits:
        numerator = 9 * numerator + bit * modulus
        modulus *= 8
    g = -numerator * pow(9, -len(bits), modulus) % modulus
    return g or modulus

def hankel(seq, n):
    return [[seq[i + j] for j in range(n)] for i in range(n)]

def determinant_tests():
    fixtures = {}
    for seed in (9664, 4374016, 434769975929407):
        gs, e, f = native(seed)
        rows = []
        for n in range(1, (len(e) + 1) // 2 + 1):
            hf = determinant(hankel(f, n))
            he = determinant(hankel(e, n))
            delta = [b - a for a, b in zip(e, e[1:])]
            rhs = [[f[i]] + [delta[i + j] for j in range(n - 1)] for i in range(n)]
            if not determinant(rhs) == 8 ** (n - 1) * hf:
                raise ArithmeticError('Certificate obligation failed: determinant(rhs) == 8 ** (n - 1) * hf')
            rows.append({'n': n, 'v2_Hf': valuation_two(hf), 'v2_He': valuation_two(he), 'Hf': str(hf), 'He': str(he)})
        fixtures[str(seed)] = {'lifetime': len(e), 'digits': e, 'determinants': rows}
    counterfamily = []
    for n in range(1, 33):
        bits = [0] * n + [1] * n
        seed = source_of(bits)
        gs, e, f = native(seed)
        if not e[:2 * n] == bits:
            raise ArithmeticError('Certificate obligation failed: e[:2 * n] == bits')
        hf = determinant(hankel(f, n))
        if not hf % 2:
            raise ArithmeticError('Certificate obligation failed: hf % 2')
        counterfamily.append({'n': n, 'seed': str(seed), 'v2_Hf': 0, 'seed_bits': seed.bit_length()})
    return {'fixtures': fixtures, 'zero_then_one_family': counterfamily}

def finite_affine_test():
    states, digits, f = native(56)
    if not digits[:4] == [0, 1, 1, 0]:
        raise ArithmeticError('Certificate obligation failed: digits[:4] == [0, 1, 1, 0]')
    if not f[:4] == [7, 8, 9, 10]:
        raise ArithmeticError('Certificate obligation failed: f[:4] == [7, 8, 9, 10]')
    rows = [(0, 1, 0), (1, 0, 1)]
    delta = [b - a for a, b in zip(digits, digits[1:])]
    images, entrances, bills = ([], [], [])
    for row in rows:
        if not sum((c * d for c, d in zip(row, delta))) == 0:
            raise ArithmeticError('Certificate obligation failed: sum((c * d for c, d in zip(row, delta))) == 0')
        entrance = sum((c * d for c, d in zip(row, f)))
        slope = sum((c * 9 ** j * 8 ** (2 - j) for j, c in enumerate(row)))
        intercept = 8 ** 3 * entrance - slope * 56
        images.append((slope, intercept))
        entrances.append(entrance)
        bills.append(sum((abs(c) for c in row)) * max(f[:3]))
    if not images == [(72, 64), (145, 72)]:
        raise ArithmeticError('Certificate obligation failed: images == [(72, 64), (145, 72)]')
    if not determinant([list(x) for x in images]) == -4096:
        raise ArithmeticError('Certificate obligation failed: determinant([list(x) for x in images]) == -4096')
    if not all((bill >= 8 for bill in bills)):
        raise ArithmeticError('Certificate obligation failed: all((bill >= 8 for bill in bills))')
    return {'source': 56, 'digits': digits[:4], 'filters': rows, 'affine_images': images, 'determinant': -4096, 'entrances': entrances, 'l1_max_bills': bills, 'budget': 8}

def coverage_controls():
    prefixes = []
    for n in (1, 2, 4, 8, 16, 32):
        g = 8 ** n
        x = 2 * g - 5
        path, bits = ([x], [])
        for _ in range(3 * n):
            bits.append(x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            path.append(x)
        if not bits == [1, 1, 0] * n:
            raise ArithmeticError('Certificate obligation failed: bits == [1, 1, 0] * n')
        endpoint = path[-2]
        if not endpoint == 4 * 9 ** n - 10:
            raise ArithmeticError('Certificate obligation failed: endpoint == 4 * 9 ** n - 10')
        if not max(path[:-2]) < endpoint:
            raise ArithmeticError('Certificate obligation failed: max(path[:-2]) < endpoint')
        if not len(set(path)) == len(path):
            raise ArithmeticError('Certificate obligation failed: len(set(path)) == len(path)')
        prefixes.append({'blocks': n, 'source': str(path[0]), 'record_endpoint': str(endpoint), 'record_time': 3 * n - 1})
    cycles = [(3, -1, [1]), (3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [1, 3, 8, 4, 2])]
    for a, sign, cycle in cycles:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            actual = (a * x + sign) // 2 if x % 2 else x // 2
            if not actual == y:
                raise ArithmeticError('Certificate obligation failed: actual == y')
    five_outputs = []
    for x in (2, 3, 4):
        allowed = [(8 * x - correction) // 5 for correction in (1, 2, 4) if (8 * x - correction) % 5 == 0]
        if not len(allowed) == 1:
            raise ArithmeticError('Certificate obligation failed: len(allowed) == 1')
        five_outputs.extend(allowed)
    if not five_outputs == [3, 4, 6]:
        raise ArithmeticError('Certificate obligation failed: five_outputs == [3, 4, 6]')
    return {'native_literal_prefixes': prefixes, 'control_cycles': len(cycles), 'five_inverse_outputs': five_outputs}
