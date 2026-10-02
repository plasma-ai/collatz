"""Exact brackets for B(3,512)^(1/512) and B(5,256)^(1/256), and the
Scope paragraph's '2^(477/512)' / '~1.907' display, by integer
comparisons only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author

def bracket(B, L, scale):
    # largest x with x^L <= B * scale^L
    lo, hi = 1, 4 * scale
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** L <= B * scale ** L:
            lo = mid
        else:
            hi = mid - 1
    return lo

for m, L in [(3, 512), (5, 256)]:
    B = min(author.colsum_from_zero(w) for w in author.interval_blocks(m, L))
    x = bracket(B, L, 10 ** 6)
    print('m=%d L=%d: B^(1/L) in [%d, %d) / 10^6 ; bit_length(B) = %d' % (m, L, x, x + 1, B.bit_length()))
    # nearest 2^(t/L): largest t with 2^t <= B
    t = B.bit_length() - 1
    print('   2^%d <= B < 2^%d, i.e. B^(1/L) in [2^(%d/%d), 2^(%d/%d))' % (t, t + 1, t, L, t + 1, L))
    # how close to 2^477 (ratio B / 2^(t+1) as float for display only)
    print('   B / 2^%d = %.6f (display only)' % (t + 1, B / 2 ** (t + 1)))
    if m == 3:
        print('   2^(477/512) = %.6f, 2^(476/512) = %.6f (display only)' % (2 ** (477 / 512), 2 ** (476 / 512)))
        print('   the card display ~1.907 vs bracket above')
    # cell (in author order) attaining the min and its first letters
    sums = [author.colsum_from_zero(w) for w in author.interval_blocks(m, L)]
    i = sums.index(B)
    print('   argmin cell (author order) = %d of %d; block prefix = %s' % (i, L, author.interval_blocks(m, L)[i][:12]))
