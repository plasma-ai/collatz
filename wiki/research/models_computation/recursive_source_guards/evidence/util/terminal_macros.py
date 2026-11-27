"""Exact evidence for variable terminal guards and signed forward macros.

Large original exponents are checked modulo explicit powers of two only.
Local small A values test the formulas; they do not assert original K
integrality. The original-source tail is proved from size, not sampled.
"""

from fractions import Fraction as F
from itertools import product

from .guard_returns import affine, load, rank, replay, step, v2


def lift_three(target, bits, exponent_residue, check):
    """Lift the exponent in a specified coset modulo four."""
    exponent, order = exponent_residue, 4
    check(pow(3, exponent, 16) == target % 16, 'initial ternary power coset')
    for n in range(5, bits+1):
        candidates = [exponent+k*order for k in (0, 1)
                      if pow(3, exponent+k*order, 2**n) == target % 2**n]
        check(len(candidates) == 1, 'unique exact binary lift of the exponent')
        exponent = candidates[0]
        order *= 2
    return exponent, order


def original_lift(residue, modulus, a0, period, check):
    j_modulus = modulus//4
    j = ((residue-a0)//4)*pow(period//4, -1, j_modulus) % j_modulus
    actual = a0+period*j
    check(actual % modulus == residue and actual > 1000,
          'guard is inhabited by a compressed actual original')
    return actual


def symbolic_merger(ws, wm, shift, check):
    ss, bs = affine(ws)
    sm, bm = affine(wm)
    check(ss == 2*F(3)**(shift-1)*sm and bs-7*ss == bm-sm,
          'literal word pair is an affine identity on the full exponent guard')


def run(check):
    data = load('terminal_macros.json')
    old = load('pair_terminal.json')['compressed_family']
    b0, bp = old['B0'], old['period']
    a0, ap = 2*b0//3+3, 2*bp//3
    c_rank = F(2**55, 3**32)
    check(v2(ap) == 2 and F(27, 64)*F(9, 8)**40 > c_rank,
          'original progression and common strict rank coefficient')

    for row in data['adapters']:
        h, c, shift = row['h'], row['c'], row['shift']
        for ell in range(1, data['lift_ell_max']+1):
            w0 = 5*pow(3, -ell-1, 8) % 8
            bits = ell+h+6
            modulus = 2**bits
            target = (2**(ell+h+3)*(w0*pow(3, -1, 8) % 8)-c) % modulus
            ar, am = lift_three(target, bits, 3, check)
            actual = original_lift(ar, am, a0, ap, check)
            power = pow(3, actual, modulus)
            check(actual % row['A_modulus'] == row['A_residue'] and
                  v2(power+c) == ell+h+3 and
                  (3*((power+c)//2**(ell+h+3))) % 8 == w0,
                  'inhabited guard has the exact run length and terminal residue')
            ws = row['source_word']+'O'*ell+'EO'
            wm = row['companion_word']+'O'*(ell+1)+'EE'
            symbolic_merger(ws, wm, shift, check)
        hits = 0
        for aa in range(data['local_A_min'], data['local_A_max']+1, 4):
            if aa % row['A_modulus'] != row['A_residue']:
                continue
            s, m = 3**aa-7, 2*3**(aa+shift-1)-1
            ns = replay(s, row['source_word'], check)
            ms = replay(m, row['companion_word'], check)
            z, x = ns[-1], ms[-1]
            check(z % 2 == 1 and x == 2*z+1 and
                  rank(z) == (3**aa+c)//2**(h+2), 'forward neighbor adapter and rank')
            ell = v2(z+1)
            w = (z+1)//2**ell
            f = 3**ell*w-1
            r = v2(f)
            uu = f//2**r
            sz = replay(z, 'O'*ell+'E'*r, check)
            mx = replay(x, 'O'*(ell+1)+'E', check)
            check(sz[-1] == uu and mx[-1] == 3*2**(r-1)*uu+1,
                  'complete next-even-gap successor with both actual clocks')
            check(ell <= 4*(3*(aa-3)//2)//3,
                  'pointwise block parameter is bounded by original exponent size')
            if w % 8 != 5*pow(3, -ell-1, 8) % 8:
                continue
            hits += 1
            ns = replay(s, row['source_word']+'O'*ell+'EO', check)
            ms = replay(m, row['companion_word']+'O'*(ell+1)+'EE', check)
            bb = 3*(aa-3)//2
            check(ns[-1] == ms[-1] == (3**(ell+1)*w-1)//4 and ns[-1] % 2 == 1,
                  'unbounded-word terminal and odd endpoint')
            ranks = {(3**(aa-1)-1)//2, (3**aa+c)//2**(h+2), (3**ell*w+1)//2}
            check({rank(y) for y in ns} == ranks and
                  min(ranks) > c_rank*2**bb-4 and rank(m) == 2**(aa+shift) < 2**bb,
                  'all source ranks and strict original eligibility in the local formula test')
        check(hits > 0, 'local panel exercises each terminal adapter')

    grid = data['macro_grid']
    for u in range(1, grid['u_max']+1):
        for v in range(grid['v_max']+1):
            for z in range(1, grid['z_max']+1, 2):
                p, d = 2**u*3**v*z+1, u//2
                word = 'OE'*d+('E' if u % 2 == 0 else 'OO')
                pp = replay(p, word, check)[-1]
                a = v+d-1 if u % 2 == 0 else v+d+1
                b = F((1 if u % 2 == 0 else 7)-3**a, 2)
                check(pp == 3**a*step(z)+b and pp >= step(z),
                      'power-pair compression and protected checkpoint')

    for r in range(1, data['next_gap_max']+1):
        bits = r+7
        er, em = lift_three(19+2**(r+6), bits, 1, check)
        ar = (er-2) % em
        aa = original_lift(ar, em, a0, ap, check)
        check(aa % 16 == 11 and v2((pow(3, aa+2, 2**bits)-19) % 2**bits) == r+6 and
              v2(pow(3, aa, 2**bits)+5) == 6,
              'arbitrarily prescribed next gap at fixed incoming run length one')

    row = data['positive_offset']
    original_lift(row['A_residue'], row['A_modulus'], a0, ap, check)
    for aa in row['local_A']:
        ns = replay(3**aa-7, row['source_word'], check)
        ps = replay(3**aa-1, row['companion_word_from_v'], check)
        check(9*ns[-1] == ps[-1]+1 and ns[-1] % 2 == 1,
              'positive scaled offset on the native exponent guard')
        check({rank(y) for y in ns} == {(3**(aa-1)-1)//2, (3**aa+37)//64},
              'signed-offset counterexample preserves every claimed source rank')
    row = data['shift_plus_two']
    original_lift(row['A_residue'], row['A_modulus'], a0, ap, check)
    symbolic_merger(row['source_word'], row['companion_word'], 2, check)
    for aa in row['local_A']:
        ns = replay(3**aa-7, row['source_word'], check)
        m = 2*3**(aa+1)-1
        ms = replay(m, row['companion_word'], check)
        bb = 3*(aa-3)//2
        check(ns[-1] == ms[-1] == (3**(aa+4)+5)//256 and ns[-1] % 2 == 1,
              'changed-exponent literal merger')
        check({rank(y) for y in ns} == {(3**(aa-1)-1)//2, (3**(aa+1)-1)//16,
                                       (3**(aa+2)+29)//64} and
              min(rank(y) for y in ns) > c_rank*2**bb-4 and rank(m) == 2**(aa+2) < 2**bb,
              'changed exponent stays below the original rank and meets before payment')

    row = data['no_checkpoint_reset']
    original_lift(row['A_residue'], row['A_modulus'], a0, ap, check)
    for aa in row['local_A']:
        ns = replay(3**aa-7, row['source_word'], check)
        ms = replay(2*3**(aa-1)-1, row['companion_word'], check)
        check(ns[-1] == (3**(aa+3)+199)//512 and ns[-1] % 2 == 1 and
              ms[-1] == 9*ns[-1]-1,
              'fixed checkpoint retains the literal signed pair and both clocks')
        check({rank(y) for y in ns} == {(3**(aa-1)-1)//2, (3**aa+5)//16,
                                       (3**(aa+1)+79)//128},
              'fixed checkpoint retains all early-rank formulas')
    for t in range(10):
        for bits in product((0, 1), repeat=t):
            constant = -1
            for i, bit in enumerate(bits):
                if bit:
                    constant = 3*constant+2**i
            check(constant != 398+2**t,
                  'all coefficient-compatible words fail the fixed-checkpoint reset identity')

    for vv in range(1, data['return_valuation_max']+1):
        z_mod = (1+2**vv)*pow(5, -1, 2**(vv+1)) % 2**(vv+1)
        er, em = lift_three(512*z_mod-199, vv+10, 2, check)
        ar = (er-3) % em
        aa = original_lift(ar, em, a0, ap, check)
        z_residue = ((pow(3, aa+3, 2**(vv+10))+199)//512) % 2**(vv+1)
        check(aa % 256 == 187 and v2(5*z_residue-1) == vv,
              'every return valuation occurs on an actual original guard')
    for z in range(1, data['return_local_Z_max']+1, 2):
        vv = v2(5*z-1)
        q = (vv-1)//3
        ns = replay(z, 'OEE'*q, check)
        ms = replay(9*z-1, 'EEO'*q, check)
        y = ns[-1]
        vt = v2(5*y-1)
        check(ms[-1] == 9*y-1 and vt == vv-3*q and vt in (1, 2, 3) and
              all(ns[t+3] < ns[t] for t in range(0, 3*q, 3)),
              'maximal exact return block decreases its actual integer valuation')
        if vt == 1:
            uu, xx = step(y), (9*y-1)//2
            check(uu % 2 == xx % 2 == 1 and xx == 3*uu-2,
                  'first post-return exit is the signed offset minus two')
        elif vt == 2:
            uu = replay(y, 'OE', check)[-1]
            rr = v2(3*uu-1)
            xx = replay(9*y-1, 'E'*(rr+2), check)[-1]
            check(uu % 2 == xx % 2 == 1 and xx == (3*uu-1)//2**rr,
                  'second post-return exit retains its actual fractional gap')
        else:
            gg = v2(3*y+1)-1
            uu = replay(y, 'O'+'E'*gg, check)[-1]
            xx = replay(9*y-1, 'EE'+'O'*(gg-1), check)[-1]
            check(gg >= 3 and uu % 2 == 1 and xx == 3**gg*uu-1,
                  'third post-return exit retains the unbounded exponent')

    check(replay(5, 'OEE', check)[-1] == 2 and replay(44, 'EEO', check)[-1] == 17,
          'a native step with an even source endpoint is outside the odd-source return state')

    for row in load('control_cycles.json'):
        cyc = row['cycle']
        check(all(step(x, row['A'], row['B']) == cyc[(i+1) % len(cyc)]
                  for i, x in enumerate(cyc)) and F(row['positive_mass']) > 0 and 1 not in cyc,
              'complete native nonabsorbing control cycle retains positive mass')
        check(all(step(x, row['A'], row['B']) % 2 == 0 for x in range(3, 64, 4)),
              'literal plus-three OO entry fails in each native control')
