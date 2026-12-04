"""Exact finite checks; the quantified arguments are in the linked proofs."""

def need(ok, detail):
    if not ok:
        raise ValueError(detail)

def verify():
    from fractions import Fraction as F
    from itertools import product
    from math import gcd, lcm
    P, Q, R = (243, 128, 115)
    RHO = F(P, Q)
    BLOCKS = ('1101110', '1110110')
    B = (287, 251)

    def block_source(word):
        dep = 0
        for k, bit in enumerate(word):
            dep = P * dep + Q ** k * B[bit]
        return -dep * pow(P ** len(word), -1, Q ** len(word)) % Q ** len(word)

    def literal_orbit(n, word, multiplier=3, sign=1):
        result = [n]
        for bit in word:
            for expected in BLOCKS[bit]:
                need(n % 2 == int(expected), 'n % 2 == int(expected)')
                n = (multiplier * n + sign) // 2 if n % 2 else n // 2
            result.append(n)
        return result

    def coordinates(xs):
        need(all(((115 * x + 251) % 36 == 0 for x in xs)), 'all(((115 * x + 251) % 36 == 0 for x in xs))')
        return [(115 * x + 251) // 36 for x in xs]

    def run_product(zs, es):
        """Check every complete run and the product at every observed switch."""
        start = 0
        starts = [0]
        for k in range(1, len(es)):
            if es[k] != es[k - 1]:
                starts.append(k)
        prod = F(1)
        rows = []
        for end in starts[1:]:
            run = end - start
            old, new = (es[start], es[end])
            core, rem = divmod(zs[start] + old, Q ** run)
            need(rem == 0 and core > 0 and (core % 2 == 1), 'rem == 0 and core > 0 and (core % 2 == 1)')
            old_endpoint = P ** run * core
            need(old_endpoint == zs[end] + old, 'old_endpoint == zs[end] + old')
            delta = new - old
            prod *= 1 + F(delta, old_endpoint)
            need(prod == F(zs[end] + new, zs[0] + es[0]) / RHO ** end, 'prod == F(zs[end] + new, zs[0] + es[0]) / RHO ** end')
            if es[0] == 0:
                need(1 <= prod <= 1 + F(1, zs[0]), '1 <= prod <= 1 + F(1, zs[0])')
            else:
                need(F(zs[0], zs[0] + 1) <= prod <= 1, 'F(zs[0], zs[0] + 1) <= prod <= 1')
            rows.append((start, run, core, end, delta, prod))
            start = end
        for j in range(len(rows) - 2):
            _, r, a, _, delta, _ = rows[j]
            _, s, b, _, delta_next, _ = rows[j + 1]
            _, t, c, _, _, _ = rows[j + 2]
            need(delta_next == -delta, 'delta_next == -delta')
            need(Q ** s * b == P ** r * a + delta, 'Q ** s * b == P ** r * a + delta')
            need(Q ** (s + t) * c == P ** (r + s) * a + delta * (P ** s - Q ** s), 'Q ** (s + t) * c == P ** (r + s) * a + delta * (P ** s - Q ** s)')
        return rows
    count = pairs = 0
    for length in range(4, 10):
        for word in product((0, 1), repeat=length):
            xs = literal_orbit(block_source(word), word)
            zs = coordinates(xs[1:-1])
            es = [1 - bit for bit in word[1:]]
            need(len(zs) == len(es), 'len(zs) == len(es)')
            rows = run_product(zs, es)
            count += len(rows)
            pairs += max(0, len(rows) - 2)
    n = 9197231643956315
    word = tuple(map(int, '010011010'))
    xs = literal_orbit(n, word)
    zs = coordinates(xs[1:])
    es = [1 - bit for bit in word[1:]]
    rows = run_product(zs[:len(es)], es)
    for k in range(len(es) - 1):
        w = zs[k + 1] - zs[k]
        wp = zs[k + 2] - zs[k + 1]
        need(0 < w < zs[k], '0 < w < zs[k]')
        need(w % R == 0, 'w % R == 0')
        need(Q * wp - P * w == R * (es[k + 1] - es[k]), 'Q * wp - P * w == R * (es[k + 1] - es[k])')
        need(w == R * ((zs[k] + es[k]) // Q), 'w == R * ((zs[k] + es[k]) // Q)')
    w0 = zs[1] - zs[0]
    y0 = w0 - 9
    xsmall = (36 * y0 - 251) // 115
    need(y0 % 115 == 106 and 0 < y0 < zs[0], 'y0 % 115 == 106 and 0 < y0 < zs[0]')
    need(xsmall == xs[2] - xs[1] - 5, 'xsmall == xs[2] - xs[1] - 5')
    need((36 * y0 - 251) % 115 == 0, '(36 * y0 - 251) % 115 == 0')
    need(y0 % 128 not in (0, 127), 'y0 % 128 not in (0, 127)')
    carry_edges = []
    for h, hn, delta, eta in product(range(-2, 2), range(-2, 2), (-1, 0, 1), (0, 1)):
        if Q * hn - P * h == R * (eta - delta):
            carry_edges.append((h, hn, delta, eta))
    need(all((h == hn for h, hn, _, _ in carry_edges)), 'all((h == hn for h, hn, _, _ in carry_edges))')
    need(not any((h % R == 106 for h in range(-2, 2))), 'not any((h % R == 106 for h in range(-2, 2)))')
    for h in range(-2, 2):
        signs = {delta for hh, _, delta, _ in carry_edges if hh == h}
        need(not {-1, 1} <= signs, 'not {-1, 1} <= signs')

    def consistency_rows(h):
        """Exact left-kernel equations for all affine h-lookahead recodings.

        Unknowns are one common slope a and offsets g_s on h-bit states.
        R*f(edge) = R*epsilon*a + Q*g(next)-P*g(state).
        Row reduction is performed once; no solver verdict is a premise.
        """
        states, edges = (1 << h, 1 << h + 1)
        cols = states + 1
        mat = []
        for edge in range(edges):
            word = [edge >> h - j & 1 for j in range(h + 1)]
            state = edge >> 1 if h else 0
            nxt = edge & states - 1 if h else 0
            row = [F(0)] * (cols + edges)
            row[0] = F(R * word[0])
            row[1 + state] -= P
            row[1 + nxt] += Q
            row[cols + edge] = F(R)
            mat.append(row)
        pivot = 0
        for col in range(cols):
            chosen = next((i for i in range(pivot, edges) if mat[i][col]))
            mat[pivot], mat[chosen] = (mat[chosen], mat[pivot])
            scale = mat[pivot][col]
            mat[pivot] = [x / scale for x in mat[pivot]]
            for i in range(edges):
                if i != pivot and mat[i][col]:
                    scale = mat[i][col]
                    mat[i] = [x - scale * y for x, y in zip(mat[i], mat[pivot])]
            pivot += 1
        result = []
        for row in mat[pivot:]:
            need(not any(row[:cols]), 'not any(row[:cols])')
            den = lcm(*(x.denominator for x in row[cols:]))
            ints = [int(x * den) for x in row[cols:]]
            div = gcd(*ints)
            result.append([x // div for x in ints])
        return result
    for h in range(4):
        edges = 1 << h + 1
        equations = consistency_rows(h)
        actual = set()
        for mask in range(1 << edges):
            if all((sum((c for j, c in enumerate(eq) if mask >> j & 1)) == 0 for eq in equations)):
                actual.add(mask)
        full = (1 << edges) - 1
        expected = {0, full}
        for j in range(h + 1):
            projection = sum(((edge >> h - j & 1) << edge for edge in range(edges)))
            expected.update((projection, full ^ projection))
        need(actual == expected, 'actual == expected')
    need(RHO + 1 != 1 - RHO, 'RHO + 1 != 1 - RHO')

    def epsilon_source(es):
        dep = 0
        for k, bit in enumerate(es):
            dep = P * dep + R * Q ** k * bit
        mod = Q ** len(es)
        residue = -dep * pow(P ** len(es), -1, mod) % mod
        lift = (106 - residue) * pow(mod, -1, R) % R
        z = residue + mod * lift
        need(z > 0 and z % R == 106, 'z > 0 and z % R == 106')
        literal_orbit((36 * z - 251) // R, tuple((1 - bit for bit in es)))
        return z
    for source_value, source_word in ((9197231643956315, '010011010'), (59718906902231428199135911, '10011100011110')):
        source_bits = tuple(map(int, source_word))
        trajectory = literal_orbit(source_value, source_bits)
        z_input = (R * trajectory[1] + 251) // 36
        es = tuple((1 - bit for bit in source_bits[1:]))
        for label, fun in (('AND', lambda a, b: a * b), ('OR', lambda a, b: max(a, b)), ('XOR', lambda a, b: a ^ b)):
            out = tuple((fun(a, b) for a, b in zip(es, es[1:])))
            prices = [epsilon_source(out[:k]) for k in range(1, len(out) + 1)]
            need(all((a <= b for a, b in zip(prices, prices[1:]))), 'all((a <= b for a, b in zip(prices, prices[1:])))')
            expected_prices = {(9, 'AND'): 6183421161906816, (9, 'OR'): 26001861804818431, (9, 'XOR'): 58099037475560831, (14, 'AND'): 491841518866821709235494271, (14, 'OR'): 1670075639850268065196818431, (14, 'XOR'): 617292540682258418897658496}
            need(prices[-1] == expected_prices[len(source_bits), label], 'prices[-1] == expected_prices[len(source_bits), label]')
            if len(source_bits) == 14 or label == 'XOR':
                need(prices[-1] >= z_input, 'prices[-1] >= z_input')
            crossed = next((k for k, price in enumerate(prices, 1) if price >= z_input), None)
    edit_checks = 0
    for length in range(1, 6):
        words = list(product((0, 1), repeat=length))
        for left in words:
            for right in words:
                if left == right:
                    continue
                j = max((k for k in range(length) if left[k] != right[k]))
                delta_source = -sum((F(R * (b - a) * Q ** k, P ** (k + 1)) for k, (a, b) in enumerate(zip(left, right))), F(0))
                need(delta_source.denominator == P ** (j + 1), 'delta_source.denominator == P ** (j + 1)')
                edit_checks += 1
    for r in (297, 649, 1001):
        a, eps = (37, 0)
        need(pow(Q, r, R) * a % R == 106 + eps, 'pow(Q, r, R) * a % R == 106 + eps')
        need(pow(P, r, Q) * a % Q == (2 * eps - 1) % Q, 'pow(P, r, Q) * a % Q == (2 * eps - 1) % Q')
        z = Q ** r * a - eps
        x = (36 * z - 251) // R
        need((36 * z - 251) % R == 0, '(36 * z - 251) % R == 0')
        xs_long = literal_orbit(x, (1,) * r + (0,))
        need((115 * xs_long[1] + 251) // 36 == P * Q ** (r - 1) * a, '(115 * xs_long[1] + 251) // 36 == P * Q ** (r - 1) * a')
        h = (2 * Q - P) * Q ** (r - 1) * a - eps
        xh = (36 * h - 251) // R
        literal_orbit(xh, (1,) * (r - 1))
        need((36 * h - 251) % R == 0, '(36 * h - 251) % R == 0')
        need(h == 2 * z - P * z // Q, 'h == 2 * z - P * z // Q')
        period = R * Q ** r
        same = Q ** (r - 1) * (Q * a) - eps
        other = Q ** (r - 1) * (P * a) - eps
        need(0 < same < other < period, '0 < same < other < period')
        need(same == z, 'same == z')
        literal_orbit((36 * other - 251) // R, (1,) * (r - 1) + (0,))
    for r, a, eps in ((156, 111, 0), (328, 97, 1)):
        need(pow(Q, r, R) * a % R == 106 + eps, 'pow(Q, r, R) * a % R == 106 + eps')
        need(pow(P, r, Q) * a % Q == (2 * eps - 1) % Q, 'pow(P, r, Q) * a % Q == (2 * eps - 1) % Q')
        z = Q ** r * a - eps
        smaller = Q ** (r - 1) * (P * a - R * Q) - eps
        need(0 < smaller < z < R * Q ** r, '0 < smaller < z < R * Q ** r')
        word_original = (1 - eps,) * r + (eps,)
        word_smaller = (1 - eps,) * (r - 1) + (eps,)
        literal_orbit((36 * z - 251) // R, word_original)
        ends = literal_orbit((36 * smaller - 251) // R, word_smaller)
        terminal_z = (R * ends[-1] + 251) // 36
        need((R * ends[-1] + 251) % 36 == 0, '(R * ends[-1] + 251) % 36 == 0')
        exit_residue = terminal_z % Q
        need(exit_residue == {111: 21, 97: 118}[a], 'exit_residue == {111: 21, 97: 118}[a]')
        if exit_residue not in (0, Q - 1):
            need(smaller + R * Q ** r > z, 'smaller + R * Q ** r > z')
            need(smaller - R * Q ** r < 0, 'smaller - R * Q ** r < 0')

    def native_source(word, multiplier, sign):
        a, b, depth = (1, 0, 0)
        for block in word:
            for letter in BLOCKS[block]:
                if letter == '1':
                    a *= multiplier
                    b = multiplier * b + sign * 2 ** depth
                depth += 1
        return -b * pow(a, -1, 2 ** depth) % 2 ** depth
    five_checks = 0
    for word in product((0, 1), repeat=5):
        values = literal_orbit(native_source(word, 5, 1), word, 5, 1)
        for j in range(1, 4):
            x, xp = values[j:j + 2]
            need(x % 100 == xp % 100 == 29, 'x % 100 == xp % 100 == 29')
            z, zp = ((2997 * x + 1087) // 100, (2997 * xp + 1087) // 100)
            need((2997 * x + 1087) % 100 == 0, '(2997 * x + 1087) % 100 == 0')
            need(z % 2997 == 880, 'z % 2997 == 880')
            eps = 1 - word[j]
            need(128 * zp == 3125 * z + 2997 * eps, '128 * zp == 3125 * z + 2997 * eps')
            need(zp + eps == F(3125, 128) * (z + eps), 'zp + eps == F(3125, 128) * (z + eps)')
            five_checks += 1
    need((9 * 5 - 5) // 8 == 5, '(9 * 5 - 5) // 8 == 5')
    need(count == 3072 and pairs == 1212, 'count == 3072 and pairs == 1212')
    need(edit_checks == 1302, 'edit_checks == 1302')
    need(five_checks == 96, 'five_checks == 96')
