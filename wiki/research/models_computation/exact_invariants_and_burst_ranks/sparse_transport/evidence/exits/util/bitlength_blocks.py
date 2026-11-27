"""Source-preserving bitlength-block first test after the r2 tail.

The one-block proportional-loss claim is refuted by a whole compatible
family. Several longer blocks are diagnostics, not a universal estimate.
All constructed starts retain the same p,q,K,e and full ternary source guard.
"""

from util import source_transfer as a


def block(n, c=3, d=1):
    length = n.bit_length()
    value = n
    odd = carry = bursts = 0
    for t in range(length):
        nxt = a.shortcut(value, c, d)
        if value % 2:
            carry = c * carry + d * 2**t
            odd += 1
            bursts += int(not nxt % 2)
        value = nxt
    a.need(2**length * value == c**odd * n + carry, 'literal block identity')
    a.need(
        value > 0 and value.bit_length() <= c.bit_length() * length + 1,
        'elementary block cost bound',
    )
    return value, length, odd, bursts


def counterexample_path(x, R, source_clock, source_Q):
    """Check rank at every Q change; intermediate literal steps keep pi.

    This avoids recomputing the same large valuation thousands of times
    during one odd run. The first three blocks must have no internal payment.
    """
    minimum = a.rank(x)
    first = None
    rows = []
    for k in range(1, 5):
        length = x.bit_length()
        for _ in range(length):
            nxt = a.T(x)
            source_clock += 1
            if x % 2 and not nxt % 2:
                source_Q += 1
                rr = a.rank(nxt)
                minimum = min(minimum, rr)
                if first is None and rr < R:
                    first = {'literal_clock': source_clock, 'Q_clock': source_Q}
            x = nxt
        if k <= 3:
            a.need(first is None and minimum >= R, 'entire first three blocks unpaid')
        rows.append(
            {
                'block': k,
                'end_literal_clock': source_clock,
                'end_Q_clock': source_Q,
                'minimum_rank_bits': minimum.bit_length(),
                'first_payment': first,
            }
        )
    a.need(
        first is not None and first['literal_clock'] == 16247,
        'fourth-block first rank payment',
    )
    return rows


def run():
    p, q, K, e = 1, 1, 4, 1
    pars = a.r2_parameters(p, q, K)
    aa, b, L, M, v0 = pars
    rows = []
    counterexample = None
    for J in (64, 128, 256, 512, 1024, 4096):
        modulus = 3**K * M
        w0 = (3**K * v0 + 2**e - 1) * pow(2, -(e + J), modulus) % modulus
        if not w0 % 2:
            w0 += modulus
        for lift in (0, 1, 7):
            w = w0 + 2 * modulus * lift
            v, rem = divmod(2 ** (e + J) * w + 1 - 2**e, 3**K)
            a.need(rem == 0 and (v - v0) % (2 * M) == 0, 'new family full source guard')
            n, R, X, Y, z = a.r2_rebuild(p, q, K, v, pars)
            x = 2**J * w - 1
            a.need(
                3**K * v - 1 == 2**e * x and a.v2(3**K * v - 1) == e,
                'actual second tail',
            )
            a.need(
                a.word(n, L + 3 * q + K + e)[3] == x,
                'unchanged source literal endpoint',
            )
            initial = x
            bits = [x.bit_length()]
            odds = []
            clocks = []
            paid = []
            source_clock = L + 3 * q + K + e
            for k in range(1, 9):
                x, length, odd, bursts = block(x)
                source_clock += length
                if k == 1:
                    d = initial.bit_length() - J
                    a.need(
                        x * 2**d >= 3**J * w - 1,
                        'unbounded one-block growth lower bound',
                    )
                bits.append(x.bit_length())
                odds.append(odd)
                clocks.append(source_clock)
                paid.append(a.rank(x) < R)
            if J == 4096 and lift == 1:
                a.need(
                    not any(paid[:3]) and paid[3],
                    'three-block source-rank counterexample',
                )
                a.need(
                    n.bit_length() == 4186 and bits[3] == 4232, 'counterexample sizes'
                )
                prefix_value = n
                prefix_bursts = 0
                for _ in range(L + 3 * q + K + e):
                    next_value = a.T(prefix_value)
                    prefix_bursts += int(prefix_value % 2 and not next_value % 2)
                    a.need(a.rank(next_value) >= R, 'entire original prefix unpaid')
                    prefix_value = next_value
                a.need(
                    prefix_value == initial and prefix_bursts == 20 + 2 * p + q,
                    'prefix original clocks',
                )
                counterexample = counterexample_path(
                    initial, R, L + 3 * q + K + e, 20 + 2 * p + q
                )
            a.need(x**10 < n**9, 'finite eight-block panel; not a uniform theorem')
            rows.append(
                {
                    'J': J,
                    'lift': lift,
                    'source_bits': n.bit_length(),
                    'source': str(n) if J <= 128 or (J == 4096 and lift == 1) else None,
                    'w': str(w),
                    'w_bits': w.bit_length(),
                    'boundary_bits': initial.bit_length(),
                    'block_bits': bits,
                    'odd_counts': odds,
                    'first_paid_block': next(
                        (i + 1 for i, pay in enumerate(paid) if pay), None
                    ),
                    'eighth_block_power_test': x**10 < n**9,
                    'literal_clocks': clocks,
                }
            )
    controls = []
    for c, d in ((3, -1), (5, 1)):
        for J in (128, 512, 1024):
            n = 2**J - 1
            x = n
            bits = [J]
            for _ in range(8):
                x, _, _, _ = block(x, c, d)
                bits.append(x.bit_length())
            controls.append(
                {
                    'c': c,
                    'd': d,
                    'J': J,
                    'block_bits': bits,
                    'eighth_block_power_test': x**10 < n**9,
                }
            )
    return {
        'scope': '18 exact compatible r2 families; no uniform multi-block conclusion',
        'r2': rows,
        'three_block_counterexample_path': counterexample,
        'large_controls': controls,
    }
