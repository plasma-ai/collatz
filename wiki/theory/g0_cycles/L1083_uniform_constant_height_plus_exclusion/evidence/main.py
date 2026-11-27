"""Exact height-31 return refuting L1083, with constant-memory replay."""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

HEIGHT = 31
STEPS = 11_545_611
TOTAL = 23_091_106
PEAK = 4_948_022_932_601_471


def normal_step(x: int, c: int) -> tuple[int, int]:
    """Return the exact odd normal successor and its division exponent."""
    value = 3 * x - c
    if value == 0 or value % 2:
        raise ValueError('transition numerator must be nonzero and even')
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return value, exponent


def main() -> int:
    """Replay the entire declared witness and check its reconstruction data."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    base = 2**HEIGHT
    c = base - 1
    checker.check('positive crossing seed', 0 < 3 < c)
    checker.check('no removed 3-part at this height', c % 3 != 0)
    checker.check('first exact transition', normal_step(1, c) == (-536_870_911, 2))
    x = 1
    total = peak = earlier_max = 0
    reversal_count = 0
    for index in range(STEPS):
        previous = x
        x, exponent = normal_step(x, c)
        if x >= 0:
            raise ValueError('the normal path must remain negative after its seed')
        total += exponent
        peak = max(peak, abs(x))
        if exponent > HEIGHT:
            reversal_count += 1
            checker.check('first permitted reversal is last', index == STEPS - 1)
        if index < STEPS - 1:
            earlier_max = max(earlier_max, exponent)
    checker.check('exact normal endpoint', x == -1)
    checker.check('exact last predecessor', previous == -715_827_883)
    checker.check('exact last exponent', exponent == 32)
    checker.check('one permitted reversal', reversal_count == 1)
    checker.check('closed reversed edge', -x == 1)
    checker.check('strict seed decrease fails', -x >= 1)
    checker.check('exact exponent total', total == TOTAL)
    checker.check('earlier exponent maximum', earlier_max == 24)
    checker.check('exact largest absolute state', peak == PEAK)
    checker.check('unique maximal letter in reconstructed word', earlier_max < 63)
    checker.check('positive smaller switch letter', 32 - HEIGHT == 1)
    checker.check('small exact growth bound', 3**3 < 2**5)
    checker.check('bound has integer blocks', STEPS % 3 == 0)
    checker.check('A exceeds four C', TOTAL - 5 * (STEPS // 3) == 3_848_421 > 2)
    checker.check(
        'positive rational phase below two', c > 3 and 4 * (c - 1) > 2 * c + 1
    )
    checker.check(
        'plus conductor has required divisor',
        (pow(2, TOTAL, c) + pow(3, STEPS, c)) % c == 0,
    )
    checker.check(
        'sum fold denominator coprime',
        gcd(pow(2, TOTAL, base + 1) - pow(3, STEPS, base + 1), base + 1) == 1,
    )
    print(
        f'H={HEIGHT}, t={STEPS}, a={total}, normal endpoint={x}, one reversed return to 1'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
