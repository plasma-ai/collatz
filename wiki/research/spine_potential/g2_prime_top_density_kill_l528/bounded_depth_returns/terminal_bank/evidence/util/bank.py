"""Exact signed-bank and rational-approximation evidence; integer arithmetic only."""

import itertools
import json
from fractions import Fraction as F


class EvidenceFailure(ValueError):
    """An exact mathematical obligation failed."""


def require(condition, message):
    if not condition:
        raise EvidenceFailure(str(message))


def vp(n, p):
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero')
    if p == 2:
        return (n & -n).bit_length() - 1
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def data(word):
    t = o = e = 0
    for d in word:
        e = 3**d * e + (1 << t + d)
        t += d + 1
        o += d
    return (t, o, e)


def alpha(t, o, e, d):
    c, h = (1, 4) if d == 2 else (11, 8)
    return 1 - F(22 * (c * e + h * (1 << t)), 7 * c * 3**o)


def history(z, cap=1000000, *, retain_states=False):
    states = [z]
    word = []
    t = 0
    while len(word) < cap:
        d = vp(z, 2)
        if d not in (2, 3):
            raise ValueError('departure outside D')
        zn, rem = divmod(3**d * z + 2**d, 2 ** (d + 1))
        require(rem == 0, 'rem == 0')
        if vp(zn, 2) not in (2, 3):
            return (word, states, t, zn)
        t += d + 1
        word.append(d)
        z = zn
        if retain_states:
            states.append(z)
    raise RuntimeError('cap reached')


def denominator_checks():
    checked = 0
    for n in range(1, 13):
        for w in itertools.product((2, 3), repeat=n):
            t, o, e = data(w)
            a = alpha(t, o, e, 5 - w[-1])
            require(
                vp(a.numerator, 3) - vp(a.denominator, 3) == 2 - o,
                'vp(a.numerator, 3) - vp(a.denominator, 3) == 2 - o',
            )
            require(
                a.denominator in (3 ** (o - 2), 7 * 3 ** (o - 2)),
                'a.denominator in (3 ** (o - 2), 7 * 3 ** (o - 2))',
            )
            require(-F(81, 7) <= a <= -F(9, 7), '-F(81, 7) <= a <= -F(9, 7)')
            checked += 1
    require(checked == 8190, 'complete formal-word range')
    r, scale = 12207, 10000
    require(r**4 < r * scale**3 + scale**4, 'theta lower bracket')
    require(r**10000 > 2**2877 * scale**10000, 'log theta lower bracket')
    require(3**10000 > 2**15849, 'log three lower bracket')
    require(20 * (10000 - 2877) < 9 * 15849, 'count exponent exceeds two fifths')
    print(
        'denominator checks:',
        checked,
        'formal switch prefixes; exact count exponent',
        flush=True,
    )


def actual(a):
    k = 3 * a + 2
    u = 3**k
    z, r = divmod(7 * (u - 1), 22)
    require(r == 0 and vp(z, 2) in (2, 3), 'r == 0 and vp(z, 2) in (2, 3)')
    w, states, total, exit_value = history(z, retain_states=True)
    expected = {40806: ('3232', 14, 194030), 1778076: ('2232232', 23, 8454553)}
    require(
        (''.join(map(str, w)), total, z.bit_length()) == expected[a],
        'actual fixed-parameter fixture',
    )
    bank = alpha(0, 0, 0, vp(z, 2))
    rows = []
    for i in range(1, len(w) + 1):
        t, o, e = data(w[:i])
        require(
            (1 << t) * states[i] == 3**o * z + e,
            '(1 << t) * states[i] == 3 ** o * z + e',
        )
        require(
            22 * (1 << t) * states[i] - (22 * e - 7 * 3**o) == 7 * 3 ** (k + o),
            '22 * (1 << t) * states[i] - (22 * e - 7 * 3 ** o) == 7 * 3 ** (k + o)',
        )
        old, new = (w[i - 1], vp(states[i], 2))
        if old != new:
            sign = 1 if (old, new) == (2, 3) else -1
            old_bank = bank
            delta = sign * F(72 * (1 << t), 7 * 3**o)
            bank += delta
            require(bank == alpha(t, o, e, new), 'bank == alpha(t, o, e, new)')
            require(
                vp(u * old_bank.denominator - old_bank.numerator, 2) == t + 3,
                'vp(u * old_bank.denominator - old_bank.numerator, 2) == t + 3',
            )
            require(
                vp(bank.numerator, 3) - vp(bank.denominator, 3) == 2 - o,
                'vp(bank.numerator, 3) - vp(bank.denominator, 3) == 2 - o',
            )
            c, h = (1, 4) if new == 2 else (11, 8)
            terminal = F(22 * (1 << t) * (c * states[i] + h), 7 * c * 3**o)
            require(
                terminal == u - bank and terminal > 0,
                'terminal == u - bank and terminal > 0',
            )
            prec = vp(u * bank.denominator - bank.numerator, 2)
            rows.append(
                {
                    'i': i,
                    'T': t,
                    'O': o,
                    'old': old,
                    'new': new,
                    'target': [bank.numerator, bank.denominator],
                    'precision': prec,
                    'denominator_v3': max(o - 2, 0),
                }
            )
        require(bank == alpha(t, o, e, new), 'target at every actual prefix')
        c, h = (1, 4) if new == 2 else (11, 8)
        terminal = F(22 * (1 << t) * (c * states[i] + h), 7 * c * 3**o)
        require(
            terminal == u - bank and terminal > 0, 'positive terminal at every prefix'
        )
    expected_rows = {
        40806: [
            (4, 3, -155, 21, 10),
            (7, 5, -53, 27, 14),
            (11, 8, -26401, 5103, 17),
            (14, 10, -106537, 45927, 19),
        ],
        1778076: [
            (6, 4, -31, 9, 13),
            (10, 7, -14051, 1701, 19),
            (16, 11, -613843, 137781, 23),
            (20, 14, -24962369, 3720087, 26),
            (23, 16, -157552457, 33480783, 29),
        ],
    }
    observed_rows = [(r['T'], r['O'], *r['target'], r['precision']) for r in rows]
    require(observed_rows == expected_rows[a], 'stated switch table')
    print(
        json.dumps(
            {
                'a': a,
                'k': k,
                'word': ''.join(map(str, w)),
                'time': total,
                'seed_bits': z.bit_length(),
                'switches': rows,
                'exit_depth': vp(exit_value, 2),
            }
        ),
        flush=True,
    )


def reduced_basis(u, m):
    mod = 1 << m
    b = (mod, 0)
    c = (u % mod, 1)
    norm = lambda x: x[0] ** 2 + x[1] ** 2
    while True:
        if norm(b) < norm(c):
            b, c = (c, b)
        dot = b[0] * c[0] + b[1] * c[1]
        mu = (2 * dot + norm(c)) // (2 * norm(c))
        b = (b[0] - mu * c[0], b[1] - mu * c[1])
        if norm(b) >= norm(c):
            break
    require(
        abs(b[0] * c[1] - b[1] * c[0]) == mod, 'abs(b[0] * c[1] - b[1] * c[0]) == mod'
    )
    require(
        (b[0] - u * b[1]) % mod == (c[0] - u * c[1]) % mod == 0,
        '(b[0] - u * b[1]) % mod == (c[0] - u * c[1]) % mod == 0',
    )
    require(norm(b) >= norm(c), 'norm(b) >= norm(c)')
    require(
        2 * abs(b[0] * c[0] + b[1] * c[1]) <= norm(c),
        '2 * abs(b[0] * c[0] + b[1] * c[1]) <= norm(c)',
    )
    return (c, b)


def rational_bound(u, B=12):
    """Certify v2(u-alpha) <= B max(log2 H(alpha),1), alpha != u.

    Each loop uses a certified Euclidean shortest vector of a congruence
    lattice. Bounds and the Liouville closure use integer powers only.
    """
    L = (u + 1).bit_length()
    m = B + 1
    count = 0
    while True:
        short, _ = reduced_basis(u, m)
        norm = short[0] ** 2 + short[1] ** 2
        count += 1
        if norm >= 1 << 1 + (2 * L + B - 2) // (B - 1):
            return {'B': B, 'L': L, 'closure_precision': m, 'lattices': count}
        nxt = m + 1 if m < 64 else 9 * m // 8
        needed = 1 << 1 + (2 * (nxt - 1) + B - 1) // B
        require(norm >= needed, ('rational bound failed', m, nxt, norm.bit_length()))
        m = nxt


def periodic():
    for n, C in [(58, 68), (59, 76)]:
        root, rem = divmod(C * 128**n - 172, 115)
        end, rem2 = divmod(C * 243**n - 172, 115)
        require(rem == rem2 == 0 and root % 3 == 1, 'periodic fixture integrality')
        y = root
        for d in (2, 3) * n:
            require(vp(y, 2) == d, 'vp(y, 2) == d')
            y = (3**d * y + 2**d) // 2 ** (d + 1)
        require(y == end and vp(end, 2) == 3, 'y == end and vp(end, 2) == 3')

        def threshold(z):
            k, p = (0, 1)
            while p <= 1 << z.bit_length():
                k, p = (k + 1, p * 3)
            return k

        predecessor = 8 * (2 * end - 1) // 27
        surplus = 5 * n - threshold(end)
        kappa = threshold(end) - threshold(predecessor)
        require(0 <= surplus < 3 - kappa, '0 <= surplus < 3 - kappa')
        future_word, _, future_time, _ = history(end)
        expected = {58: (406, 459, 0, 0, 0), 59: (413, 467, 0, 0, 0)}
        require(
            (root.bit_length(), end.bit_length(), surplus, kappa, future_time)
            == expected[n],
            'stated periodic boundary table',
        )
        print(
            json.dumps(
                {
                    'period': '23',
                    'n': n,
                    'C': C,
                    'root_bits': root.bit_length(),
                    'terminal_bits': end.bit_length(),
                    'prefix_time': 7 * n,
                    'prefix_odd': 5 * n,
                    'root_mod3': root % 3,
                    'terminal_depth': vp(end, 2),
                    'past_surplus': surplus,
                    'kappa': kappa,
                    'future_word': ''.join(map(str, future_word)),
                    'future_time': future_time,
                }
            ),
            flush=True,
        )
    for q in (3, 5):
        C = 4 * (16 - q * q * (q - 2))
        print(
            'U-1 normalization',
            {'q': q, 'C': C, 'positive_roots': C > 0, 'q5_lattice_C_mod3': C % 3},
            flush=True,
        )


def controls():
    q, c = (5, 1)
    word = [3, 3, 2, 2, 2, 3]
    t = o = e = 0
    for d in word:
        e = q**d * e + (1 << t + d)
        t, o = (t + d + 1, o + d)
    modulus = 1 << t + 3
    r = ((1 << t + 2) - e) * pow(q**o, -1, modulus) % modulus
    z = r + modulus * ((1 - r) * pow(modulus, -1, 3) % 3)
    require(z == 14743768, 'fixed 5x+1 lattice fixture')
    y, t, o = (z, 0, 0)
    coeff = {2: 17, 3: 109}
    bank = -F(8, 109)
    kappa = F(4, 17) - F(8, 109)
    require(kappa == F(300, 1853), 'kappa == F(300, 1853)')
    switches = 0
    for i, d in enumerate(word):
        require(
            vp(y, 2) == d and y % 3 == 1 and ((y - 1) // 3 > 0),
            'vp(y, 2) == d and y % 3 == 1 and ((y - 1) // 3 > 0)',
        )
        y = (q**d * y + 2**d) // 2 ** (d + 1)
        t, o = (t + d + 1, o + d)
        require(y % 3 == 1, 'y % 3 == 1')
        new = word[i + 1] if i + 1 < len(word) else 2
        require(vp(y, 2) == new, 'vp(y, 2) == new')
        if new != d:
            sign = 1 if (d, new) == (2, 3) else -1
            bank += sign * kappa * F(2**t, q**o)
            switches += 1
        terminal = F(2**t * (coeff[new] * y + 2**new), coeff[new] * q**o)
        require(
            z == bank + terminal and terminal > 0,
            'z == bank + terminal and terminal > 0',
        )
    require(
        (9 * 4 - 4) // 8 == 4 and 4 - 4 == 0, '(9 * 4 - 4) // 8 == 4 and 4 - 4 == 0'
    )
    try:
        rational_bound((1 << 64) + 1)
    except EvidenceFailure:
        rejected_bad_approximation = True
    else:
        raise EvidenceFailure('lattice certificate accepted the negative control')
    print(
        json.dumps(
            {
                'control': '5x+1',
                'z0': z,
                'word': '332223',
                'switches_including_terminal': switches,
                'kappa': str(kappa),
                'terminal_positive': True,
                '3x-1_F2_at4': 0,
                'rejected_U_2pow64_plus1': rejected_bad_approximation,
            }
        ),
        flush=True,
    )


def replay(path):
    record = json.loads(path.read_text())
    u, z = (int(record['U_hex'], 16), int(record['Z_hex'], 16))
    a, k = (record['a_scale'], record['k_scale'])
    require(record['kind'] in ('weak', 'strong'), 'witness kind')
    require(
        k == 3 * a + 2 and a >= 6 and (a % 5 == 1),
        'k == 3 * a + 2 and a >= 6 and (a % 5 == 1)',
    )
    require(
        22 * z == 7 * (u - 1) and u % 22 == 1, '22 * z == 7 * (u - 1) and u % 22 == 1'
    )
    power = 3**k
    require(
        power <= u < 3 * power and u != power, 'power <= u < 3 * power and u != power'
    )
    require(
        vp(z, 2) == record['initial_depth'] == vp(7 * (power - 1) // 22, 2),
        "vp(z, 2) == record['initial_depth'] == vp(7 * (power - 1) // 22, 2)",
    )
    require(
        vp(u, 3) == record['v3_U'] and z.bit_length() == record['seed_bits'],
        "vp(u, 3) == record['v3_U'] and z.bit_length() == record['seed_bits']",
    )
    word, _, future, _ = history(z)
    require(
        ''.join(map(str, word)) == record['word'] and future == record['fut'],
        "''.join(map(str, word)) == record['word'] and future == record['fut']",
    )
    require(
        future >= (z.bit_length() if record['kind'] == 'weak' else 4 * a),
        "future >= (z.bit_length() if record['kind'] == 'weak' else 4 * a)",
    )
    require(
        rational_bound(u) == record['rational_certificate'],
        "rational_bound(u) == record['rational_certificate']",
    )
    print(
        json.dumps(
            {
                'replayed': path.name,
                'a_scale': a,
                'fut': future,
                'seed_bits': z.bit_length(),
                'bound_B': 12,
            }
        ),
        flush=True,
    )
