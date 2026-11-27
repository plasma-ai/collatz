"""Exact first tests of the critical-shadow and joint GE transducer attempts.

All constructed ordinary sources are fixed before replay. Word completion at a
different length is explicitly a different source, never an infinite witness.
"""

from collections import Counter
from fractions import Fraction as F
import random
from .arithmetic import require

P, Q, R = (243, 128, 115)
B = F(Q, P)
A = 1 - B
BLOCK = {0: '1110110', 1: '1101110'}


def T(x, p=3, c=1):
    return (p * x + c) // 2 if x & 1 else x // 2


def branch(word, p=3, c=1):
    a, b = (1, 0)
    for i, e in enumerate(map(int, word)):
        a *= p**e
        b = p**e * b + c * e * 2**i
    mod = 2 ** len(word)
    return (a, b, mod, -b * pow(a, -1, mod) % mod)


def source(word, coset=106):
    k = len(word)
    dep = sum((R * e * P ** (k - 1 - i) * Q**i for i, e in enumerate(word)))
    mod = Q**k
    r = -dep * pow(P**k, -1, mod) % mod
    y = r + mod * ((coset - r) * pow(mod, -1, R) % R)
    return y if y else mod * R


def shadow_intervals(word):
    """All real binary continuations; no fictitious ordinary continuation."""
    lo, hi = (F(0), F(1))
    out = []
    for e in word[::-1]:
        lo, hi = (A * e + B * lo, A * e + B * hi)
        classification = (
            'inside'
            if A < lo <= hi < B
            else 'outside'
            if hi < A or lo > B
            else 'undecided'
        )
        out.append((lo, hi, classification))
    return out[::-1]


def finite_word(word):
    y0 = source(word)
    x0, rem = divmod(36 * y0 - 251, R)
    require(rem == 0 and x0 > 0, 'rem == 0 and x0 > 0')
    y, x = (y0, x0)
    for i, e in enumerate(word):
        require(y % Q == -e % Q, 'y % Q == -e % Q')
        previous_y = y
        shadow_integer = (y + e) // Q
        require(
            (shadow_integer - 62 * e) % R == 17,
            'integer shadow retains the original modulo-115 coset',
        )
        quotient = (shadow_integer - 17 - 62 * e) // R
        if i + 1 < len(word):
            shifts = {(0, 0): 111, (0, 1): 52, (1, 0): 108, (1, 1): 49}
            require(
                P * quotient % Q == shifts[e, word[i + 1]],
                'actual quotient gives the displayed two-piece shift',
            )
        y = (P * y + R * e) // Q
        require(
            y % P == -e % P and Q * y // P == previous_y,
            'native ceiling step has the displayed exact floor predecessor',
        )
        actual = ''
        for _ in range(7):
            actual += str(x & 1)
            x = T(x)
        require(
            actual == BLOCK[e] and 36 * y - 251 == R * x,
            'actual == BLOCK[e] and 36 * y - 251 == R * x',
        )
    boxes = shadow_intervals(word)
    counts = Counter((z[2] for z in boxes))
    transitions = Counter((f'{e}{f}' for e, f in zip(word, word[1:])))
    require(
        transitions['01'] - transitions['10'] == word[-1] - word[0],
        "transitions['01'] - transitions['10'] == word[-1] - word[0]",
    )
    return dict(
        word=''.join(map(str, word)),
        y0=str(y0),
        x0=str(x0),
        transitions=dict(transitions),
        shadow_boxes=dict(counts),
    )


def postbit_word(word):
    require(word[0] == 0, 'word[0] == 0')
    parity = ''.join((BLOCK[e] for e in word))
    r = branch(parity)[3]
    bits = len(parity) - 3
    mod = 1 << bits
    U = (r + 1) // 8
    target = U * pow(61, -1, mod) % mod
    require(target % 8 == 1, 'target % 8 == 1')
    rho = 0
    for k in range(3, bits):
        if pow(9, rho, 1 << k + 1) != target % (1 << k + 1):
            rho += 1 << k - 3
        require(
            pow(9, rho, 1 << k + 1) == target % (1 << k + 1),
            'pow(9, rho, 1 << k + 1) == target % (1 << k + 1)',
        )
    h = 2 * rho
    require(61 * pow(3, h, mod) % mod == U, '61 * pow(3, h, mod) % mod == U')
    return dict(
        word=''.join(map(str, word)),
        h=str(h),
        original=f'61*2^({h + 3})-1',
        paid=f'61*2^({h + 2})-1',
        prices=[['61', str(h + 3)], ['61', str(h + 2)]],
        postbit_blocks=max(0, len(word) - 2),
        postbit_shadow=dict(Counter((z[2] for z in shadow_intervals(word)[2:]))),
        expanded_full_orbit=False,
    )


def carry_step(d, k, e, p=3, c=1):
    if d > 0:
        if not k % 2:
            return (d, k // 2) if e == 0 else (d, (p * k + c - c * p**d) // 2)
        return (d + 1, (p * k + c) // 2) if e else (d - 1, (k - c * p ** (d - 1)) // 2)
    if d < 0:
        D, f = (-d, e ^ k % 2)
        if not k % 2:
            return (d, k // 2) if f == 0 else (d, (p * k + c - c * p**D) // 2)
        if f:
            return (d - 1, (p * k + c) // 2)
        return (d + 1, (k - c * p ** (D - 1)) // 2) if D > 1 else (0, -(k - c) // 2)
    if not k % 2:
        return (0, k // 2) if e == 0 else (0, p * k // 2)
    return (1, (p * k + c) // 2) if e else (-1, (c - p * k) // 2)


def advance_state(state, word):
    d, k = state
    for i, e in enumerate(map(int, word)):
        d, k = carry_step(d, k, e)
        if (d, k) == (0, 0):
            return ((d, k), i + 1)
    return ((d, k), None)


def graph_first_test(cap=100000, depth=22):
    todo = {(1, 2): ''}
    seen = {(1, 2)}
    rows, hit = ([], None)
    for k in range(depth):
        new = {}
        for state, word in todo.items():
            for digit in (0, 1):
                if k == 0 and digit != 0:
                    continue
                nxt, at = advance_state(state, BLOCK[digit])
                if at is not None:
                    hit = dict(
                        word=word + str(digit),
                        final_cut=at,
                        before=list(state),
                        after=list(nxt),
                    )
                    return dict(rows=rows, hit=hit)
                if nxt not in seen:
                    seen.add(nxt)
                    new[nxt] = word + str(digit)
        rows.append(
            dict(
                blocks=k + 1,
                new=len(new),
                all=len(seen),
                negative_delta=sum((s[0] < 0 for s in new)),
                delta_zero=sum((s[0] == 0 for s in new)),
            )
        )
        if not new or len(seen) >= cap:
            break
        todo = new
    return dict(rows=rows, hit=hit, finite_only=True)


def literal_carries(n, j, p=3, c=1, extra=32):
    m = n >> j
    require(m > 0, 'm > 0')
    actual_x, actual_y = (n, m)
    for _ in range(j):
        actual_x = T(actual_x, p, c)
    low_x = n % (1 << j)
    O = 0
    for _ in range(j):
        O += low_x & 1
        low_x = T(low_x, p, c)
    low_y, Qodd = (0, 0)
    for t in range(j, n.bit_length() + extra):
        bit = n >> t & 1
        e, f = ((low_x + bit) % 2, (low_y + bit) % 2)
        low_x = (p**e * (low_x + bit * p**O) + c * e) // 2
        low_y = (p**f * (low_y + bit * p**Qodd) + c * f) // 2
        O, Qodd = (O + e, Qodd + f)
        actual_x, actual_y = (T(actual_x, p, c), T(actual_y, p, c))
        if t + 1 >= n.bit_length():
            require(
                bit == (1 if t == n.bit_length() - 1 else 0),
                'bit == (1 if t == n.bit_length() - 1 else 0)',
            )
            require(
                (actual_x, actual_y) == (low_x, low_y),
                '(actual_x, actual_y) == (low_x, low_y)',
            )
    return [str(actual_x), str(actual_y)]


def state_replay(n, j, p=3, c=1, end=None):
    end = end or n.bit_length() + 32
    x, y = (n, n >> j)
    d, k = (0, n % (1 << j))
    ox, oy = (0, 0)
    for _ in range(j):
        d += k & 1
        k = T(k, p, c)
        ox += x & 1
        x = T(x, p, c)
    found = None
    for t in range(j, end):
        require(d == ox - oy, 'd == ox - oy')
        require(
            x == p**d * y + k if d >= 0 else y == p ** (-d) * x + k,
            'x == p ** d * y + k if d >= 0 else y == p ** (-d) * x + k',
        )
        if x == y and found is None:
            found = [t, t - j, d, str(k)]
        e = x & 1
        d, k = carry_step(d, k, e, p, c)
        ox, oy = (ox + e, oy + (y & 1))
        x, y = (T(x, p, c), T(y, p, c))
    return dict(end=end, first_aligned_meeting=found)


def controls():
    out = {}
    for p, c in ((3, 1), (3, -1), (5, 1)):
        out[f'{p},{c}'] = dict(
            domains=[branch(BLOCK[e], p, c)[3] for e in (0, 1)],
            deposits=[branch(BLOCK[e], p, c)[1] for e in (0, 1)],
            carries=[
                literal_carries(n, j, p, c)
                for n, j in ((9, 1), (270271, 5), (61 * (1 << 6897) - 1, 1))
            ],
            state_replay=[
                state_replay(n, j, p, c, end)
                for n, j, end in (
                    (9, 1, 40),
                    (270271, 5, 300),
                    (61 * (1 << 6897) - 1, 1, 7610),
                )
            ],
        )
    for seed, p, c, length in (
        (5, 3, -1, 3),
        (17, 3, -1, 11),
        (13, 5, 1, 7),
        (3, 5, 1, 5),
    ):
        x, word = (seed, '')
        for _ in range(length):
            word += str(x & 1)
            x = T(x, p, c)
        require(x == seed, 'x == seed')
    return out


def original_price_repair():
    """A genuinely cheaper inverse at a GE cut still need not pay the original."""
    h = 6894
    n, m = (61 * (1 << h + 3) - 1, 61 * (1 << h + 2) - 1)
    x = n
    for _ in range(h + 14):
        x = T(x)
    require(h + 14 > n.bit_length(), 'h + 14 > n.bit_length()')
    require(
        x % 128 == 91 and x % 9 == 4 and ((x + 1) % 8 == 4),
        'x % 128 == 91 and x % 9 == 4 and ((x + 1) % 8 == 4)',
    )
    z, remainder = divmod(8 * x - 5, 9)
    require(remainder == 0 and z > 0, 'remainder == 0 and z > 0')
    y, word = (z, '')
    for _ in range(3):
        word += str(y & 1)
        y = T(y)
    require(word == '110' and y == x, "word == '110' and y == x")
    ux, uz = ((x + 1) // 4, (z + 1) // 4)
    require(61 < uz < ux and z > n > m, '61 < uz < ux and z > n > m')
    native = {}
    for p, c in ((3, -1), (5, 1)):
        b = branch('110', p, c)
        value = F(8 * x - b[1], b[0])
        native[f'{p},{c}'] = dict(
            integer=value.denominator == 1, relation=f'8*x={b[0]}*z+{b[1]}'
        )
    return dict(
        original='61*2^6897-1',
        paid='61*2^6896-1',
        input_clock=h + 14,
        inverse='(8*x-5)/9',
        local_price_drop=True,
        original_price_drop=False,
        in_literal_prefix_bank=False,
        target_bits=x.bit_length(),
        inverse_bits=z.bit_length(),
        inverse_core_bits=uz.bit_length(),
        native_controls=native,
    )


def run():
    rng = random.Random(1)
    random14 = [rng.randrange(2) for _ in range(14)]
    words = {
        'seed1_14': random14,
        'alternating64': [i % 2 for i in range(64)],
        'thue_morse128': [i.bit_count() % 2 for i in range(128)],
        'overlap64': [0, 1, 1, 1, 1, 1, 0, 0] * 8,
    }
    no_triple = {}
    for w in ([0, 0], [0, 1, 0], [0, 1, 1, 0]):
        lo, hi, state = shadow_intervals(w)[0]
        require(hi < A, 'hi < A')
        no_triple[''.join(map(str, w))] = [str(lo), str(hi)]
    require(F(2, P + Q) > F(1, P), 'F(2, P + Q) > F(1, P)')
    out = dict(
        finite={k: finite_word(w) for k, w in words.items()},
        postbit={k: postbit_word(w) for k, w in words.items()},
        no_triple=no_triple,
        shadow_span_floor=str(F(2, P + Q)),
        critical_width=str(F(1, P)),
        graph=graph_first_test(),
        controls=controls(),
        original_price_repair=original_price_repair(),
    )
    return out
