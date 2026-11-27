"""The exact q=3 exit has the same reversed pair as q=2, and returns to P."""
from .common import require
from fractions import Fraction
from .all_block_returns import row
from .certificate_return import FR, GR
from .progression_return import original, end, affine

def main():
    H = row(3)['H']
    F = 'OEO' * 3 + 'EEEEOOEO' + FR
    G = 'O' * 9 + H + GR
    A, C, D = affine(F)
    a, c, d = affine(G)
    require(A == a and D == d and (2 * A + C == 9 * c + 2 * D) and (a < d), 'A == a and D == d and (2 * A + C == 9 * c + 2 * D) and (a < d)')
    residue = -c * pow(a, -1, d) % d
    v = end(residue, G)
    require(end(9 * residue + 2, F) == 9 * v + 2 and 0 < v < residue, 'end(9 * residue + 2, F) == 9 * v + 2 and 0 < v < residue')
    B = original(239, 12, 3, 'EE', source_v3_at_least=2)
    AA, CC, DD = affine(B['F'])
    period = 9 * DD
    inc = 9 * AA
    t = (27 - B['terminal']) * pow(inc, -1, 1 << 15) % (1 << 15)
    n = B['n'] + period * t
    m = (243 * n + 35) // 256
    u = end(m, 'O' * 12 + 'EE')
    Z = end(n, B['F'])
    vp = end(u, G)
    require(end(n, B['F'] + FR) == 9 * vp + 2 and 0 < vp < u and (m < n), "end(n, B['F'] + FR) == 9 * vp + 2 and 0 < vp < u and (m < n)")
    return {'F': F, 'G': G, 'A': a, 'C': c, 'D': d, 'u_residue': residue, 'v_at_residue': v, 'slope': str(Fraction(a, d)), 'n': n, 'm': m, 'u': u, 'v': vp, 'original_period': period * (1 << 15), 'source_clock': 54, 'head_clock': 46}
