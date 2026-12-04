"""Exact rational bridge and tail constants through twenty-one blocks."""
from fractions import Fraction as F

from .blocks import require
from .log_bounds import ln_bounds
from .power_crossing_guard import clock_bound, farey_neighbors


def checks():
    l2, u2 = ln_bounds(F(2), N=160)
    l3, u3 = ln_bounds(F(3), N=160)
    alo, ahi = l3/u2, u3/l2
    midpoint = (alo+ahi)/2
    H, M, J = 1 << 41, 1 << 33, 21
    coefficient = sum(F(8, 5)**i for i in range(J)).__ceil__()
    require(coefficient == 32237, 'clock coefficient')
    rows = []
    for mode, intervals in (('boundary', ((64, 256), (256, H))),
                            ('ordinary', ((40, 128), (128, H)))):
        for lo, hi in intervals:
            N = clock_bound(hi, J)
            lower, upper = farey_neighbors(midpoint, N)
            require(lower < alo < ahi < upper, 'certified logarithm enclosure')
            delta = upper-ahi
            X = 1 << lo
            if mode == 'boundary':
                L = 1
                while 3**L < X+2:
                    L += 1
                ratio = L*delta*l2/(J*(F(1, 3*X)+F(4, 3*(1 << L))))
            else:
                ratio = 3*X*delta*l2
            require(ratio > 1, 'finite height bridge')
            rows.append(dict(mode=mode, lo=lo, hi=hi, N=N, lower=str(lower),
                             upper=str(upper), margin_millionths=(ratio*10**6).__floor__()))
    require((5*J).bit_length() == 7, 'constant logarithm bound')
    require((3*coefficient*(H+3)).bit_length() == 58, 'coefficient logarithm bound')
    require((coefficient*(H+3)).bit_length() == 56, 'clock logarithm bound')
    require(F(5*H, 16)-7 > 59*M and F(5, 16) > F(M, H+3), 'boundary tail')
    require(F(H, 2) > 56+59*M and F(1, 2) > F(M+1, H+3), 'ordinary tail')
    require(F(32, 27)**J*3**41 < 8**41, 'A below 3T at boundary crossing')
    return dict(J=J, coefficient=coefficient, H=H, M=M, rows=rows)
