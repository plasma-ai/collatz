"""First-integer anchors, original prices, and their clearing cost.

All checks are exact except printed logarithms. A finite census is not a
uniform bound. Comparison anchors never replace the original paid source.
"""
from .core import require
from fractions import Fraction as F
from math import log2
from .guarded_transport import G, M as ORIGINAL, U
from .tiles import I, J_z, depth_z, full_D, iterate_z, lift
from .affine import dep

def anchor(q):
    """Native x=-17/3^q; denominator loses one factor per odd step."""
    p, den = (-17, 3 ** q)
    word = []
    while den > 1:
        if p % 2:
            den //= 3
            p = (p + den) // 2
            word.append('1')
        else:
            evens = (p & -p).bit_length() - 1
            p //= 2 ** evens
            word.extend('0' * evens)
    word = ''.join(word)
    require(word.count('1') == q and p > 0, "ordinary_anchors: word.count('1') == q and p > 0")
    require((p + 1) * 2 ** q <= 3 ** q - 17, 'ordinary_anchors: (p + 1) * 2 ** q <= 3 ** q - 17')
    require(len(word) < 2 * q * q, 'ordinary_anchors: len(word) < 2 * q * q')
    return (p, word)

def main():
    s = F(3 ** 15, 2 ** 23)
    c = F(dep(U + '1110'), 2 ** 23) + 4
    require(15 * s + c < 36, 'ordinary_anchors: 15 * s + c < 36')
    require(F(3, 2) ** 15 * F(9, 32) ** 4 < F(15, 4), 'ordinary_anchors: F(3, 2) ** 15 * F(9, 32) ** 4 < F(15, 4)')
    require(F(3, 2) ** 21 < F(2207740, 4), 'ordinary_anchors: F(3, 2) ** 21 < F(2207740, 4)')
    print('PRICE_CERTIFICATE', 's', s, 'c', c, 'small_r_minimum_N', 2207740, 'conclusion', 'anchor_z<N/4; J9(anchor)<J9(original)/4', flush=True)
    best = None
    first_above = {}
    for q in range(5, 2049):
        m, v = anchor(q)
        K = len(v)
        d = q + 2
        ratio=F((m+1)*2**(K+d),9**d)
        if best is None or ratio > best[0]:
            best = (ratio, q, K, m)
        for exponent in (0, 8, 16, 32, 64):
            if exponent not in first_above and (m + 1) * 2 ** (K + d) > 2 ** exponent * 9 ** d:
                first_above[exponent] = (q, K, m)
    require(best is not None and best[1:]==(121,272,15),"exact finite clearing-mass maximizer")
    require(best[0]>256,"clearing mass defeats the 256 constant")
    display=(log2(best[0].numerator)-log2(best[0].denominator),*best[1:])
    print('CLEARING_MASS_CENSUS', 'q_range', (5, 2048), 'max_log2_ratio_to_(9/2)^d', display, 'first_above_powers_of_two', first_above, flush=True)
    for d in (7, 8, 12, 16, 32, 64, 118):
        q = d - 2
        m, v = anchor(q)
        K = len(v)
        r = 2 * d
        ell = (K + 2) // 3 + 3
        head = U + '1110' + I * r + '1' * d + '0' + I * ell
        N = lift(head + '0' * (2 * len(head)))
        Z = ORIGINAL[0] * N + ORIGINAL[1]
        require(Z.denominator == 1, 'ordinary_anchors: Z.denominator == 1')
        Z = int(Z)
        require(depth_z(N) == 2 and full_D(N) == 6, 'ordinary_anchors: depth_z(N) == 2 and full_D(N) == 6')
        require(4 ** 9 * (m + 1) ** 9 < N ** 9, 'ordinary_anchors: 4 ** 9 * (m + 1) ** 9 < N ** 9')
        require(J_z(m + 1) * 4 < J_z(N), 'ordinary_anchors: J_z(m + 1) * 4 < J_z(N)')
        before = U + '1110' + I * r
        Xb = iterate_z(N, before)
        u = Xb // 2 ** d
        require(Xb == 2 ** d * u and u % 2, 'ordinary_anchors: Xb == 2 ** d * u and u % 2')
        X = iterate_z(Xb, '1' * d + '0')
        source_prefix = '1111' + I * r + '00101' + '0' * (d - 7)
        Y = iterate_z(Z, source_prefix)
        require(Y == 17 * u + 1, 'ordinary_anchors: Y == 17 * u + 1')
        rational_c = 1 - F(17, 3 ** q)
        a = F(34, 3 ** d)
        require(F(Y) == a * (X + 4) + rational_c, 'ordinary_anchors: F(Y) == a * (X + 4) + rational_c')
        Yk = iterate_z(Y, v)
        Q = F(3 ** q, 2 ** K)
        separation = F(34, 9 * 2 ** K) * (X + 4)
        require(separation.denominator == 1 and separation > 0, 'ordinary_anchors: separation.denominator == 1 and separation > 0')
        require(separation % 17 == 0 and Yk == m + 1 + separation, 'ordinary_anchors: separation % 17 == 0 and Yk == m + 1 + separation')
        cost = F(dep(v), 3 ** q * Y)
        require(cost == ((m + 1) / Q - rational_c) / Y, 'ordinary_anchors: cost == ((m + 1) / Q - rational_c) / Y')
        require(0 <= cost <= F(m + 1, separation), 'ordinary_anchors: 0 <= cost <= F(m + 1, separation)')
        require(cost <= F(m + 1, 17 * 2 ** (3 * ell + 1 - K)), 'ordinary_anchors: cost <= F(m + 1, 17 * 2 ** (3 * ell + 1 - K))')
        pre_gain = F(3 ** source_prefix.count('1'), 2 ** len(source_prefix))
        require(F(Yk, pre_gain * Q) == F(Y, pre_gain) * (1 + cost), 'ordinary_anchors: F(Yk, pre_gain * Q) == F(Y, pre_gain) * (1 + cost)')
        inp = (I * ((K + 2) // 3))[:K]
        Xk = iterate_z(X, inp)
        p = F(-4)
        for bit in inp:
            p = 3 * p / 2 if bit == '1' else (p + 1) / 2
        A = a * F(3) ** (q - inp.count('1'))
        require(F(Yk) == A * (Xk - p) + m + 1, 'ordinary_anchors: F(Yk) == A * (Xk - p) + m + 1')
        require(A.denominator % 2 == 1, 'ordinary_anchors: A.denominator % 2 == 1')
        C = A * (1 - p)
        require(F(Yk - 1) == A * (Xk - 1) + m + C, 'ordinary_anchors: F(Yk - 1) == A * (Xk - 1) + m + C')
        xx, yy, mm = (Xk - 1, Yk - 1, m)
        B = F(1)
        old_cost = F(Yk, pre_gain * Q)
        mismatches = 0
        first = None
        minC = C
        maxC = C
        for t in range(6 * ell + 100):
            ex, ey, em = (xx % 2, yy % 2, mm % 2)
            if ey != em:
                mismatches += 1
                if first is None:
                    first = t
            AA = A * F(3) ** (ey - ex)
            BB = B * F(3) ** (ey - em)
            CC = (3 ** ey * C + ey - AA * ex - BB * em) / 2
            xx = (3 * xx + 1) // 2 if ex else xx // 2
            yy = (3 * yy + 1) // 2 if ey else yy // 2
            mm = (3 * mm + 1) // 2 if em else mm // 2
            require(F(yy) == AA * xx + BB * mm + CC, 'ordinary_anchors: F(yy) == AA * xx + BB * mm + CC')
            b = B * (mm * 2 - em) / 3 ** em + C
            bb = BB * mm + CC
            require(bb == (3 ** ey * b + ey - AA * ex) / 2, 'ordinary_anchors: bb == (3 ** ey * b + ey - AA * ex) / 2')
            A, B, C = (AA, BB, CC)
            minC = min(minC, C)
            maxC = max(maxC, C)
        print('SAME_ORIGINAL_ANCHOR', 'd', d, 'clock', K, 'M', m, 'input_original_bits', N.bit_length(), 'input_full_D', 6, 'source_exit_D', full_D(Y), 'anchor_price_pass', True, 'landing_separation_bits', int(separation).bit_length(), 'clearing_cost_log2', log2(cost.numerator) - log2(cost.denominator) if cost else None, 'first_source_anchor_mismatch', first, 'mismatches_in_finite_followup', mismatches, 'three_track_C_signs', (minC < 0, maxC > 0), flush=True)
    print('ALL CHECKS PASS. Clearing masses are finite data, not a uniform envelope.', flush=True)
if __name__ == '__main__':
    main()
