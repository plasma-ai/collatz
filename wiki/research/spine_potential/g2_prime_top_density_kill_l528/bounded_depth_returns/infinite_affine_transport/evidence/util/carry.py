"""Exact finite checks for paid entries, signed carries and L9395--L9399.

No scratch input or cached result is read. All arithmetic is integral or
rational. A cycle cap is a failure; it is never treated as convergence.
The infinite implications are proved in the corresponding claim pages.
"""

from fractions import Fraction as F

from .expansion import SEED


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def v2(x):
    require(x != 0, 'valuation of zero')
    x = abs(x)
    return (x & -x).bit_length() - 1


def orbit(n, cap=20000):
    values, seen, counts = [], {}, [0]
    while n not in seen:
        require(len(values) < cap, 'ordinary orbit cap exhausted')
        seen[n] = len(values)
        values.append(n)
        counts.append(counts[-1] + n % 2)
        n = step(n)
    start = seen[n]
    period = len(values) - start
    depths = [v2(x + 1) for x in values]
    env = [0] * len(values)
    for t in range(start, len(values)):
        env[t] = max(
            3 * depths[start + (t - start + s) % period] - 2 * s
            for s in range(period)
        )
    for t in range(start - 1, -1, -1):
        env[t] = max(3 * depths[t], env[t + 1] - 2)
    return values, start, period, counts, env


def cycle_index(o, t):
    return t if t < len(o[0]) else o[1] + (t - o[1]) % o[2]


def at(o, t):
    return o[0][cycle_index(o, t)]


def odd_count(o, t):
    if t < len(o[3]):
        return o[3][t]
    cycles, rest = divmod(t - o[1], o[2])
    return (
        o[3][o[1]]
        + cycles * (o[3][o[1] + o[2]] - o[3][o[1]])
        + o[3][o[1] + rest] - o[3][o[1]]
    )


def pair_rows(n, m, shift=0):
    ox, oy = orbit(n), orbit(m)
    require(ox[2] == oy[2] == 2, 'named witnesses must reach the ordinary cycle')
    rows = []
    # Two complete periods after both preperiods retain ages at the junction.
    end = max(len(ox[0]) - shift, len(oy[0])) + 4
    for t in range(end):
        x, y = at(ox, t + shift), at(oy, t)
        k = odd_count(ox, t + shift) - odd_count(oy, t)
        rows.append({
            't': t, 'x': x, 'y': y, 'k': k,
            'net_k': k - odd_count(ox, shift),
            'R': F(3) ** k * (y + 1) - x,
            'Dx': ox[4][cycle_index(ox, t + shift)],
            'Dy': oy[4][cycle_index(oy, t)],
        })
    return rows


def literal(n, m, length):
    rows = []
    x, y, k = n, m, 0
    for _ in range(length + 1):
        rows.append((x, y, k, F(3) ** k * (y + 1) - x))
        k += x % 2 - y % 2
        x, y = step(x), step(y)
    return rows


def word_pair(rows):
    return (
        ''.join(str(r[0] % 2) for r in rows[:-1]),
        ''.join(str(r[1] % 2) for r in rows[:-1]),
    )


def constants(word, shifted=False):
    p, c = 1, 0
    for t, bit in enumerate(word):
        e = int(bit)
        p *= 3**e
        c = 3**e * c + (1 - e if shifted else e) * 2**t
    return p, c, 2**len(word)


def profile(word):
    age, depth, env = [0] * len(word), [0] * len(word), [0] * len(word)
    run = 0
    for t, bit in enumerate(word):
        age[t] = run if bit else 0
        run = run + 1 if bit else 0
    run = bound = 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] else 0
        depth[t] = run
        bound = max(3 * run, bound - 2)
        env[t] = bound
    return age, depth, env


def end_statistics(rows):
    age = end_h = forward = gap = 0
    for row in rows:
        if row['x'] % 2 == 0 and row['y'] % 2:
            end_h = max(end_h, min(age + 1, v2(row['y'] + 1)))
            forward = max(forward, v2(row['y'] + 1))
        gap = max(gap, row['Dy'] - row['Dx'])
        age = age + 1 if row['y'] % 2 else 0
    require(all(r['Dy'] <= r['Dx'] + 8 * end_h for r in rows),
            'ordinary end-insertion envelope')
    return end_h, forward, gap


def check_depth(checker):
    tapes = [tuple((k >> t) & 1 for t in range(8)) for k in range(256)]
    profiles = [profile(w) for w in tapes]
    checked = 0
    for i, e in enumerate(tapes):
        for j, delta in enumerate(tapes):
            age, depth, dy = profiles[j]
            dx = profiles[i][2]
            ins = [t for t in range(8) if not e[t] and delta[t]]
            h = max((min(age[t] + 1, depth[t]) for t in ins), default=0)
            require(all(dy[t] <= dx[t] + 8 * h for t in range(8)),
                    'finite end-insertion bound')
            hb = max((age[t] for t in ins), default=-1)
            require(all(dy[t] <= dx[t] + 5 * (hb + 1) for t in range(8)),
                    'finite causal insertion bound')
            checked += 1
    for h in range(1, 17):
        e = (0,) * h + (1,) * (2 * h) + (0,) * h
        delta = (1,) * (4 * h)
        age, depth, dy = profile(delta)
        guard = max(min(age[t] + 1, depth[t]) for t in range(4 * h) if not e[t])
        require(guard == h and dy[0] - profile(e)[2][0] == 8 * h, 'sharpness')
    checker.check('all 65536 length-eight tape pairs and sixteen sharp controls',
                  checked == 65536)
    witnesses = {}
    for name, n, m, shift in (
        ('W', 8 * SEED - 1, 7 * SEED - 1, 3),
        ('one', 4845615, 4239913, 3),
        ('111', 8 * 2373161742373568006 - 1,
         7 * 2373161742373568006 - 1, 3),
        ('entry27', 27, 23, 3),
        ('phase37', 2**37 - 5, 2**37 - 7, 0),
    ):
        witnesses[name] = end_statistics(pair_rows(n, m, shift))
    checker.check(
        'complete ordinary witnesses include future tails beyond finite renewals',
        witnesses == {
            'W': (6, 12, 35), 'one': (5, 10, 26), '111': (4, 6, 18),
            'entry27': (1, 1, 3), 'phase37': (3, 6, 15),
        },
        repr(witnesses),
    )
    return witnesses


def check_entries(checker):
    count = 0
    for n in range(3, 40003, 4):
        m = 7 * (n + 1) // 8 - 1
        x, q = n, 1
        for _ in range(3):
            q *= 3 ** (x % 2)
            x = step(x)
        k, residue = divmod(n, 8)
        expected = (9 * k + 4, 7 * k + 2, 9, -8) if residue == 3 else (
            27 * k + 26, 7 * k + 6, 27, 0
        )
        require((x, m, q, q * (m + 1) - 7 * (x + 1)) == expected,
                'two-strip entry')
        require(0 < m < n, 'proper payment')
        count += 1
    for n in range(3, 1000, 2):
        r, u = v2(n + 1), (n + 1) >> v2(n + 1)
        rows = literal(n, n - 1, r + 2)
        x, y, k, _ = rows[-1]
        if 3**r * u % 4 == 1:
            require(x == y == (3**r * u - 1) // 4, 'adjacent capture')
        else:
            v = (3**(r - 1) * u - 1) // 4
            require((x, y, k) == (9 * v + 2, v, 2), 'adjacent reset')
            require((n + 1) * 3**(r - 1) == 2**r * (4 * v + 1),
                    'reset original price')
    for k in range(100):
        n = 16 * k + 3
        rows = literal(n, n - 1, 4)
        require(word_pair(rows) == ('1100', '0101'), 'fixed-offset merger cylinder')
        require(rows[-1][0] == rows[-1][1] == (9 * n + 5) // 16,
                'fixed-offset merger value')
    row = pair_rows(27, 23, 3)[6]
    q = 3 ** row['k']
    checker.check('proper entries cover 10000 eligible original residues',
                  count == 10000)
    checker.check('two-strip budget is not a future invariant',
                  (row['x'], row['y'], q, q * (row['y'] + 1)
                   - 7 * (row['x'] + 1)) == (121, 10, 81, 37))
    rows = pair_rows(111, 110)
    first = next(r for r in rows[1:] if r['k'] == 0)
    checker.check('adjacent first zero-level return can reverse order',
                  (first['t'], first['x'], first['y']) == (23, 577, 593)
                  and min(r['x'] for r in rows[:24]) == 111
                  and rows[30]['k'] == -1
                  and next(r['t'] for r in rows if r['x'] < 111) == 31)
    return {'two_strip_inputs': count, 'adjacent_inputs': 499,
            'first_return': (first['t'], first['x'], first['y'])}


def check_bursts(checker):
    transitions = 0
    largest = None
    for length in range(2, 97):
        for s in (1, 3, 5):
            n = 2**(length + 4) * s - 5
            rows = literal(n, n - 1, length + 4)
            require(rows[4][:3] == (27 * 2**length * s - 7,
                                   3 * 2**length * s - 1, 2), 'reset payment')
            middle = 0
            for j, (x, y, _k, carry) in enumerate(rows[4:-1]):
                require(y % 2 == 1 and carry == (7, 10, 5)[j % 3],
                        'native carry cycle')
                require(x % 2 == (1, 0, 1)[j % 3], 'literal signed source phase')
                if not x % 2:
                    middle = max(middle, min(j + 1, length - j))
                transitions += 1
            require(rows[-1][1] % 2 == 0 and 2 * middle >= length - 2,
                    'run ends and has a deep middle insertion')
            for t, row in enumerate(rows):
                a, b = divmod(t, 3)
                p = F(9, 8)**a * (F(1), F(3, 2), F(9, 4))[b]
                require(row[0] == p * (n + 5) - (5, 7, 10)[b]
                        and row[0] >= n, 'full original floor')
            if length == 96 and s == 1:
                largest = (rows[-1][2], middle)
    checker.check('paid native bursts retain all 13965 literal transitions',
                  transitions == 13965 and largest == (-30, 47))
    for a, b, cycle in (
        (3, 1, (1, 2)), (3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2))
    ):
        require(all(step(x, a, b) == cycle[(i + 1) % len(cycle)]
                    for i, x in enumerate(cycle)), 'native map control')
    checker.check('positive ternary, signed ternary and quinary native cycles', True)
    return {'burst_transitions': transitions, 'length96_endpoint': largest}


def check_repayment(checker):
    prefixes = cleared = 0
    for length in range(9, 97):
        n = 2**(length + 4) - 5
        x, y, k0, r0 = literal(n, n - 1, length + 4)[-1]
        require(k0 < 0 and r0.denominator == 1, 'integral negative-level start')
        a = b = c = deposit = 0
        for j in range(1, 65):
            e, delta = x % 2, y % 2
            c = 3**e * c + e * 2**(j - 1)
            deposit = 3**delta * deposit + (1 - delta) * 2**(j - 1)
            a += e
            b += delta
            x, y = step(x), step(y)
            k = k0 + a - b
            r = F(3)**k * (y + 1) - x
            require(r == (3**a * r0 - c + F(3)**k * deposit) / 2**j,
                    'exact repayment identity')
            require(deposit <= 3**b * (2**(j - b) - 1)
                    and deposit <= 3**(j - 1), 'word deposit bounds')
            if k < 0:
                require((r.denominator == 1) == (deposit % 3**(-k) == 0),
                        'integral return iff ternary repayment')
                if deposit and r.denominator == 1:
                    require(j >= 1 - k, 'repayment length cost')
                    cleared += 1
            prefixes += 1
    n = 2**29 - 5
    rows = literal(n, n - 1, 41)
    u, v = word_pair(rows[29:])
    checker.check(
        'one paid twelve-clock negative-level repayment past original precision',
        rows[29] == (3486784391, 2541865828328, -6, F(10))
        and (u, v) == ('111010000110', '000100111111')
        and constants(u) == (729, 3217, 4096)
        and constants(v, shifted=True) == (2187, 50301, 4096)
        and rows[41] == (620572711, 1357192521143, -7, F(1))
        and min(r[0] for r in rows) == n,
    )
    full = pair_rows(n, n - 1)
    checker.check('repayment witness retains full envelopes and later original descent',
                  (full[41]['Dx'], full[41]['Dy']) == (9, 9)
                  and next(r['t'] for r in full if r['x'] < n) == 50)
    control = literal(24571, 24570, 15)
    checker.check('literal denominator clearance can return carry five',
                  control[13:] == [
                      (59042, 177146, -1, F(7)),
                      (29521, 88573, -1, F(11, 3)),
                      (44282, 132860, -1, F(5)),
                  ] and min(r[0] for r in control) == 24571)
    checker.check('all declared repayment prefixes and nonzero deposit returns',
                  (prefixes, cleared) == (5632, 145))
    return {'prefixes': prefixes, 'nonzero_deposit_returns': cleared,
            'paid_words': (u, v)}


def check_phase(checker):
    count = 0
    for n in range(3, 40003, 4):
        h0 = n + 5
        a, r = divmod(v2(h0), 3)
        h = 9**a * h0 // 8**a
        u, v = (('0', '0'), ('10', '11'), ('111', '100'))[r]
        rows = literal(n, n - 2, 3 * a + len(u))
        require(word_pair(rows) == ('110' * a + u, '101' * a + v),
                'phase entry words')
        if r == 0:
            x = (h - 5) // 2
            target = (x, x - 1, 0, F(0))
        elif r == 1:
            x = (3 * h - 14) // 4
            target = (x, 3 * x - 4, -1, F(-1))
        else:
            z = (3 * h - 20) // 8
            target = (9 * z + 8, z, 2, F(1))
        require(rows[-1] == target and all(row[3] <= 1 for row in rows),
                'phase entry exits and amplitude')
        count += 1
    u, v = '1001110', '1101100'
    require(constants(u) == (81, 179, 128)
            and constants(v) == (81, 85, 128), 'phase bridge constants')
    for residue in range(128):
        h = 256 + residue
        require((word_pair(literal(h - 5, h - 7, 7)) == (u, v))
                == (residue == 66), 'exact simultaneous bridge guard')
    for unit in range(100):
        h = 66 + 128 * unit
        row = literal(h - 5, h - 7, 7)[-1]
        require(row[:3] == (45 + 81 * unit - 5, 45 + 81 * unit - 7, 0),
                'bridge return map')
    macros = 0
    for a in (1, 2, 4, 8, 9, 12, 20):
        for unit in (0, 1, 3, 17, 101):
            reduced = (66 * pow(9**a, -1, 128)) % 128 + 128 * unit
            h0 = 8**a * reduced
            n = h0 - 5
            rows = literal(n, n - 2, 3 * a + 7)
            require(word_pair(rows) == ('110' * a + u, '101' * a + v),
                    'actual returned guard includes the odd multiplier')
            require(rows[-1][0] + 5 == (81 * 9**a * reduced + 414) // 128,
                    'paid macro return')
            if a >= 9:
                require(min(row[0] for row in rows) == n, 'macro original floor')
            macros += 1
    n = 2**37 - 5
    full = pair_rows(n, n - 2)
    checker.check(
        'one original replenishes nine binary bits after clock 37',
        (full[43]['x'], full[43]['y']) == (357449882107, 357449882105)
        and [v2(full[t]['x'] + 5) for t in (43, 46, 49, 52)] == [9, 6, 3, 0]
        and min(row['x'] for row in full[:44]) == n
        and next(row['t'] for row in full if row['x'] < n) == 54,
    )
    n = 2**29 - 5
    merge = literal(n, n - 2, 42)
    checker.check('the complementary fixed payment really merges before descent',
                  merge[42][0] == merge[42][1] == 930859067
                  and merge[30][:2] == (5230176587, 581130731)
                  and min(row[0] for row in merge) == n)
    checker.check('a carry-one phase pole is not an invariant',
                  literal(27, 25, 9)[-1] == (121, 13, 2, F(5)))
    checker.check('declared phase entries and guarded macros completed',
                  count == 10000 and macros == 35)
    return {'entries': count, 'macros': macros, 'renewal_clock': 43}


def check_scope_controls(checker):
    # Ordinary difference identities, with both native control maps retained.
    count = 0
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for n in range(2, 97):
            for m in range(1, n):
                x, y = n, m
                for _ in range(24):
                    if x == y:
                        break
                    e, delta = x % 2, y % 2
                    xn, yn = step(x, a, b), step(y, a, b)
                    if e == delta:
                        require(2 * (xn - yn) == a**e * (x - y)
                                and v2(xn - yn) == v2(x - y) - 1,
                                'same-bit binary payment')
                    else:
                        numerator = a * x - y + b if e else x - a * y - b
                        require(2 * (xn - yn) == numerator, 'mismatch renewal')
                    x, y = xn, yn
                    count += 1
    checker.check('all 300021 selected literal ledger transitions include controls',
                  count == 300021)
    for length in range(1, 9):
        for m in range(1, 25):
            rows = literal(m + 2**length, m, length)
            require(all(row[0] % 2 == row[1] % 2 for row in rows[:-1])
                    and rows[-1][0] % 2 != rows[-1][1] % 2,
                    'proper lower output pays exactly its initial binary credit')
    checker.check('192 positive lower-output changing-start controls', True)
    u, v = '0101101101100101111', '0111110110111010100'
    mismatch = [(int(e), int(d)) for e, d in zip(u, v) if e != d]
    checker.check('selected mismatch density differs from ambient density',
                  len(mismatch) == 12
                  and sum(e for e, _ in mismatch) == 6
                  and u.count('1') == v.count('1') == 12)
    w = pair_rows(8 * SEED - 1, 7 * SEED - 1, 3)
    maps = []
    for lo, hi in ((372, 376), (376, 403)):
        require(w[lo]['net_k'] == w[hi]['net_k'] == 0, 'vertical endpoints')
        u = ''.join(str(row['x'] % 2) for row in w[lo:hi])
        v = ''.join(str(row['y'] % 2) for row in w[lo:hi])
        pu, cu, den = constants(u)
        pv, cv, denv = constants(v)
        require(pu == pv and den == denv, 'vertical word counts')
        b0 = w[lo]['y'] - w[lo]['x']
        b1 = w[hi]['y'] - w[hi]['x']
        require(den * b1 == pu * b0 + cv - cu, 'changing-intercept return')
        maps.append((pu, cv - cu, den))
    checker.check('same paid post-grammar path retains expanding and contracting returns',
                  maps == [(27, -19, 16), (1594323, 634354061, 134217728)])
    small = pair_rows(4845615, 4239913, 3)
    for lo, hi, expected in (
        (22, 24, ('10', '01', 3, 1, 4)),
        (26, 28, ('10', '01', 3, 1, 4)),
        (31, 34, ('001', '100', 3, -3, 8)),
    ):
        u = ''.join(str(row['x'] % 2) for row in small[lo:hi])
        v = ''.join(str(row['y'] % 2) for row in small[lo:hi])
        p, c, den = constants(u)
        pv, cv, _ = constants(v)
        require((u, v, p, cv - c, den) == expected and p == pv
                and small[lo]['net_k'] == small[hi]['net_k'] == 0,
                'smaller paid vertical continuation')
        require(den * (small[hi]['y'] - small[hi]['x'])
                == p * (small[lo]['y'] - small[lo]['x']) + cv - c,
                'smaller vertical map')
    bank = [pair_rows(27, m)[45] for m in range(1, 27)]
    checker.check('complete n=27 checkpoint bank retains its exact limited failure',
                  bank[0]['Dx'] == 0
                  and min(row['k'] for row in bank) == 10
                  and min(F(3)**row['k'] * F(row['y'] + 1, row['x'] + 1)
                          for row in bank) == F(729, 19)
                  and next(t for t, x in enumerate(orbit(27)[0]) if x < 27) == 59)
    order = pair_rows(507, 504)
    row = order[9]
    checker.check('unit-level source order need not persist',
                  (row['x'], row['y'], row['k'], row['Dx'], row['Dy'])
                  == (724, 728, 0, 0, 0)
                  and min(r['x'] for r in order[:10]) == 507
                  and next(r['t'] for r in order if r['x'] < 507) == 10)
    # Retain the exact open block-family challenge without extrapolation.
    blocks = [(word, constants(word)) for word in ('1101110', '1110110')]
    checker.check('GE_bin block maps and growth factor',
                  blocks == [('1101110', (243, 287, 128)),
                             ('1110110', (243, 251, 128))]
                  and 243 > 128)
    for word, residue in (('1101110', 91), ('1110110', 39)):
        for r in range(128):
            x, bits = 256 + r, ''
            for _ in range(7):
                bits += str(x % 2)
                x = step(x)
            require((bits == word) == (r == residue), 'GE_bin exact cylinder')
    for u, _ in blocks:
        for v, _ in blocks:
            bits = tuple(map(int, u + v))
            _, depths, envelopes = profile(bits)
            require(max(depths) == 3 and max(envelopes) == 9
                    and all(any(depths[t] == 3 and envelopes[t] == 9
                                for t in range(start, start + 7))
                            for start in (0, 7)),
                    'GE_bin finite junction depths and pd clocks')
    checker.check('GE_bin guards and all four adjacent block junctions', True)
    return {'ledger_transitions': count, 'vertical_maps': maps, 'GE_bin': blocks}


def check_all(checker):
    return {
        'depth': check_depth(checker),
        'entries': check_entries(checker),
        'bursts': check_bursts(checker),
        'repayment': check_repayment(checker),
        'phase': check_phase(checker),
        'scope_controls': check_scope_controls(checker),
    }
