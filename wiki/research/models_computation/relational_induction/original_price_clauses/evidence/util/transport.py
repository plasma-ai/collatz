"""Finite-word basin lifts and literal failures of proposed transfer ranks."""

from .common import affine, follow, head_orbit, require, step


def word_at(x, length, multiplier=3, carry=1):
    out = ''
    for _ in range(length):
        out += 'O' if x & 1 else 'E'
        x = step(x, multiplier, carry)
    return out, x


def basin_lift(residue, length, multiplier, carry):
    word, _ = word_at(residue, length, multiplier, carry)
    A, C, D = affine(word, multiplier, carry)
    if A == 1:
        M = 1
    else:
        period = (multiplier - 1) * (A // multiplier)
        value, exponent = 1, 0
        while value != C % A:
            value = 2 * value % A
            exponent += 1
            require(exponent < period, 'unit power of two attained within its order')
        M = (exponent - length - 1) % period
        while 2 ** (length + M + 1) <= C:
            M += period
    numerator = 2 ** (length + M + 1) - C
    require(numerator % A == 0, 'integral finite-word basin lift')
    y = numerator // A
    actual, end = word_at(y, length, multiplier, carry)
    require(
        y > 0 and y % D == residue and actual == word,
        'positive lift with the required literal prefix',
    )
    require(end == 2 ** (M + 1), 'explicit final power-of-two certificate')
    return y, M


def freedom_checks():
    rows = []
    for multiplier, carry, maximum in ((3, 1, 9), (3, -1, 8), (5, 1, 7)):
        count = 0
        for length in range(1, maximum + 1):
            for code in range(2**length):
                word = ''.join('O' if (code >> j) & 1 else 'E' for j in range(length))
                A, C, D = affine(word, multiplier, carry)
                source_residue = -C * pow(A, -1, D) % D
                head_residue = (source_residue - multiplier) % D
                y, _ = basin_lift(head_residue, length, multiplier, carry)
                period = 2 ** max(1, length - 1)
                k = 1 + period * ((y.bit_length() + period - 1) // period)
                actual, _ = word_at(y + multiplier**k, length, multiplier, carry)
                require(
                    0 < y < multiplier**k and actual == word,
                    'certified head below the displacement with requested source word',
                )
                count += 1
        require(count == 2 ** (maximum + 1) - 2, 'complete declared word domain')
        rows.append(
            dict(
                multiplier=multiplier, carry=carry, maximum_length=maximum, words=count
            )
        )
    return rows


def transport_failures():
    inverse = []
    for n, expected_h_tau, expected_m_tau in (
        (11, 4, 12),
        (27, 9, 15),
        (39, 10, 69),
        (71, 10, 19),
        (8388891, 39, 175),
    ):
        b = n.bit_length() - 1
        h = n - 2**b
        m = step(h) + 2 ** (b - 1)
        require(step(n) == m + 2**b and m < n, 'inverse sibling and original price')
        h_tau, m_tau = len(head_orbit(h)) - 1, len(head_orbit(m)) - 1
        require(
            (h_tau, m_tau) == (expected_h_tau, expected_m_tau),
            'literal certificate-depth counterexample',
        )
        x = n
        for _ in range(b):
            x = step(x)
            require(x >= n, 'hard original through its top-bit clock')
        inverse.append(dict(n=n, h=h, m=m, head_clock=h_tau, new_head_clock=m_tau))
    x, y = 27, 11
    for _ in range(4):
        require(x % 2 == y % 2, 'actual shared prefix')
        x, y = step(x), step(y)
    require((x, y) == (47, 20), 'exact post-prefix transfer witness')
    source_word, _ = word_at(x, 16)
    head_word, _ = word_at(y, 16)
    require(
        source_word.count('O') == 12 and head_word.count('O') == 6,
        'contracting-head window does not dominate source window',
    )
    require(
        follow(x, source_word[:5]) == 121 and follow(y, head_word[:5]) == 2,
        'head terminal clock is not a source payment clock',
    )
    for exponent in range(4, 257, 2):
        n, h = 2**exponent - 1, 2 ** (exponent - 1) - 1
        target = (3**exponent - 1) // 4
        require(
            follow(n, 'O' * exponent + 'EE')
            == target
            == follow(h, 'O' * (exponent - 1) + 'EO'),
            'unbounded-height Mersenne merger calibration',
        )
    return inverse
