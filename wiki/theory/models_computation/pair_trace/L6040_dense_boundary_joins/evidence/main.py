"""Replay full-conductor joining families and close the doubled-source pools.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick perform the same full check, normally under ten seconds
and below 1 GiB. Dependencies: Python and the repository tools package.
All arithmetic is integer or rational. Finite family tests are checks of
the written formulas; the all-j counterexample uses a complete finite
positive-source pool and verified cycle attenuation, not a length cutoff.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def data(word, multiplier=3):
    carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            carry = multiplier * carry + 2**i
    return len(word), word.count('1'), carry


def replay(n, word):
    x = n
    for bit in word:
        require(x % 2 == int(bit), 'incorrect intermediate parity')
        x = (3 * x + 1) // 2 if bit == '1' else x // 2
    return x


def families():
    count = 0
    for base, residue, modulus, gain in (
            ('11110', 60, 81, F(81, 64)),
            ('11110110', 159, 729, F(729, 512))):
        s, p, c = data(base)
        for d in (2, 3, 4, 5, 8, 12, 24, 48):
            original = '1' * d + '01'
            tail = '1' * (d + 1) + '00'
            incoming = base + tail
            t, odd, cw = data(original)
            length, count_in, cv = data(incoming)
            binary = (-cw * pow(3**odd, -1, 2**t)) % 2**t
            n = binary + 2**t * ((residue - binary) * pow(2**t, -1, modulus) % modulus)
            numerator = (2 * n + 1) * 2**s - c
            require(numerator % 3**p == 0, 'missing prepended conductor')
            source = numerator // 3**p
            require(0 < source < n, 'source improvement failed')
            endpoint = replay(n, original)
            require(replay(2 * n + 1, tail) == endpoint, 'doubled tail equation')
            require(replay(source, incoming) == endpoint, 'whole incoming parity word')
            require(2**length * endpoint - cv == 3**count_in * source, 'whole head conductor')
            require(F(3**count_in * 2**t, 3**odd * 2**length) == gain, 'relative clock')
            control = 2 * data(original, 5)[2] - data(tail, 5)[2] - 5**odd
            require(control % 5 != 0, 'five-map control unexpectedly passes')
            count += 1
    require(replay(303, '111101') == replay(239, '11110' + '1111100') == 1154,
            'first literal family member')
    require(replay(159, '1111101') == replay(111, '11110110' + '11111100') == 911,
            'second literal family member')
    return count


def doubled_pool(n):
    maximum, gains = 0, []
    for source in range(1, n + 1):
        x, p, t = source, 0, 0
        seen = {}
        while x not in seen:
            require(t < 10000, 'source pool did not close')
            seen[x] = (p, t)
            maximum = max(maximum, x)
            quotient, remainder = divmod(x + 1, n + 1)
            if not remainder and quotient >= 2 and quotient & (quotient - 1) == 0:
                j = quotient.bit_length() - 1
                if 3**p > 2**(t + j):
                    gains.append((source, x, p, t, j))
            bit = x & 1
            x = (3 * x + 1) // 2 if bit else x // 2
            p += bit
            t += 1
        old_p, old_t = seen[x]
        require(3**(p - old_p) < 2**(t - old_t), 'nonattenuating pool cycle')
    return maximum, gains


def envelope_counterexamples():
    x, p = 27, 0
    for _ in range(11):
        bit = x & 1
        p += bit
        x = (3 * x + 1) // 2 if bit else x // 2
    require((x, p) == (91, 8) and 3**p > 2**12, 'n=45 envelope counterexample')
    require(replay(111, '11110110') == 319 and F(729, 256) > 2,
            'n=159 envelope counterexample')
    require(replay(15, '11') == 35 and F(9, 4) > 2, 'offset-five counterexample')
    return True


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('sixteen CRT-compatible actual joining heads and five-map controls', families() == 16)
    checker.check('false general boundary-envelope inequalities', envelope_counterexamples())
    pools = {n: doubled_pool(n) for n in (7, 27, 31, 159)}
    checker.check('all doubled boundaries fail to gain at original 27', pools[27] == (4616, []))
    checker.check('negative and positive finite-pool calibrations',
                  not pools[7][1] and not pools[31][1] and len(pools[159][1]) == 34)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
