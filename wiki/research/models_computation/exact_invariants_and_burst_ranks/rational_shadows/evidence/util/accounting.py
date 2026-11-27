"""Exact primitive algebra, literal paths, interval formulas and controls."""

from fractions import Fraction as F
from itertools import product
from math import gcd


_checker = None
checks = 0
int_source = []


def check(test, label):
    global checks
    checks += 1
    if not _checker.check(label, bool(test)):
        raise ArithmeticError(label)


def v2(x):
    if not x:
        raise ValueError('zero valuation')
    x = abs(x)
    return (x & -x).bit_length() - 1


def v3(x):
    r = 0
    while x % 3 == 0:
        x, r = x // 3, r + 1
    return r


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def pair(c):
    return c.denominator, c.numerator


def pull(word, seed=F(1), a=3, b=1):
    c = seed
    for bit in reversed(word):
        c = (2 * c + b) / a if bit else 2 * c
    return pair(c)


def forward(p, bit, a=3, b=1):
    d, B = p
    c = F(B, d)
    return pair((a * c - b) / 2 if bit else c / 2)


def U(n, p):
    d, B = p
    return F((1 << v2(d * n + B)) * d, d + B)


def score_s(n, p):
    d, B = p
    return F(1 << v2(d * n + B), d + B)


def path_word(n, length, a=3, b=1):
    path, word = [n], []
    for _ in range(length):
        word.append(n % 2)
        n = step(n, a, b)
        path.append(n)
    return path, word


def affine(word, a=3, b=1):
    A, C = 1, 0
    for t, bit in enumerate(word):
        if bit:
            A, C = a * A, a * C + b * 2**t
    return A, C, 2 ** len(word)


def near(c, k, s=1):
    mod = 2**k * 3**s
    return (c.numerator * pow(c.denominator, -1, mod)) % mod


def carry(n, word, a=3, b=1, seed=F(1)):
    p = pull(word, seed, a, b)
    initial = p
    ratio = F(1)
    ds = []
    for bit in word:
        check(n % 2 == bit, 'literal positive parity')
        check(v2(p[0] * n + p[1]) >= 1, 'matched shadow depth')
        new = forward(p, bit, a, b)
        nxt = step(n, a, b)
        loss = U(n, p) / U(nxt, new)
        c = F(p[1], p[0])
        expected = (2 + a * c - b) / (1 + c) if bit else (2 + c) / (1 + c)
        check(loss == expected, 'exact generalized score cocycle')
        check(
            v2(new[0] * nxt + new[1]) == v2(p[0] * n + p[1]) - 1,
            'one binary digit consumed',
        )
        ratio *= loss
        ds.append(p[0])
        n, p = nxt, new
    check(F(p[1], p[0]) == seed, 'literal word reaches its seed')
    return {
        'initial_pair': [str(z) for z in initial],
        'end': str(n),
        'loss_product': str(ratio),
        'odd_steps': sum(word),
        'steps': len(word),
        'initial_U': str(U(int_source[0], initial)) if int_source else None,
    }


def canonical_bursts(n, count):
    """Seed -1 at every odd-run start; switch before following even run."""
    check(n % 2 == 1, 'burst starts odd')
    original, initial_U = n, U(n, (1, 1))
    p = (1, 1)
    debit, losses, odd_count = F(1), F(1), 0
    rows = []
    for _ in range(count):
        k = v2(n + 1)
        for _ in range(k):
            nxt = step(n)
            losses *= U(n, p) / U(nxt, p)
            n = nxt
        odd_count += k
        ell = v2(n)
        new = (1, 2**ell)
        jump = U(n, new) / U(n, p)
        check(jump > 1, 'canonical reseed debit positive')
        debit *= jump
        p = new
        for _ in range(ell):
            nxt = step(n)
            nxtp = forward(p, 0)
            losses *= U(n, p) / U(nxt, nxtp)
            n, p = nxt, nxtp
        check(p == (1, 1), 'canonical reseed returns to -1')
        rows.append({'k': k, 'ell': ell, 'debit': str(jump), 'end': str(n)})
    check(initial_U * debit / U(n, p) == losses, 'full switch telescoping')
    check(losses >= 2**odd_count, 'positive odd count paid')
    return {
        'start': str(original),
        'end': str(n),
        'odd_steps': odd_count,
        'debit_product': str(debit),
        'loss_product': str(losses),
        'rows': rows,
    }


def run_checks(checker):
    global _checker, checks
    _checker, checks = checker, 0
    # Keep the carry helper's source explicit; it is not changed inside carry.
    int_source.clear()
    result = {}

    # Primitive algebra, literal suffix membership, finite score bound.
    pair_count = 0
    for length in range(10):
        for word in product((0, 1), repeat=length):
            p = pull(word)
            D, B = p
            check(B >= D and gcd(D, B) == 1, 'primitive negative language')
            r, dd = 0, D
            while dd % 3 == 0:
                r, dd = r + 1, dd // 3
            check(dd == 1, 'pure ternary denominator')
            bit = B % 2
            pp = forward(p, bit)
            check(pp[1] >= pp[0], 'forward language stays <= -1')
            if word:
                check(bit == word[0] and pp == pull(word[1:]), 'literal suffix')
            if bit and D > 1:
                check(pp[0] == D // 3, 'forward primitive odd reduction exactly3')
            for n in range(1 + int(bit == 0), 65, 2):
                nxt = step(n)
                loss = U(n, p) / U(nxt, pp)
                check(
                    loss == F(D + 3 * B, D + B) if bit else loss == F(2 * D + B, D + B),
                    'base score ratio',
                )
                check(loss >= (2 if bit else 1), 'base odd credit')
                check(score_s(n, p) <= F(n + 1, 2), 'ordinary positive integrality')
                check(v2(pp[0] * nxt + pp[1]) == v2(D * n + B) - 1, 'primitive depth')
                theta = F((1 << v2(D * n + B)) * D, D * n + B)
                theta_new = F(
                    (1 << v2(pp[0] * nxt + pp[1])) * pp[0], pp[0] * nxt + pp[1]
                )
                check(theta / theta_new == (3 if bit else 1), 'exact cofactor barter')
            pair_count += 1
    result['literal_pairs'] = pair_count

    # Terminal pole, including exact primitive form, not a floating-point trend.
    terminal = []
    for r in (1, 2, 3, 8, 20, 50):
        p = pull([1, 0] * r)
        check(p == (3**r, 2 * 4**r - 3**r), 'terminal pole primitive formula')
        check(U(1, p) == 3**r and score_s(1, p) == 1, 'terminal pole exact score')
        terminal.append({'repetitions': r, 'U': str(U(1, p))})
    result['terminal_pole'] = terminal

    # Actual positive CRT returns, repeated AND changing return words.
    return_rows = []
    for hs, repeats in (
        ((3,), 1),
        ((3,), 4),
        ((3, 4), 1),
        ((3, 4), 5),
        ((3, 5, 4, 7), 3),
    ):
        base = [bit for h in hs for bit in ([1, 1, 0] + [1] * h + [0])]
        word = base * repeats
        A, C, power2 = affine(base)
        c = F(C, A - power2)
        n = near(-c, len(word) + 3, 3)
        check(n > 0 and n % 4 == 3, 'positive return integer')
        path, actual_word = path_word(n, len(word))
        check(actual_word == word, 'actual repeated CRT word')
        int_source[:] = [n]
        whole = carry(n, word)
        resets = canonical_bursts(n, 2 * len(hs) * repeats)
        check(int(resets['end']) == path[-1], 'whole and reset same endpoint')
        return_rows.append(
            {
                'h_word': hs,
                'repetitions': repeats,
                'start': str(n),
                'center': str(-c),
                'whole': whole,
                'reset': resets,
            }
        )
    result['crt_returns'] = return_rows

    # Renewal families from L5003, plus the adjacent exchange witness.
    families = []
    for n, length, label in (
        [(2**k - 1, k, 'odd_run') for k in (3, 9, 25)]
        + [(5 * 2**N - 1, N + 20, 'renewal') for N in (1, 5, 21, 53, 117, 245)]
        + [(41, 20, '41_to31_to47'), (27, 30, '27_to31')]
    ):
        path, word = path_word(n, length)
        int_source[:] = [n]
        whole = carry(n, word)
        A, C, power2 = affine(word)
        D, B = pull(word)
        check(F(B, D) == F(C + power2, A), 'whole prefix form')
        h = sum(word)
        check(
            U(n, (D, B)) == F(power2 * A * 2 ** v2(path[-1] + 1), A + C + power2),
            'initial score closed form',
        )
        beta = v3(path[-1] + 1)
        core = (path[-1] + 1) // (2 ** v2(path[-1] + 1) * 3**beta)
        cofactor = (D * n + B) // 2 ** v2(D * n + B)
        check(D == 3 ** max(h - beta, 0), 'prefix primitive denominator exact')
        check(cofactor == 3 ** max(beta - h, 0) * core, 'prefix core cofactor exact')
        families.append(
            {'family': label, 'start': str(n), 'length': length, 'whole': whole}
        )
    result['families'] = families

    # Anchored forms: genuine nonintegral local shadows have no ternary reduction.
    anchor_rows = []
    for start in (27, 41, 6171):
        path, word = path_word(start, 18)
        A, C, power2 = affine(word)
        candidates = [pull(bits) for bits in ((0, 1, 0), (1, 0, 1, 0), (0, 1, 1, 0))]
        for D, B in candidates:
            if D == 1:
                continue
            DD, BB = A * D, D * C + power2 * B
            check(gcd(DD, BB) == 1, 'anchored nonintegral shadow no reduction')
            local = D * path[-1] + B
            full = DD * start + BB
            check(full == power2 * local, 'anchored same positive integer')
            check(
                full // 2 ** v2(full) == local // 2 ** v2(local),
                'odd cofactor unchanged',
            )
            anchor_rows.append({'start': start, 'local': [D, B], 'anchored_D': str(DD)})
    result['anchors'] = anchor_rows

    # Real shadow intervals: exact overlap and a fixed-positive-source escape
    # from a relaxation that discards literal membership.
    L, R = F(13, 9), F(287, 115)

    def fh(h, c):
        return L + F(8, 9) * F(2, 3) ** h * (2 * c - 1)

    check(fh(3, R) == R, 'right endpoint fixed')
    check(2 * L - 1 == F(17, 9), 'left rescaled endpoint')
    check(F(2, 3) * (2 * R - 1) == F(306, 115), 'right rescaled endpoint')
    check(2 * L - 1 < F(2, 3) * (2 * R - 1), 'all adjacent images overlap')
    for h in range(3, 41):
        word = [1, 1, 0] + [1] * h + [0]
        A, C, power2 = affine(word)
        check(C == 13 * 3**h - 2 ** (h + 3), 'literal return affine carry')
        for c in (L, (L + R) / 2, R):
            check(F(power2, A) * c + F(C, A) == fh(h, c), 'return inverse IFS')
            check(L < fh(h, c) <= R, 'IFS interval invariant')
        check(fh(h + 1, R) > fh(h, L), 'adjacent interval overlap')
        check(F(power2, A) * F(1, power2) * A == 1, 'real binary ternary slope product')

    relaxed = []
    for n in (1, 3, 27, 16408062403):
        for m in (3, 4, 8, 20):
            D, power2 = 3 ** (5 * m), 2 ** (7 * m)
            q = ((n + L) * D / power2 - 1) / 6
            k = 1 + 6 * ((q.numerator + q.denominator - 1) // q.denominator)
            B = power2 * k - D * n
            check((R - L) * D / power2 >= 6, 'admissible congruence interval width')
            check(k % 6 == 1 and L <= F(B, D) <= R, 'compact real shadow')
            check(
                gcd(D, B) == 1 and v2(D * n + B) == 7 * m,
                'fixed source arbitrary depth',
            )
            relaxed.append({'n': str(n), 'm': m, 'D': str(D), 'B': str(B), 'u': str(k)})
    result['interval_relaxation'] = {
        'interval': [str(L), str(R)],
        'witnesses': relaxed,
        'literal_word_membership_asserted': False,
    }

    # Native complete shortcut cycles, with full literal generalized cocycles.
    controls = []
    for a, b, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        n, word, states = start, [], []
        while not states or n != start:
            check(len(states) < 100, 'bounded complete control cycle')
            states.append(n)
            word.append(n % 2)
            n = step(n, a, b)
        A, C, power2 = affine(word, a, b)
        check(A * start + C == power2 * start, 'control affine fixed point')
        rows = []
        for repetitions in (1, 2, 5, 20):
            p = pull(word * repetitions, F(1), a, b)
            c = F(p[1], p[0])
            check(
                c == -start + (start + 1) * F(power2, A) ** repetitions,
                'control shadow center exact formula',
            )
            if a == 5:
                int_source[:] = [start]
                row = carry(start, word * repetitions, a, b)
                check(
                    F(row['loss_product']) >= 2 ** (sum(word) * repetitions),
                    '5plus positive unit odd credit also holds',
                )
                rows.append(
                    {
                        'repetitions': repetitions,
                        'shadow': str(-c),
                        'loss_product': row['loss_product'],
                    }
                )
            else:
                rows.append(
                    {
                        'repetitions': repetitions,
                        'shadow': str(-c),
                        'negative_at_most_minus1': c >= 1,
                    }
                )
        controls.append(
            {
                'map': [a, b],
                'cycle': states,
                'word': word,
                'odd_steps': sum(word),
                'rows': rows,
            }
        )
    result['controls'] = controls
    result['checks'] = checks
    return result
