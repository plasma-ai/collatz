"""First test of grouping at new minima of the actual odd-count defect.

One fixed, originally paid positive pair is retained along each entire word.
This checks the capital margin, not an infinite uniform deposit bound.
"""

from fractions import Fraction as F
from .core import P, I, w, original, trace, price, require, C6
from .size_charge import binary_size


def check_path(path):
    head = P+w(8)*2+w(16)+w(32)
    future = ''.join(w(r) for r in path)
    n = original(head+future+I*6)
    m = F(129*n-239, 256)
    require(m.denominator == 1 and price(int(m)) < price(n), 'same originally paid source')
    x = trace(n, len(head))[0][-1]
    y = trace(int(m), len(head))[0][-1]
    xs, px, _, iw = trace(x, len(future))
    ys, py, _, ow = trace(y, len(future))
    require(iw == future, 'complete actual input word')
    af = F(43, 6912)
    require(y+1 == af*(x+1)+F(569, 576), 'actual F state')
    t = prev = 0
    a_start = af
    counts = 0
    longest = 0
    peak_ratio = F(0)
    for r in path:
        t += 3*r+1
        a_end = af*py[t]/px[t]
        if a_end >= a_start:
            continue
        H, G = px[t]/px[prev], py[t]/py[prev]
        lam = a_end/a_start
        X, Xn = xs[prev]+5, xs[t]+5
        A = F(ys[t]+1)/G-(ys[prev]+1)
        cap = a_start*a_start*X
        margin = cap-a_end*a_end*Xn/G
        B_over_H = F(Xn)/H-X
        require(lam <= F(1, 3), 'integer defect drops by at least one')
        require(0 <= B_over_H <= C6-4, 'complete input-center deposit bound')
        require(margin == a_start*a_start*((1-lam)*X-lam*B_over_H), 'capital margin identity')
        require(margin >= cap/2 and A > 0, 'adaptive group pays at least half its capital')
        require('0' in ow[prev:t], 'each record group contains an output even step')
        peak_ratio = max(peak_ratio, A/cap)
        longest = max(longest, t-prev)
        counts += 1
        prev, a_start = t, a_end
    print('Path blocks', len(path), 'original bits', n.bit_length(), 'record groups', counts,
          'longest finite group', longest, 'unfinished final clocks', t-prev,
          'finite max A/capital', binary_size(peak_ratio))


def main():
    for word in ([12, 8]*12, [6, 20, 7]*12, [6, 7, 8, 12, 20, 32]*8):
        check_path(word)
    print('PASS: adaptive grouping survives the two failed one-block budgets.')
