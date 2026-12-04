"""Exact witnesses for the stated scope limits; no all-height lower count."""
from fractions import Fraction as F
from common import need, raw_block
y, t, A, last = raw_block(383, 8, 3, 1)
need((y, t, A) == (205, 7, 12), 'final overshoot defeats the count-only shortcut')
need(3 ** 7 > 2 ** 10 and 66 * 8 <= 700 < 99 * 8, 'large first count still passes the proposed count margins')
ell = F(158497, 100000)
need(F(11, 4) * (ell ** 32 - 1) / (ell - 1) < 12000000, 'fixed 32-block odd-edge coefficient')
print('PASS exact count-only failure and corrected finite horizon coefficient')
