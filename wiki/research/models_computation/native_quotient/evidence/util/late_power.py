"""Exact replay of a guarded late power-donor payment.

No donor termination or all-source coverage is inferred. The word guard
is extended universally by the written exponent-valuation proof.
"""
import json
from fractions import Fraction as F
from .common import ASSETS, need
from .core import step


def coefficients(word):
    a, b, d = 1, 0, 1
    for bit in word:
        need(bit in 'OE', 'only shortcut letters')
        if bit == 'O':
            a, b = 3*a, 3*b+d
        d *= 2
    return a, b, d


def native_word(x, count):
    letters = []
    for _ in range(count):
        odd = x % 2
        letters.append('O' if odd else 'E')
        x = (3*x+1)//2 if odd else x//2
    return ''.join(letters), x


def run():
    inp = json.loads((ASSETS / 'late_power_words.json').read_text())
    sw, dw = inp['source_word'], inp['donor_word']
    sa, sb, sd = coefficients(sw)
    da, db, dd = coefficients(dw)
    B = 3792770616670715854967185967248872729455724912587481533
    need(len(sw) == len(dw) == 180 and (sw.count('O'), dw.count('O')) == (87, 96),
         'whole terminal words and odd counts')
    need(sa*3**9 == da and sd == dd == 2**180, 'exact leading coefficient identity')
    need(sb-10*sa == db-da == B == inp['constant'], 'complete affine carry')

    e, c, first_equal, final_gate = -9, 10-3**9, None, None
    for t, (sb_, db_) in enumerate(zip(sw, dw), 1):
        b, a = int(sb_ == 'O'), int(db_ == 'O')
        need((b+c) % 2 == a, 'source-determined actual donor letter')
        before = (e, c, b)
        e, c = step(e, c, b)
        if (e, c) == (0, 0) and first_equal is None:
            first_equal, final_gate = t, before
    need((e, c) == (0, 0) and first_equal == 180 and final_gate == (-1, -1, 0),
         'first formal absorption with all exact defects retained')

    N0, P, D, C = 181549864782, 188286357654, 3**23, 452462283127
    DA = 2*P//3
    need(P == 2*3**23 and DA == 4*3**22 and N0 % 3 == 0, 'full exponent progression')
    need(pow(2, P, 3*D) == 1 and (pow(2, N0+36, 3*D)-C) % (3*D) == 0,
         'original n integral and divisible by 3 throughout progression')
    need(((-C)*pow(D, -1, 4)) % 4 == 3, 'original odd residue and both control failures')
    need(2**37 > D and F(C, D) < 5, 'strict original-rank lower bound constants')
    need((pow(3, DA, 32)-1) % 32 == 16, 'valuation-four base of sharp exponent guard')

    w0 = 'OOE'*10+'EOOO'
    wa, wb, wd = coefficients(w0)
    need((wa, wd, len(w0)) == (D, 2**34, 34), 'entrance word coefficients')
    need(wb-C == -5*wd and F(wa*2**36, D*wd) == 4, 'entrance reaches 4*2^N-5')
    nres = (-C*pow(D, -1, 2**34)) % 2**34
    need(native_word(nres, 34)[0] == w0, 'entrance has all actual letters')
    need(coefficients('OOE') == (9, 5, 8) and coefficients('OO') == (9, 5, 4),
         'compressed remaining entrance identities')

    cases = [1+2**176*t for t in (0, 1, 2, 3, 17, 255)]
    cases += [row['j'] for row in inp['crt_cases']]
    for j in cases:
        N, A = N0+P*j, 2*(N0+P*j)//3+2
        need(j % 2**176 == 1 and 0 < A-9 < N-3, 'fixed original guard and original price')
        sx = (pow(3, A, 2**200)-10) % 2**200
        dx = (pow(3, A-9, 2**200)-1) % 2**200
        ws, y = native_word(sx, 180)
        ww, z = native_word(dx, 180)
        need(ws == sw and ww == dw and (y-z) % 2**20 == 0, 'complete native terminal replay')
    for row in inp['crt_cases']:
        j, K = row['j'], row['K']
        N, A = N0+P*j, 2*(N0+P*j)//3+2
        modulus = D*3**(K+1)
        numerator = (pow(2, N+36, modulus)-C) % modulus
        need(numerator % D == 0 and numerator//D == 27+3**K, 'exact unchanged contrary CRT input')
        need((row['source_clock'], row['donor_clock'], row['donor_rank_exponent'])
             == (N+216, A+171, A-9), 'all physical head clocks and canonical donor rank')

    j = 1+2**175
    A = 2*(N0+P*j)//3+2
    outside_sw = native_word((pow(3, A, 2**180)-10) % 2**180, 180)[0]
    outside_dw = native_word((pow(3, A-9, 2**180)-1) % 2**180, 180)[0]
    need(outside_sw[:-1] == sw[:-1] and outside_sw[-1] != sw[-1], 'sharp source half-guard failure')
    need(outside_dw[:-1] == dw[:-1] and outside_dw[-1] != dw[-1], 'sharp donor half-guard failure')
    out = dict(terminal_steps=180, source_odds=87, donor_odds=96, constant=B,
               exact_initial_pair=[-9, 10-3**9], first_formal_absorption=first_equal,
               gate=final_gate, source_clock='N+216', donor_clock='A+171',
               original_rank='R=n+1', donor_rank='2^(A-9)<R', j_guard='1 mod 2^176',
               replayed_j_values=len(cases), contrary_K=[r['K'] for r in inp['crt_cases']],
               half_guard_first_mismatch=180,
               scope='Proper guarded payment under H(R); all-source selection and every GE exclusion remain open.')
    return out
