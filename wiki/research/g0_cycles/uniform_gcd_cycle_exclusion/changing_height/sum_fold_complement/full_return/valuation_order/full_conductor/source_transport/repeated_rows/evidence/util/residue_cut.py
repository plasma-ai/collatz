"""A complete changed-forcing test of shortening at equal joint residues."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys

UTIL = Path(__file__).resolve().parents[3] / "evidence" / "util"
sys.path.insert(0, str(UTIL))
from paired import build, numerator, period


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def main():
    H, B = 4, 16
    gamma = [1, 3, 5, 5, 2, 5]
    beta = gamma * 2
    rev = {3, 8, 11}
    ph, literal = build(H, beta, rev)
    f = lcm(*(x.denominator for pair in ph for x in pair))
    ph = [(f * ell, f * sig) for ell, sig in ph]
    need(period(gamma) == 6 and period(literal) == 24, 'original primitive periods')
    for i, (ell, sig) in enumerate(ph):
        need(ell.denominator == sig.denominator == 1 and int(ell) % 2 == int(sig) % 2 == 1,
             'complete ordinary inverse phases')
        a = beta[i]
        ee, es = (a + H, a - H) if i in rev else (a, a)
        nxt = ((3 * ell + f) / (1 << ee), (3 * sig + f) / (1 << es))
        if i in rev:
            nxt = nxt[::-1]
        need(nxt == ph[(i + 1) % len(ph)], 'literal full source transport')
    S = [ell + B * sig for ell, sig in ph]
    W = [ell - B * sig for ell, sig in ph]
    z = [s / (B + 1) for s in S]
    w = [v / (B - 1) for v in W]
    need(all(x.denominator == 17 for x in z) and all(x.denominator == 5 for x in w),
         'both actual normalized denominator planes')
    t, a = len(beta), sum(beta)
    gd = gcd(pow(2, a, B + 1) - pow(3, t, B + 1), B + 1)
    gm = gcd(pow(2, a, B - 1) + pow(3, t, B - 1), B - 1)
    need((gd, gm) == (17, 5), 'both coarse residual guards')
    end = 4
    dz, dw = z[end] - z[0], w[end] - w[0]
    need(dz.denominator == dw.denominator == 1, 'the two actual fractional planes both return')
    arc = gamma[:end]
    X, Y = 1 << sum(arc), 3 ** len(arc)
    D, M = X - Y, X + Y
    qD, qM = D // gcd(D, B + 1), M // gcd(M, B - 1)
    short, shortword = build(H, arc, {len(arc) - 1}, f=f)
    shortS = [ell + B * sig for ell, sig in short]
    shortW = [ell - B * sig for ell, sig in short]
    need(shortS[0] == S[0] + (B + 1) * X * dz / D, 'exact complete sum correction')
    need(shortW[0] == W[0] + (B - 1) * X * dw / M, 'exact complete difference correction')
    need(int(dz) % qD != 0 and int(dw) % qM == 0, 'the arc difference conductor passes but the sum conductor fails')
    need(all(x.denominator == 137 for x in shortS) and all(x.denominator == 1 for x in shortW),
         'all phases of the shorter fixed point retain the same conductor failure')
    need(all(ell.denominator == sig.denominator == 137 for ell, sig in short),
         'the shorter inverse grid is nonordinary at every phase')
    out = dict(H=H, forcing=f, gamma=gamma, repetitions=2, reversals=sorted(rev),
               original_primitive_period=len(literal), actual_sum_denominator=17,
               actual_difference_denominator=5, guards=[gd, gm],
               cut_indices=[0, end], initial_pair=list(map(str, ph[0])),
               second_pair=list(map(str, ph[end])),
               normalized_sum_increment=str(dz), normalized_difference_increment=str(dw),
               arc=dict(length=len(arc), total=sum(arc), D=D, M=M, q_D=qD, q_M=qM,
                        sum_increment_residue=int(dz) % qD, difference_increment_residue=int(dw) % qM),
               shortened_initial_pair=list(map(str, short[0])),
               shortened_S_denominator=137, shortened_W_denominator=1,
               scope='changed forcing; H4; refutes automatic shortening from both fractional residues, not E_min')
    return out


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
