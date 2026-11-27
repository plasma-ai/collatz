"""Exact first tests for carry, terminal-head, and full-bank repairs.

Author experiments; finite checks accompany the owner's symbolic derivations.
All checks remain active under -O. No cached result is used as an input.
"""
from fractions import Fraction as F

from . import carry_transducer as carry
from . import signatures as sig
from .common import need
T = carry.T


def valuation(x, p):
    need(x != 0, 'finite valuation')
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def run(x, word, m=3, a=1):
    for letter in word:
        need((x % 2 == 1) == (letter == 'O'), 'native word')
        x = (m*x+a)//2 if letter == 'O' else x//2
    return x


def unbounded_carry():
    rows = []
    for H in range(1, 7):
        L = H+2
        k = 2**H+1
        r = 2*(k-2)
        J = 3**(L-1)
        need(valuation(2**J+1, 3) == L, 'exact odd divisor')
        B = (2**L*(2**J+1))//3**L-1
        need(valuation(B+1, 2) == L, 'paid odd burst')
        p = 2**r*B
        n = 9*p+2
        head_word = 'E'*r+'O'*L
        source_word = 'EO'*(r//2)+'O'*L
        y = run(p, head_word)
        x = run(n, source_word)
        need(y == 2**J and run(y, 'E'*J) == 1, 'paid certificate')
        c = (1-F(3,2)**L)*3**k+3*F(3,2)**L-1
        need(c.denominator == 1 and int(c) % 2 == 1, 'integral carry')
        need(x == 3**k*y+c, 'carry endpoint')
        kk, cc = 2, 2
        xx, yy = n, p
        for b in head_word:
            kk, cc = carry.step(kk, cc, int(b == 'O'))
            xx, yy = T(xx), T(yy)
        need((xx, yy, kk, cc) == (x, y, k, c), 'transducer replay')
        norm = F(abs(c), 3**k+1)
        need(norm > F(6,7)*F(3,2)**L-1, 'unbounded lower bound')
        need(T(n) < n, 'early payment makes limitation explicit')
        rows.append({'H':H, 'L':L, 'r':r, 'J':J, 'k':k,
                     'normalized_carry':str(norm), 'source_bits':n.bit_length(),
                     'head_certificate_length':r+L+J,
                     'source_has_immediate_decrease':True})
    return rows


def terminal_head():
    rows = []
    for r in list(range(25))+[31,63,127]:
        J = 6*r+1
        m = J+3
        n = 2**m-5
        z = (2**m-7)//9
        need(n == 9*z+2 and 0 < z < n, 'ordinary original paid pair')
        need(run(z, 'OEO'+'E'*J) == 1, 'short supplied head certificate')
        source_word = 'OOE'*(2*r+1)+'O'
        x = n
        for a in source_word:
            x = run(x, a)
            need(x > n, 'all noninitial source prefixes above original')
        K = 4*r+3
        need(x == 3**K-7, 'terminal endpoint')
        need(valuation(x, 2) == 2, 'first source even burst')
        b = run(x, 'EE')
        c = run(b, 'OE')
        need(c == (3**(K+1)-17)//16, 'next endpoint')
        need((b < n) == (r <= 3), 'EE price cutoff')
        need((c < n) == (r <= 4), 'EEOE price cutoff')
        q = (2*n-1)//3
        need(3*q == 2*n-1 and 0 < q < n and q % 2 == 1,
             'full-bank smaller original predecessor')
        need(run(q, 'O') == n, 'uniform full-bank merger')
        rows.append({'r':r, 'm':m, 'K':K, 'source_bits':n.bit_length(),
                     'source_prefix_length':len(source_word),
                     'supplied_head_terminal':True, 'full_bank_closed':True})
    return rows


def actual_family():
    # Modular arithmetic on the exact enormous exponent, never truncating it.
    h, t = 3940, 7429
    delta = 243*2**h*t
    N = 527+delta
    nmod = ((512*pow(2, N, 3**12)-1129) % 3**12)//3**6
    need((512*pow(2, N, 3**12)-1129) % 3**6 == 0,
         'ordinary original integrality')
    need(nmod % 9 == 4, 'full-bank OOE guard at fixed original')
    # q=(8*n-5)/9 is an odd, smaller integer and OOE(q)=n.
    # Verify the symbolic affine identity and representative congruence class.
    for n in range(13, 181, 18):
        q = (8*n-5)//9
        need(9*q == 8*n-5 and 0 < q < n and run(q, 'OOE') == n,
             'all-class full-bank inverse OOE')
    original_mod9 = []
    for tt in range(9):
        NN = 527+243*2**h*tt
        rr = ((512*pow(2, NN, 3**8)-1129) % 3**8)//3**6
        original_mod9.append(rr)
    need(original_mod9 == [((8-tt) % 9) for tt in range(9)],
         'ternary guard affine formula')
    # Distinct ordinary original: preserve the entire tested binary history,
    # while ruling out every nontrivial inverse word into its clock-zero value.
    shifted = []
    for j in range(3):
        tt = t+2**2048*j
        NN = 527+243*2**h*tt
        rr = ((512*pow(2, NN, 3**7)-1129) % 3**7)//3**6
        if rr == 0:
            shifted.append({'shift_multiplier':j, 'original_mod_3':rr,
                            't_formula':'7429 + '+str(j)+'*2^2048'})
    need(len(shifted) == 1 and shifted[0]['shift_multiplier'] > 0,
         'new zero-clock inverse obstruction exists')
    tt = t+2**2048*shifted[0]['shift_multiplier']
    need(sig.residue(t, 2048) == sig.residue(tt, 2048),
         'same finite history, explicitly different ordinary original')
    vv = sig.residue(t, 320)
    ll, lw = sig.native_prefix(1+vv, K=320)
    rr, rw = sig.native_prefix(1+6561*vv, 6561, 1, K=320)
    a,b,d = ll[310][:3]
    aa,bb,dd = rr[310][:3]
    need(F(a,d) == F(aa,dd) and F(b,d)-F(bb,dd) == 1,
         'actual adjacent plateau')
    need(lw[310:313] == 'OEO' and rw[310:313] == 'EEE',
         'actual a=1 plateau repair')
    need(F(ll[312][0],ll[312][2]) == F(3,4)*F(a,d)
         and F(ll[312][1],ll[312][2]) == F(3,4)*F(b,d)+F(1,4),
         'unconditional integer decrease at 310 to 312')
    return {'h':h, 't':t, 'original_mod_3':nmod % 3,
            'original_mod_729':nmod,
            'exponent_bits':N.bit_length(),
            'original_single_inverse_odd_admitted':nmod % 3 == 2,
            'original_inverse_OOE_admitted':True,
            'n_mod9_as_t0_through8':original_mod9,
            'distinct_history_preserving_test':shifted[0],
            'plateau_source_decrease_clocks':[310,312],
            'plateau_source_decrease_formula':'(3*X+1)/4 < X for X>1'}


def controls():
    paid_minus = run(2, 'E', 3, -1)
    source_minus = run(20, 'EE', 3, -1)
    need(paid_minus == 1 and source_minus == 5, 'minus control entry')
    need(run(5, 'OOE', 3, -1) == 5, 'minus control cycle')
    paid_five = run(30, 'EOEOEEEEOEEE', 5, 1)
    source_five = run(272, 'EEEE', 5, 1)
    need(paid_five == 1 and source_five == 17, 'five control entry')
    need(run(17, 'OOEEOEE', 5, 1) == 17, 'five control cycle')
    return {'3x-1':{'paid':2, 'source':20, 'cycle':5},
            '5x+1':{'paid':30, 'source':272, 'cycle':17}}


def late_original_price():
    # With i<=2048, the exact comparison in the prose reduces to this integer
    # inequality. It bounds TOTAL odd letters from a fresh original donor;
    # it is not a charge for extra letters after a retained paid prefix.
    need(3**7479 > 2**11518, 'uniform late original-price comparison')
    return {'post_rho8_cut_limit':2048,
            'necessary_total_original_donor_odd_letters':'o > delta - 5000',
            'comparison':'3^7479 > 2^11518',
            'does_not_bound_additional_letters_after_a_paid_prefix':True}
