"""An exact q=2 return to the same mixed relation, preserving the paid head."""
from .common import require
from fractions import Fraction
from .progression_return import original, end, affine
F2 = 'OEOOEOEEEEOOEO'
G2 = 'OOOOOOEOOEOOOE'
FR = 'OOEOOOOOEOEOOEO'
GR = 'EOOOEEOEEEOOEEO'

def main():
    A, C, D = affine(FR)
    a, c, d = affine(GR)
    require(D == d and A == 81 * a and (C == 9 * (c - 5 * a) + 2 * D), 'D == d and A == 81 * a and (C == 9 * (c - 5 * a) + 2 * D)')
    require(end(27, FR) == 155 and end(9 * 27 - 5, GR) == 17, 'end(27, FR) == 155 and end(9 * 27 - 5, GR) == 17')
    F = F2 + FR
    G = G2 + GR
    A, C, D = affine(F)
    a, c, d = affine(G)
    require(D == d and 9 * A == 9 * a and (2 * A + C == 9 * c + 2 * D), 'D == d and 9 * A == 9 * a and (2 * A + C == 9 * c + 2 * D)')
    residue = -c * pow(a, -1, d) % d
    require(residue > 0, 'residue > 0')
    v = end(residue, G)
    require(end(9 * residue + 2, F) == 9 * v + 2, 'end(9 * residue + 2, F) == 9 * v + 2')
    require(0 < v < residue and a < d, '0 < v < residue and a < d')
    lifts = []
    for r, branch in ((8, 'EE'), (6, 'EO'), (12, 'EE'), (12, 'EO')):
        B = original(239, r, 2, branch, source_v3_at_least=2)
        n0 = B['n']
        S = B['F']
        AA, CC, DD = affine(S)
        period = 9 * DD
        increment = 9 * AA
        t = (27 - B['terminal']) * pow(increment, -1, 1 << 15) % (1 << 15)
        n = n0 + period * t
        m = (243 * n + 35) // 256
        W = 'O' * r + branch
        u = end(m, W)
        Z = end(n, S)
        require(end(u, G2) == 9 * Z - 5 and Z % (1 << 15) == 27, 'end(u, G2) == 9 * Z - 5 and Z % (1 << 15) == 27')
        vp = end(9 * Z - 5, GR)
        require(end(Z, FR) == 9 * vp + 2, 'end(Z, FR) == 9 * vp + 2')
        require(u % d == residue and 0 < vp < u and (m < n), 'u % d == residue and 0 < vp < u and (m < n)')
        for k in (0, 1, 2, 10):
            nn = n + period * (1 << 15) * k
            mm = (243 * nn + 35) // 256
            uu = end(mm, W)
            vv = end(uu, G)
            require(end(nn, S + FR) == 9 * vv + 2 and 0 < mm < nn and (0 < vv < uu), 'end(nn, S + FR) == 9 * vv + 2 and 0 < mm < nn and (0 < vv < uu)')
        lifts.append({'r': r, 'branch': branch, 'n': n, 'm': m, 'u': u, 'source_after_escape': Z, 'returned_head': vp, 'original_period': period * (1 << 15), 'old_head_clock': r + 2, 'new_head_clock': r + 2 + 29, 'source_clock': 8 + r + 2 + 29})
    return {'F2': F2, 'G2': G2, 'FR': FR, 'GR': GR, 'F': F, 'G': G, 'head_A': a, 'head_C': c, 'head_D': d, 'u_residue': residue, 'v_at_residue': v, 'slope': str(Fraction(a, d)), 'price_threshold': str(Fraction(c, d - a)), 'lifts': lifts}
