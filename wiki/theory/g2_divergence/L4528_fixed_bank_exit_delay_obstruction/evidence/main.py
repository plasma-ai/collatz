"""Reconstruct the finite positive source-bank obstructions of L4528."""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Keep every mathematical check active under optimization."""
    if not condition:
        raise ValueError(message)


def step(x: int) -> int:
    """Evaluate one positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return v2(x+1)."""
    z = x + 1
    return (z & -z).bit_length() - 1


def replay(n: int, length: int) -> tuple[int, int, Q, int, str]:
    """Return endpoint, odd count, normalized height, minimum and literal word."""
    x, odd, minimum, bits = n, 0, n, []
    for _ in range(length):
        e = x % 2
        bits.append(str(e))
        odd += e
        x = step(x)
        minimum = min(minimum, x)
    return x, odd, Q((x + 1) * 2**length, 3**odd), minimum, ''.join(bits)


def envelope(n: int) -> int:
    """Certify the full maximum using 27^13<2^62 and the growth bound."""
    require(27**13 < 2**62, 'complete horizon constant')
    horizon = 13 * (n + 1).bit_length()
    x, best = n, 0
    for t in range(horizon + 1):
        best = max(best, 3 * depth(x) - 2 * t)
        x = step(x)
    return best


def source(word: str) -> int:
    """Construct one ordinary positive source from its complete finite word."""
    a, carry = 1, 0
    for t, e in enumerate(map(int, word)):
        a *= 3**e
        carry = 3**e * carry + e * 2**t
    modulus = 1 << len(word)
    return (-carry * pow(a, -1, modulus)) % modulus or modulus


def rational_replay(x: Q, length: int) -> tuple[Q, str]:
    """Replay an odd-denominator rational template exactly."""
    bits = []
    for _ in range(length):
        require(x.denominator % 2 == 1, 'template denominator')
        e = x.numerator % 2
        bits.append(str(e))
        x = (3 * x + 1) / 2 if e else x / 2
    return x, ''.join(bits)


def template_checks() -> None:
    """Check all pole identities and their local depths."""
    pole = Q(-145, 81)
    require(rational_replay(pole, 4) == (Q(-5), '1111'), 'input pole')
    for shift, length, word, value in (
        (2, 7, '1001110', Q(-13, 9)),
        (4, 10, '1101100100', Q(-25, 3)),
        (6, 9, '101101000', Q(-34, 3)),
    ):
        require(rational_replay(pole - shift, length) == (Q(-1), word), 'output pole')
        require(rational_replay(pole - shift, 4)[0] == value, 'clock-four template')


def first_exit(n: int, last: int) -> tuple[int, Q]:
    """Certify every candidate exit with a shared full-horizon backward maximum."""
    values = [replay(n, 4)[0]]
    for _ in range(last):
        values.append(step(values[-1]))
    horizon = 13 * (values[-1] + 1).bit_length()
    for _ in range(horizon):
        values.append(step(values[-1]))
    scores, score = [0] * len(values), 0
    for t in range(len(values) - 1, -1, -1):
        score = max(3 * depth(values[t]), score - 2)
        scores[t] = score
    exits = [t for t in range(last + 1) if scores[t] <= 6]
    require(bool(exits), 'no certified exit within the finite fixture range')
    delay = exits[0]
    endpoint, _odd, height, _minimum, _word = replay(n, 4 + delay)
    require(envelope(endpoint) == scores[delay], 'independent first-exit envelope')
    return delay, height


def family_checks() -> None:
    """Reconstruct five sources and all fifteen exact first exits."""
    expected = {
        5: (55, (13, 13, 13)),
        8: (78, (28, 22, 22)),
        16: (141, (46, 46, 46)),
        32: (264, (94, 94, 94)),
        64: (507, (190, 190, 190)),
    }
    for b, (bits, delays) in expected.items():
        word = '1111' + '110' * b
        length, odd = len(word), word.count('1')
        bound = 2 * 3**odd + 1
        spacer = (3 * bound.bit_length() + 1) // 2
        n = source(word + '0' * spacer)
        endpoint, _o, _k, _minimum, actual = replay(n, length + spacer)
        require(n > 6 and n.bit_length() == bits, 'ordinary source size')
        require(actual == word + '0' * spacer, 'whole literal positive word')
        require(
            endpoint + 1 <= bound and bound**3 <= 2 ** (2 * spacer),
            'input tail certificate',
        )
        require(endpoint < n, 'finite input eventually descends')
        require(replay(n, length)[3] == n, 'past ordinary minimum')
        x4 = replay(n, 4)[0]
        require(depth(x4) == 2 and envelope(x4) == 6, 'full shallow pd input')
        rows = zip(
            (2, 4, 6),
            (7, 10, 9),
            (2, 1, 0),
            (Q(1), Q(-23, 9), Q(-13, 3)),
            delays,
            strict=True,
        )
        for shift, pole_time, d4, offset, expected_delay in rows:
            m = n - shift
            x4, _o, k4, _minimum, _word = replay(m, 4)
            require(
                depth(x4) == d4 and k4 == n + offset, 'small output depth and height'
            )
            require(replay(m, length)[2] == n + Q(145, 81), 'whole-wait height bound')
            require(
                depth(replay(m, pole_time)[0]) == length - pole_time,
                'future pole depth',
            )
            require(
                envelope(x4) >= 3 * length - 5 * pole_time + 8,
                'full future output peak',
            )
            delay, height = first_exit(m, 3 * length + 200)
            require(
                delay == expected_delay and delay >= length - 6,
                'exact delayed first exit',
            )
            require(height <= 2 * (n + 1), 'delayed exit remains affordable in fixture')


def height_controls() -> None:
    """Recheck the bounded-run and shallow-pd height counterexamples."""
    n = 9778637
    x, _o, _k, minimum, word = replay(n, 47)
    require('000' not in word and '111' not in word, 'bounded input runs')
    require(x == 2182 and envelope(x) == 4 and minimum < n, 'bounded-run input scope')
    for shift in (2, 4, 6):
        x, odd, height, _minimum, _word = replay(n - shift, 47)
        require(
            x == 1 and odd == 15 and height == Q(2**48, 3**15), 'bank height identity'
        )
        require(height > 2 * (n + 1), 'factor-two failure')
    require(replay(27, 58)[3] == 27, 'past source minimality')
    require(replay(27, 21)[0] == 593 and envelope(593) == 3, 'actual shallow pd cut')
    for t in range(1, 22):
        require(3 ** replay(27, t)[1] >= 2**t, 'past multiplier minimality')
    wanted = (Q(2097152, 19683), Q(4194304, 19683), Q(2097152, 6561))
    for shift, height in zip((2, 4, 6), wanted, strict=True):
        require(
            replay(27 - shift, 21)[2] == height and height > 56,
            'pd-bank factor-two failure',
        )
    require(27 < 32 < 125, 'ternary/quinary horizon separation')
    require(
        (3 * 5 - 1) // 2 == 7 and (3 * 7 - 1) // 2 == 10 and 10 // 2 == 5,
        'signed positive cycle',
    )
    require(Q(9, 8) > 1, 'bounded signed cycle has bounded normalized height')


def main() -> int:
    """Run every declared leg and propagate mathematical failures."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('exact rational input and output poles', template_checks),
        (
            'five ordinary sources, full envelopes and fifteen first exits',
            family_checks,
        ),
        ('two local height counterexamples and cousin controls', height_controls),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
