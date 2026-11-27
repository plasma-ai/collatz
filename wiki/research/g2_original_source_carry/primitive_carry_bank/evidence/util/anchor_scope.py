"""Exact limits of replacing a positive rational centre by an integer anchor."""
from .core import require
from fractions import Fraction as F

def native_step(x, p=3, sigma=1):
    require(x.denominator % 2, 'anchor_scope: x.denominator % 2')
    return (p * x + sigma) / 2 if x.numerator % 2 else x / 2

def main():
    for d in (7, 8, 16, 32, 64, 123):
        x = -F(17, 11 * 3 ** (d - 3))
        k = 0
        odds = 0
        while x.denominator % 3 == 0:
            odds += x.numerator % 2
            x = native_step(x)
            k += 1
        require(odds == d - 3 and x.denominator == 11 and (x > 0), 'anchor_scope: odds == d - 3 and x.denominator == 11 and (x > 0)')
        first = x
        seen = {}
        word = ''
        for t in range(20000):
            if x in seen:
                start = seen[x]
                break
            seen[x] = t
            word += str(x.numerator % 2)
            x = native_step(x)
            require(x.denominator == 11, 'anchor_scope: x.denominator == 11')
        else:
            raise AssertionError(('finite cycle search cap', d))
        print('CONSTANT_DEPTH_THREE_CENTRE', 'd', d, 'clearing_clock', k, 'first_denominator_11', str(first), 'cycle_start', str(x), 'preperiod', start, 'period', word[start:], flush=True)
    x = -F(17, 3 ** 5)
    signed_word = ''
    while x.denominator > 1:
        signed_word += str(x.numerator % 2)
        x = native_step(x, 3, -1)
    require(x < 0, 'anchor_scope: x < 0')
    print('SIGNED_CLEARING_CONTROL', 'q', 5, 'integer', int(x), 'word', signed_word)
    x = -F(17, 3 ** 5)
    for _ in range(100):
        x = native_step(x, 5, 1)
        require(x.denominator == 3 ** 5, 'anchor_scope: x.denominator == 3 ** 5')
    print('QUINARY_CLEARING_CONTROL', 'q', 5, 'denominator_retained', 3 ** 5, 'exact_scope', 'coprime multiplier 5 cannot clear a factor of 3')
    for p, sigma, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for x0 in starts:
            x = F(x0)
            seen = set()
            while x not in seen:
                seen.add(x)
                x = native_step(x, p, sigma)
            require(x == x0, 'anchor_scope: x == x0')
            print('NATIVE_POSITIVE_CYCLE', p, sigma, x0, len(seen))
    print('ALL SCOPE AND NATIVE CONTROL CHECKS PASS.')
if __name__ == '__main__':
    main()
