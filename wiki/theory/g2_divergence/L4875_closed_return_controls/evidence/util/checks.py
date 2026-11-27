"""Finite witnesses reconstructed from exact words, without search caches."""

from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def pair_step(a, b, e):
    f = (b + e) % 2
    an = a + f - e
    k = f + min(a, 0) - min(an, 0)
    num = 3**k * b + 3**max(-an, 0) * f - 3**max(an, 0) * e
    require(num % 2 == 0, 'paired integrality')
    return an, num // 2, f


def read(a, b, word):
    states, inputs = [(a, b)], ''
    for e in map(int, word):
        a, b, f = pair_step(a, b, e)
        inputs += str(f)
        states.append((a, b))
    return states, inputs


def carry(word):
    c = s = 0
    for t, e in enumerate(map(int, word)):
        c = 3**e * c + e * 2**t
        s += e
    return s, c


def residue(word):
    s, c = carry(word)
    modulus = 2**len(word)
    r = -c * pow(3**s, -1, modulus) % modulus
    return r or modulus


def multiplier_minimum(word):
    current = minimum = Fraction(1)
    for e in map(int, word):
        current *= Fraction(3**e, 2)
        minimum = min(minimum, current)
    return current, minimum


def replay(n, word):
    x = minimum = n
    for e in map(int, word):
        require(x % 2 == e, 'original input parity')
        x = step(x)
        minimum = min(minimum, x)
    return x, minimum


def paired_history(n, cap=10000):
    x, y, a = step(n), (n - 1) // 2, 1
    states, seen = [], {}
    for _ in range(cap):
        key = x, y, a
        if key in seen:
            return states, seen[key]
        seen[key] = len(states)
        states.append(key)
        a += x % 2 - y % 2
        x, y = step(x), step(y)
    raise ValueError('complete pair was not certified')


def complete_depth(states, tail, coordinate, cut):
    # Every later phase copy has the same depth and a larger time penalty.
    future = states + states[tail:]
    return max(3 * (((row[coordinate] + 1) & -(row[coordinate] + 1)).bit_length() - 1)
               - 2 * (t - cut) for t, row in enumerate(future) if t >= cut)


def closed_ordinary_excursion():
    clearing = '01011011101101110111100111'
    z = Fraction(1, 3**18) - 7
    for e in map(int, clearing):
        require(z.denominator != 1, 'proper clearing prefix nonintegral')
        require(z.numerator % 2 == e, 'rational clearing parity')
        z = (3 * z + 1) / 2 if e else z / 2
    require(z == -3 and clearing.count('1') == 18, 'first integer clearing')
    u = '11' + '011' * 19 + '01' + clearing + '010'
    v = '00' + '1' * 59 + '0' * 26 + '100'
    states, inputs = read(0, -1, v)
    require(inputs == u and states[-1] == (0, -1), 'complete same-state return')
    require(len(u) == len(v) == 90 and u.count('1') == v.count('1') == 60,
            'closed word signatures')
    require(max(map(len, u.split('0'))) == 4 and max(map(len, v.split('0'))) == 59,
            'closed run lengths')
    require(carry(u)[1] - carry(v)[1] == 3**60 - 2**90, 'return carry difference')
    require(multiplier_minimum(u) == (Fraction(3**60, 2**90), Fraction(1)),
            'whole excursion homogeneous floor')
    prefix = '1' * 10 + '011000'
    out_prefix = '1' * 9 + '001101'
    pstates, pin = read(1, 2, out_prefix)
    require('1' + pin == prefix and pstates[-1] == (0, -1), 'ordinary guard')
    n = residue(prefix + u)
    require(n == 19890039471474850251003110276095, 'retained original residue')
    endpoint, minimum = replay(n, prefix + u)
    require(endpoint == 5523144992808465576183590665185112 and minimum == n,
            'whole original floor and endpoint')
    hist, tail = paired_history(n)
    require((tail, len(hist) - tail) == (630, 2), 'certified transient and period')
    require(''.join(str(y % 2) for _, y, _ in hist[:105]) == out_prefix + v,
            'companion full prefix replay')
    for t in (15, 105):
        x, y, a = hist[t]
        require(a == 0 and x == y - 1, 'actual closed unit endpoints')
    dx = complete_depth(hist, tail, 0, 15)
    dy = complete_depth(hist, tail, 1, 15)
    require((dx, dy) == (6, 173), 'complete, periodic-tail envelopes')
    return {'original': n, 'complete_envelopes': (dx, dy), 'tail': tail}


def delay_family():
    entry, repeat, exit_word = '10101011010001001', '101', '00000011'
    entry_states, entry_in = read(0, -1, entry)
    repeat_states, repeat_in = read(1, 16, repeat)
    exit_states, exit_in = read(1, 16, exit_word)
    require(entry_in == '00000001111111110' and entry_states[-1] == (1, 16),
            'entry transition')
    require(repeat_in == '110' and repeat_states[-1] == (1, 16), 'repeat transition')
    require(exit_in == '00001000' and exit_states[-1] == (0, -1), 'exit transition')
    bank = set(entry_states + repeat_states + exit_states)
    require(len(bank) == 25 and (min(a for a, _ in bank), max(a for a, _ in bank)) == (-4, 2),
            'complete finite state bank')
    entry_visits = [t for t, (a, _) in enumerate(entry_states) if a == 0]
    exit_visits = [t for t, (a, _) in enumerate(exit_states) if a == 0]
    require(entry_visits == [0, 13, 14] and exit_visits == [8], 'exact visit lists')
    require(multiplier_minimum(entry_in)[1] == Fraction(1, 128), 'entry floor')
    require(multiplier_minimum(exit_in)[1] == Fraction(3, 256), 'exit floor')
    require(multiplier_minimum(repeat_in) == (Fraction(9, 8), Fraction(1)), 'repeat floor')
    prefix = '1' * 21 + '011000'
    for k in (0, 1, 10, 100):
        out = entry + repeat * k + exit_word
        states, inp = read(0, -1, out)
        require(states[-1] == (0, -1), 'delay closure')
        require(len(out) == len(inp) == 25 + 3 * k, 'delay lengths')
        require(inp.count('1') == out.count('1') == 10 + 2 * k, 'delay weights')
        visits = [t for t, (a, _) in enumerate(states) if a == 0]
        if k:
            require(max(y - x for x, y in zip(visits, visits[1:])) == 3 * k + 11,
                    'raw lag-zero gap')
        require(max(map(len, inp.split('0'))) == 9 and max(map(len, out.split('0'))) == 2,
                'within-block runs')
        require(max(map(len, (out + out).split('0'))) == 3, 'boundary output run')
        require(multiplier_minimum(prefix + inp)[1] == 1, 'guarded homogeneous floor')
        n = residue(prefix + inp)
        require(replay(n, prefix + inp)[1] == n, 'finite ordinary floor')
        x, y, a = step(n), (n - 1) // 2, 1
        for _ in range(len(prefix) - 1):
            a += x % 2 - y % 2
            x, y = step(x), step(y)
        require(a == 0 and x == y - 1, 'ordinary entry reset')
        for e in map(int, out):
            require(y % 2 == e, 'same-source output word')
            a += x % 2 - y % 2
            x, y = step(x), step(y)
        require(a == 0 and x == y - 1, 'ordinary exit reset')
    return {'states': len(bank), 'entry_visits': entry_visits, 'exit_visits': exit_visits}
