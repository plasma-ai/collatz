"""Exact finite checks; the quantified arguments are in the linked proofs."""

def need(ok, detail):
    if not ok:
        raise ValueError(detail)

def verify():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    from math import gcd
    from pathlib import Path
    import json
    P, Q = (243, 128)
    B = (287, 251)
    C = (91, 39)
    W = ('1101110', '1110110')

    def source(word):
        dep = 0
        for k, bit in enumerate(word):
            dep = P * dep + Q ** k * B[bit]
        return -dep * pow(P ** len(word), -1, Q ** len(word)) % Q ** len(word)

    def orbit(n, word):
        xs = [n]
        for bit in word:
            need(xs[-1] % Q == C[bit], 'xs[-1] % Q == C[bit]')
            xs.append((P * xs[-1] + B[bit]) // Q)
        return xs

    def valuation(n, p):
        need(n != 0, 'n != 0')
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    identities = futures = pasts = 0
    for length in range(3, 11):
        for word in product((0, 1), repeat=length):
            n = source(word)
            xs = orbit(n, word)
            for k in range(1, length - 1):
                x, xp = xs[k:k + 2]
                need(x % 36 == xp % 36 == 31, 'x % 36 == xp % 36 == 31')
                u, up = ((x - 31) // 36, (xp - 31) // 36)
                v, vp = (u + 1, up + 1)
                z, zp = (115 * u + 106, 115 * up + 106)
                eps = 1 - word[k]
                need(Q * up - P * u == 106 + eps, 'Q * up - P * u == 106 + eps')
                need(up == (P * u + Q - 1) // Q, 'up == (P * u + Q - 1) // Q')
                need(Q * vp - P * v == -9 + eps, 'Q * vp - P * v == -9 + eps')
                need(vp == P * v // Q, 'vp == P * v // Q')
                need(Q * zp - P * z == 115 * eps, 'Q * zp - P * z == 115 * eps')
                need(z % Q == -eps % Q, 'z % Q == -eps % Q')
                need(zp + eps == F(P, Q) * (z + eps), 'zp + eps == F(P, Q) * (z + eps)')
                identities += 1
                r = 1
                while k + r < length and word[k + r] == word[k]:
                    r += 1
                if k + r < length:
                    need(valuation(z + eps, 2) == 7 * r, 'valuation(z + eps, 2) == 7 * r')
                    futures += 1
                if k > 1:
                    eprev = 1 - word[k - 1]
                    r = 1
                    while k - r - 1 >= 1 and word[k - r - 1] == word[k - 1]:
                        r += 1
                    if k - r - 1 >= 1:
                        need(valuation(z + eprev, 3) == 5 * r, 'valuation(z + eprev, 3) == 5 * r')
                        pasts += 1
    n = 9197231643956315
    word = tuple(map(int, '010011010'))
    xs = orbit(n, word)
    for k in (1, 8, 9):
        x = xs[k]
        need((x - 31) % 36 == 0, '(x - 31) % 36 == 0')
        u, z = ((x - 31) // 36, (115 * x + 251) // 36)
    scalar = F(P - Q, 36 * Q)
    need(F(1, Q) < F(2, P) < F(1, P - Q), 'F(1, Q) < F(2, P) < F(1, P - Q)')
    need(scalar == F(115, 4608), 'scalar == F(115, 4608)')
    cycle = []
    a = 1
    while a not in cycle:
        cycle.append(a)
        a = P * a % (Q - 1)
    need(a == 1 and len(cycle) == 126 and (set(cycle) == set(range(1, 127))), 'a == 1 and len(cycle) == 126 and (set(cycle) == set(range(1, 127)))')
    period = 1
    while pow(Q, period, 115) != 1:
        period += 1
    for j in range(4):
        k = 1 + period * j
        r = source((0,) * k)
        dst = (P * r + B[0]) // Q
        scale = Q ** (k - 1)
        low, top = (r % scale, r // scale)
        need(top == (91 if j == 0 else 93), 'top == (91 if j == 0 else 93)')
        need(dst == low + (top + 84 - Q) * scale + Q * scale, 'dst == low + (top + 84 - Q) * scale + Q * scale')
        need((115 * r + 287) // Q ** k == 84, '(115 * r + 287) // Q ** k == 84')
        need(r % 115 == (91 + 59 * j) % 115, 'r % 115 == (91 + 59 * j) % 115')
        high = r
        while high:
            high, digit = divmod(high, Q)
            need(1 <= digit <= 126, '1 <= digit <= 126')
    t = (pow(Q, 44, 115 ** 2) - 1) // 115 % 115
    phase_increment = 84 * Q * t % 115
    need(gcd(phase_increment, 115) == 1, 'gcd(phase_increment, 115) == 1')
    need({(91 + j * phase_increment) % 115 for j in range(115)} == set(range(115)), '{(91 + j * phase_increment) % 115 for j in range(115)} == set(range(115))')
    need(gcd(84 - 37, 115) == 1, 'gcd(84 - 37, 115) == 1')
    lam = F(Q, P)
    spread = 2 * (1 - lam ** 2) / P
    need(spread > F(1, P), 'spread > F(1, P)')
    z1 = (115 * xs[1] + 251) // 36
    z2 = (115 * xs[2] + 251) // 36
    a1, a2 = (z1 // Q, (z2 + 1) // Q ** 2)
    need(Q ** 2 * a2 == P * a1 + 1, 'Q ** 2 * a2 == P * a1 + 1')
    need(a2 < a1, 'a2 < a1')

    def native(word, multiplier, sign):
        a, b = (1, 0)
        for k, bit in enumerate(word):
            if bit == '1':
                a *= multiplier
                b = multiplier * b + sign * 2 ** k
        mod = 2 ** len(word)
        return (a, b, -b * pow(a, -1, mod) % mod)
    need(native('110', 3, -1)[:2] == (9, -5), "native('110', 3, -1)[:2] == (9, -5)")
    need((9 * 5 - 5) // 8 == 5, '(9 * 5 - 5) // 8 == 5')
    for filename, expected_width, expected_depth, expected_rows in (('window_certificate_w6_k3.json', 6, 3, 31), ('window_certificate_w8_k4.json', 8, 4, 125)):
        path = Path(__file__).parents[1] / 'assets' / filename
        data = json.loads(path.read_text())
        need(data['window'] == expected_width, "data['window'] == expected_width")
        need(data['admissible_blocks'] == expected_depth, "data['admissible_blocks'] == expected_depth")
        need(len(data['rows']) == expected_rows, "len(data['rows']) == expected_rows")
        width = data['window']
        size = 1 << width
        agg = [0] * size
        mass = 0

        def counts(n):
            result = [0] * size
            w = 0
            for j in range(n.bit_length() + width - 1):
                w = (w << 1 | n >> j & 1) & size - 1
                if w:
                    result[w] += 1
            return result
        for row in data['rows']:
            m = row['coefficient']
            need(isinstance(m, int) and m > 0, 'isinstance(m, int) and m > 0')
            x, dst = (row['source'], row['destination'])
            need(type(x) is int and x > 0, 'positive ordinary certificate source')
            need(type(dst) is int and dst > 0, 'positive ordinary certificate destination')
            word = tuple(row['address'])
            need(all(bit in (0, 1) for bit in word), 'binary certificate address')
            need(len(word) == data['admissible_blocks'], "len(word) == data['admissible_blocks']")
            actual = orbit(x, word)
            need(actual[1] == dst, 'actual[1] == dst')
            ci, co = (counts(x), counts(dst))
            for j in range(size):
                agg[j] += m * (ci[j] - co[j])
            mass += m
        need(agg == data['aggregate_window_change'], "agg == data['aggregate_window_change']")
        need(all((v <= 0 for v in agg)), 'all((v <= 0 for v in agg))')
        need(mass == data['summed_weight'] > 0, "mass == data['summed_weight'] > 0")
    need([native(w, 3, 1) for w in W] == [(243, 287, 91), (243, 251, 39)], '[native(w, 3, 1) for w in W] == [(243, 287, 91), (243, 251, 39)]')
    need([native(w, 3, -1) for w in W] == [(243, -287, 37), (243, -251, 89)], '[native(w, 3, -1) for w in W] == [(243, -287, 37), (243, -251, 89)]')
    need([native(w, 5, 1) for w in W] == [(3125, 1187, 9), (3125, 1087, 93)], '[native(w, 5, 1) for w in W] == [(3125, 1187, 9), (3125, 1087, 93)]')
