"""Integer and rational witnesses for the coupled-payment evidence owner.

require() is an explicit runtime check, so Python -O cannot erase it.
No mathematical check depends on a cached success result.
"""

from fractions import Fraction
from itertools import product
from math import factorial


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(n):
    require(n > 0, 'valuation argument must be positive')
    return (n & -n).bit_length() - 1


def ann(n):
    require(n > 0, 'annulus argument must be positive')
    return n.bit_length() - 1


def orbit(m, a=3, b=1, cap=20000, length=None):
    require(m > 0 and m % 2, 'source must be a positive odd integer')
    rows = [(0, m, 0, 0)]
    n, A, C = m, 0, 0
    for t in range(cap):
        if length is not None and t == length:
            return rows
        if length is None and (a, b) == (3, 1) and n == 1:
            return rows
        z = a * n + b
        k = v2(z)
        C = a * C + b * (1 << A)
        A += k
        n = z >> k
        require(n > 0 and n % 2, 'native endpoint integrality')
        rows.append((t + 1, n, A, C))
    raise ArithmeticError(f'orbit cap reached: {m}, {a}, {b}')


def fixtures(spec):
    result = list(spec['base_originals'])
    result += [((1 << (6 * k + 2)) - 13) // 9
               for k in range(1, spec['renewed_burst_k_max'] + 1)]
    result += [(-19 * pow(11, -1, 1 << d)) % (1 << d)
               for d in spec['shadow_depths']]
    require(len(result) == 34, 'fixture specification count')
    return result


def residual(m, row):
    t, n, _, _ = row
    return 10 * m - t - 8 * (ann(n) - ann(m))


def solvent(m, row, a=3):
    t, n, A, _ = row
    return residual(m, row) * a**t >= (1 << A) * (n + 1)


def ports(path):
    indices = [0] + [i for i in range(1, len(path))
                     if ann(path[i][1]) != ann(path[i - 1][1])]
    tops = list(range(len(indices)))
    for k in range(len(indices) - 2, -1, -1):
        if ann(path[indices[k + 1]][1]) > ann(path[indices[k]][1]):
            tops[k] = tops[k + 1]
    beta = []
    for k, i in enumerate(indices):
        top = indices[tops[k]]
        beta.append(top - i + (1 << (ann(path[top][1]) + 1)) - 2)
    debits = []
    cumulative = 0
    for k, i in enumerate(indices[:-1]):
        nxt = indices[k + 1]
        top = indices[tops[k + 1]]
        debit = nxt - i + beta[k + 1] - beta[k]
        cumulative += debit
        debits.append(dict(time=i, port=path[i][1], landing=path[nxt][1],
                           top=path[top][1], top_time=top, top_A=path[top][2],
                           debit=debit, cumulative=cumulative))
    return indices, tops, beta, debits


def joint(spec, quick):
    steps = 0
    charts = 0
    for m in fixtures(spec):
        path = orbit(m)
        B = 10 * m + 8 * ann(m)
        previous_M = 10 * m
        previous_Q = 0
        for row in path:
            t, n, A, C = row
            require((1 << A) * n == 3**t * m + C, 'native affine identity')
            require(solvent(m, row), f'net solvency: {m}, {t}')
            require(B - t > 8 * ann(n), 'all-prefix height consumer')
        for row, nxt in zip(path, path[1:]):
            t, n, A, C = row
            tt, nn, AA, CC = nxt
            H, HH = residual(m, row), residual(m, nxt)
            U = 1 << (AA + 1)
            floor_mass = max(m + 1, H, HH)
            M = U * ((floor_mass + U - 1) // U)
            Q, QQ = M - H, M - HH
            require(Q - previous_Q == M - previous_M, 'matched exchange')
            require(M > m and M % U == 0, 'one-original compatibility')
            c = (M * 3**t >> A) - n
            cn = (M * 3**tt >> AA) - nn
            c0 = M - m
            require(c0 > 0 and c0 % 2 and c > 0 and c % 2
                    and cn > 0 and cn % 2, 'positive odd native centers')
            require(3 * c - 1 == (1 << (AA - A)) * cn, 'native transport')
            for s, z, ex, cy, center, debt in (
                    (t, n, A, C, c, Q), (tt, nn, AA, CC, cn, QQ)):
                D = (1 << ex) - cy - 3**s
                require((1 << ex) * (center + 1) == 3**s * (c0 + 1) + D,
                        'comparison form')
                require((1 << ex) * (z - 1) == 3**s * (m - 1) - D,
                        'actual form')
                require(0 <= debt * 3**s <= (1 << ex) * (center - 1),
                        'liability settlement from comparison mass')
            g = 1 + 8 * (ann(nn) - ann(n))
            require(QQ - Q == g and H - HH == g, 'single charge of transport')
            D = (1 << A) - C - 3**t
            DD = (1 << AA) - CC - 3**tt
            require(DD == 3 * D + (1 << A) * ((1 << (AA - A)) - 4),
                    'defect recurrence')
            previous_M, previous_Q = M, QQ
            steps += 1
        indices, tops, beta, debits = ports(path)
        for k, i in enumerate(indices):
            top = indices[tops[k]]
            V, VV = B - i, B - top
            require(V >= top - i + VV, 'climb time retained')
            require(V // 8 >= ann(path[top][1]), 'escrow exponent domination')
            require(beta[k] == top - i + (1 << (ann(path[top][1]) + 1)) - 2,
                    'cardinality escrow')
        for k, row in enumerate(debits):
            s, t = indices[k], indices[k + 1]
            require((B - s) - (B - t) == t - s, 'chart clock payment')
            require((B - s) // 8 >= (B - t) // 8, 'monotone correction')
            require(row['cumulative'] == t + beta[k + 1] - beta[0],
                    'signed debit telescoping')
        if m in (27, 41):
            values = [(B - i) + (1 << ((B - i) // 8 + 1)) - 2 - beta[k]
                      for k, i in enumerate(indices)]
            require(all(v >= 0 for v in values), 'numeric finite escrow reserve')
            require(all(values[k] - values[k + 1] >= row['debit']
                        for k, row in enumerate(debits)), 'numeric debit payment')
        charts += len(debits)
    require(steps == spec['fixture_steps'], 'fixture step count')
    return f'34 originals, {steps} native steps, {charts} chart consumers'


def word_data(word):
    A, C = 0, 0
    for a in word:
        C = 3 * C + (1 << A)
        A += a
    return len(word), A, C


def source(word):
    length, A, C = word_data(word)
    modulus = 1 << (A + 1)
    return (((1 << A) - C) * pow(3**length, -1, modulus)) % modulus


def replay(m, word):
    path = orbit(m, length=len(word))
    require([path[i + 1][2] - path[i][2] for i in range(len(word))] == list(word),
            'valuation-word realization on its fixed source')
    require(all(solvent(m, row) for row in path), 'parameterized prefix payment')
    return path


def families(spec, quick):
    z = Fraction(7, 15)
    exp_upper = sum((z**k / factorial(k) for k in range(5)), Fraction(0))
    exp_upper += (z**5 / factorial(5)) / (1 - z / 6)
    require(exp_upper < Fraction(8, 5), 'Taylor upper bound')
    require(62**5 < 8 * 41**5, 'linear-window growth inequality')
    for m in range(3, 41, 2):
        for row in orbit(m):
            if row[1] < m or 5 * row[0] > 7 * m:
                break
            require(solvent(m, row), f'small linear window: {m}, {row[0]}')
    for k in range(1, spec['renewed_burst_k_max'] + 1):
        m = ((1 << (6 * k + 2)) - 13) // 9
        word = (1, 2) + (1,) * (6 * k - 2) + (2, 2 + v2(k))
        path = replay(m, word)
        top, end = path[6 * k], path[-1]
        require(top[1] == 2 * 3**(6 * k - 2) - 1 and top[2] == 6 * k + 1,
                'renewed-burst top formula')
        require(end[1] == (3**(6 * k) - 1) // (1 << (3 + v2(k)))
                and end[2] == 6 * k + 5 + v2(k), 'renewed-burst endpoint')
        require(m >= len(word) + 2, 'renewed-burst source lower bound')
        x_top = Fraction(1 << top[2], 3**top[0])
        S_end = Fraction((1 << end[2]) * end[1], 3**end[0])
        require(S_end - m == Fraction(13, 9) - Fraction(2, 9) * x_top,
                'renewed-burst joint mass')
        for t, n, A, _ in path:
            x = Fraction(1 << A, 3**t)
            require(x <= 1 and x * n < m + Fraction(13, 9), 'burst envelope')
    for r in range(1, spec['literal_112_r_max'] + 1):
        modulus = 1 << (4 * r + 1)
        m = (-19 * pow(11, -1, modulus)) % modulus
        path = replay(m, (1, 1, 2) * r)
        require(m >= 3 * r + 2, '112 positive source lower bound')
        require((11 * m + 19) % modulus == 0, '112 source compatibility')
        for t, n, A, _ in path:
            x = Fraction(1 << A, 3**t)
            require(x <= 1 and x * n < m + Fraction(19, 11), '112 envelope')
        t, n, A, _ = path[-1]
        require(Fraction((1 << A) * n, 3**t) - m
                == Fraction(19, 11) * (1 - Fraction(16, 27)**r), '112 endpoint')
    count = steps = 0
    for ell in range(1, spec['period_blocks_max'] + 1):
        for pairs in product(((1, 2), (2, 1)), repeat=ell):
            word = tuple(a for pair in pairs for a in pair)
            _, A, C = word_data(word)
            p, q = 9**ell, 8**ell
            d = p - q
            require(A == 3 * ell and 5 * d <= C <= 7 * d, 'mixed-period carry')
            for k in spec['period_repeats']:
                whole = word * k
                m = source(whole)
                path = replay(m, whole)
                require((d * m + C) % (2 * q**k) == 0, 'period divisibility')
                require(m + 7 >= 1 << (ell * k), 'period source-bit bound')
                require(m >= 2 * ell * k + 1, 'period linear source bound')
                count += 1
                steps += len(path) - 1
    require(count == spec['period_sources'] and steps == spec['period_steps'],
            'period test specification')
    return f'19 small windows, 24 bursts, 32 literal words, {count} periods/{steps} steps'


def bound_ok(m, row, r, L, a=3, b=1):
    t, n, A, _ = row
    H = residual(m, row)
    upper = (a**L * (n + 1) - (1 << L)) // (1 << L)
    fee = L + 8 * (ann(upper) - ann(n))
    numerator = a * r + max(b, 0)
    denominator = a * r
    return ((H - fee) * a**t * r * denominator**L
            >= (1 << A) * n * (r + 1) * numerator**L)


def horizon(m, row, r, a=3, b=1):
    lo, hi = 0, min(512, 7 * r // 5) + 1
    if not bound_ok(m, row, r, 0, a, b):
        return -1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if bound_ok(m, row, r, mid, a, b):
            lo = mid
        else:
            hi = mid
    require(bound_ok(m, row, r, lo, a, b), 'binary-search lower certificate')
    if hi <= min(512, 7 * r // 5):
        require(not bound_ok(m, row, r, hi, a, b), 'binary-search upper boundary')
    return lo


def excursion(m, path, a=3, b=1):
    pos, r, count = 0, m, 0
    while pos < len(path) - 1:
        L = horizon(m, path[pos], r, a, b)
        if L < 1:
            return count, ('horizon', pos)
        end = min(pos + L, len(path) - 1)
        for i in range(pos + 1, end + 1):
            if path[i][1] < r:
                end = i
                break
        for i in range(pos + 1, end + 1):
            if not solvent(m, path[i], a):
                return count, ('endpoint', i)
        r = min(r, path[end][1])
        count += 1
        pos = end
    return count, None


def continuation(spec, quick):
    count = 0
    for m in fixtures(spec):
        c, failure = excursion(m, orbit(m))
        require(failure is None, f'continuation failure: {m}, {failure}')
        count += c
    require(count == spec['excursion_certificates'], 'certificate count')
    return f'34 original paths covered by {count} exact certificates'


def switching(spec, quick):
    depth = 12 if quick else spec['switch_depth']
    carries = [0]
    count = 0
    for r in range(1, depth + 1):
        scale = 1 << (3 * (r - 1))
        carries = [9 * C + b * scale for C in carries for b in (5, 7)]
        modulus = 1 << (3 * r + 1)
        inverse = pow(9**r, -1, modulus)
        target = 1 << (3 * r)
        m, C = min((((target - C) * inverse) % modulus, C) for C in carries)
        require(m == spec['least_mixed_sources'][r - 1], 'least mixed source')
        require(m > 0 and m % 2 and m + 7 >= 1 << r, 'finite source-bit bound')
        path = orbit(m, length=2 * r)
        vals = [path[i + 1][2] - path[i][2] for i in range(2 * r)]
        require(all(tuple(vals[i:i + 2]) in ((1, 2), (2, 1))
                    for i in range(0, 2 * r, 2)), 'least-source native word')
        require(path[-1][3] == C and path[-1][2] == 3 * r, 'least-source carry')
        for i in range(0, 2 * r, 2):
            n, nn = path[i][1], path[i + 2][1]
            y, yy = (n + 5) // 2, (nn + 5) // 2
            delta = 0 if vals[i] == 1 else 1
            require(8 * yy == 9 * y + delta and y % 8 == (0 if delta == 0 else 7),
                    'integer carry-survival conjugacy')
        count += len(carries)
    return f'{count} mixed words through {depth} blocks; source inequality only finitely checked'


def greedy(m, a=3, b=1, check_envelope=False):
    n, h, A, P = m, 9 * m, 0, 1
    for t in range(20000):
        if check_envelope:
            margin = (16 * m + 2 - t - 8 * (ann(n) - ann(m))) * P
            require(margin >= (7 * n + 3) * (1 << A), f'J envelope: {m}, {t}')
        if (a, b) == (3, 1) and n == 1:
            return t, None
        k = v2(a * n + b)
        nn = (a * n + b) >> k
        g = 1 + 8 * (ann(nn) - ann(n))
        numerator = (a * h - b) * (1 << A) - a * P * g
        denominator = 1 << (A + k)
        q = numerator // denominator
        hh = q if q % 2 else q - 1
        if hh < 1:
            return t, (n, hh)
        e = (1 << k) * hh - (a * h - b)
        eps = -(1 << A) * e - a * P * g
        require(0 <= eps < 2 * (1 << (A + k)), 'greedy rounding loss')
        old = 8 * ann(n) * a * P + a * (1 << A) * (n + h)
        new = 8 * ann(nn) * a * P + (1 << (A + k)) * (nn + hh)
        require(old - new == a * P + eps, 'greedy unit descent')
        n, h, A, P = nn, hh, A + k, a * P
    raise ArithmeticError(f'greedy cap reached: {m}')


def greedy_scan(spec, quick):
    limit = 1024 if quick else spec['greedy_scan_limit']
    longest = 0
    for m in range(3, limit, 2):
        t, failure = greedy(m, check_envelope=True)
        require(failure is None, f'greedy failure: {m}, {t}, {failure}')
        longest = max(longest, t)
    if not quick:
        require(longest == 125, 'longest scanned odd trajectory')
    return f'{(limit - 2) // 2} originals, maximum {longest} odd steps'


def rounded_E(m, row):
    t, n, A, _ = row
    x = Fraction(1 << A, 3**t)
    theta = (Fraction(4 * m, 3) - x * n) / x
    require(theta > 0, 'positive rounded real comparison')
    z = (theta - 1) / 2
    c = 2 * (-(-z.numerator // z.denominator)) + 1
    require(c >= 1 and c % 2 and 0 <= c - theta < 2, 'odd upper rounding')
    return x * (c - theta), c


def counterexamples(spec, quick):
    witness = spec['fixed_window']
    m = witness['original']
    path = orbit(m)
    _, _, _, rows = ports(path)
    row = next(r for r in rows if r['time'] == witness['time'])
    for name in ('time', 'port', 'landing', 'top', 'top_time', 'top_A', 'debit', 'cumulative'):
        require(row[name] == witness[name], f'fixed-window witness: {name}')
    K = m.bit_length() + 3
    bank = 2 * 3**K + K
    require(bank == witness['bank'] < row['debit'] < row['cumulative'],
            'false fixed-window bank')
    for original in fixtures(spec):
        _, _, _, debits = ports(orbit(original))
        kk = original.bit_length() + 3
        for d in debits:
            if d['top_A'] + 1 <= kk:
                require(d['top'] < 3**kk and d['cumulative'] < 2 * 3**kk + kk,
                        'surviving initial compatibility window')
    path = orbit(27)
    require(path[26][1:3] == (1079, 36) and 27 * 2**36 < 3**26,
            'false clock lower price')
    Es = [rounded_E(27, path[t])[0] for t in (1, 2, 6, 7)]
    require(Es[0] - Es[1] == Fraction(-4, 3), 'first rounding sign')
    require(Es[3] - Es[2] == Fraction(-256, 2187), 'opposite rounding sign')
    _, _, _, rows = ports(path)
    require(next(r for r in rows if r['time'] == 1)['debit'] == 197
            and next(r for r in rows if r['time'] == 6)['debit'] == 3,
            'positive debits at both rounding witnesses')
    fd = spec['first_descent']
    p = orbit(fd['original'])
    t = next(i for i in range(1, len(p)) if p[i][1] < fd['original'])
    require(t == fd['time'] and p[t][1] == fd['endpoint'], 'first-descent witness')
    require([p[i + 1][2] - p[i][2] for i in range(t)] == fd['word'],
            'first-descent word')
    B = lambda n: 10 * n + 8 * ann(n)
    require(B(63) == 670 and t + B(61) == 684 > B(63), 'false reset transfer')
    require(residual(63, p[t]) == 596, 'carried original reserve')
    block = spec['interrupted_blocks']
    p = orbit(block['original'])
    for t, n, nn in zip(block['times'], block['initials'], block['endpoints']):
        require((p[t][1], p[t + 2][1]) == (n, nn), 'interrupted block endpoints')
        vals = (p[t + 1][2] - p[t][2], p[t + 2][2] - p[t + 1][2])
        require(vals in ((1, 2), (2, 1)), 'interrupted block realization')
    require(block['original'] + 7 < 1 << len(block['times']),
            'false interrupted source coupon')
    return 'fixed-window, clock, both rounding signs, first-descent reset, interrupted coupon'


def controls(spec, quick):
    for control in spec['controls']:
        a, b, m = control['a'], control['b'], control['original']
        path = orbit(m, a, b, length=500)
        end = next(i for i in range(1, len(path)) if path[i][1] == m)
        t, n, A, C = path[end]
        require((1 << A) - C - a**t == control['D'], 'nonzero control lap defect')
        fail = next(i for i, row in enumerate(path) if not solvent(m, row, a))
        require(fail == control['net_fail'], 'native control net-bank failure')
        t, failure = greedy(m, a, b)
        require(failure is not None and t == control['greedy_fail'],
                'native control greedy failure')
        _, failure = excursion(m, path, a, b)
        require(failure == ('horizon', control['EC_fail']), 'native control EC failure')
        if a == 3 and b == -1:
            lap_sum = sum((Fraction(1 << ex, a**s) for s, _, ex, _ in path[:end]),
                          Fraction(0))
            contraction = Fraction(1 << A, a**end)
            total = lap_sum / (1 - contraction)
            require(4 * total - 2 == (58 if m == 5 else 202),
                    'minus-cycle finite variation upper bound')
    return 'four repeated native cycles exhaust every tested finite-bank supplier'
