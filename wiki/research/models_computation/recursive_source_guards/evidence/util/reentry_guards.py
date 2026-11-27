"""Exact replay of fractional re-entry ranks and finite switching tests.

The owning main.py supplies optimization-immune checks. Inputs are retained
word pairs and positive integers. Finite panels do not prove guard exhaustion.
"""

from fractions import Fraction as F
from math import gcd

from .guard_returns import affine, load, rank, replay, step, v2, words


def orbit(n, count):
    result = [n]
    for _ in range(count):
        n = step(n)
        result.append(n)
    return result


def reentry(check):
    data = load('reentry_exits.json')
    critical = load('critical_complement.json')
    boundary = load('boundary_cycle.json')
    dw, du = words(boundary['to_translation_pairs'])
    w = critical['entry_w']+dw+'O'
    check(data['exit_word'] == w, 'exit is the retained translation prefix')
    A, B, D = 3**37, 2107802658080990783, 2**54
    check(data['exit_affine'] == [A, B, D] and
          affine(w) == (F(A,D), F(B,D)), 'exact fifty-four-letter exit map')
    check(A > 16*D and B > 7*D, 'strict re-entry rank obstruction coefficients')
    gw = 'OOOEEOE'+w
    AG, BG, DG = 3**41, 309874007858665585531, 2**61
    check(data['return_word'] == gw and data['return_affine'] == [AG,BG,DG]
          and affine(gw) == (F(AG,DG),F(BG,DG)), 'exact expanding exit return')
    check(AG > 15*DG and BG > 0, 'source return strictly expands positive values')
    check([r['b'] for r in data['witnesses']] ==
          [2,3,4,5,6,7,8,9,10,13,28,31,32,40], 'declared precision panel')
    for row in data['witnesses']:
        n, m, b = row['n'], row['m'], row['b']
        zs = replay(n,w,check)
        us = critical['entry_u']+du+'O'+'E'*b
        xs = replay(m,us,check)
        z,x = zs[-1],xs[-1]
        check(n % 3 == 0 and 4*m == 3*n+11, 'same original and compiler')
        check((row['source_clock'],row['companion_clock']) == (54,52+b),
              'both unequal clocks retained')
        check((z,x) == (row['exit'],row['old_companion_at_exit']) and
              2**b*x == z+9 and v2(z+9) == b and x % 3 != 0,
              'actual exit and its ternary unit')
        check(rank(n) == row['R'] == n+1 and
              rank(m) == row['old_companion_rank'] == (n+5)//2,
              'exact original and old companion ranks')
        check(all(rank(z0) >= rank(n) for z0 in zs) and
              row['forward_drop_through_exit'] is False,
              'witness stays unpaid through the exit')
        if b >= 10:
            y = replay(z,'OOOEEOE',check)[-1]
            m2 = (3*y+11)//4
            check(y == row['y'] == 81*2**(b-7)*x-5 and m2 == row['m2'],
                  'actual seven-letter re-entry')
            check(rank(m2) == row['new_companion_rank'] == (z+9)//16
                  and rank(m2) > rank(n) > rank(m),
                  'natural compiler violates the original rank threshold')
    check([r['count'] for r in data['repeated_returns']] == [1,2,3,6],
          'declared repeated-return witnesses')
    for row in data['repeated_returns']:
        count, n = row['count'], row['n']
        zs = replay(n,w+gw*count,check)
        exits = [zs[54+61*i] for i in range(count+1)]
        check(exits == row['exits'] and row['b'] == [32]*(count+1) and
              all(v2(z+9) == 32 for z in exits), 'literal constant-precision returns')
        check(all(b0 > a0 for a0,b0 in zip(exits,exits[1:])),
              'successive actual exits increase')
        check(n % 3 == 0 and all(rank(z) >= rank(n) for z in zs) and
              row['no_forward_drop_through'] == len(zs)-1,
              'one original remains unpaid across each finite return panel')
    mixed = 'OOOEEOE'+critical['entry_w']+boundary['source_cycle']+dw+'O'
    am,bm = affine(mixed)
    check(data['mixed_return_word'] == mixed and
          data['mixed_return_affine'] ==
          [int(am*2**len(mixed)),int(bm*2**len(mixed)),2**len(mixed)],
          'different retained return word')
    check([r['count'] for r in data['mixed_returns']] == [1,3,8],
          'declared mixed-return witnesses')
    for row in data['mixed_returns']:
        n, count = row['n'], row['count']
        zs = replay(n,w+mixed+gw*count,check)
        z,zp = zs[54],zs[54+len(mixed)]
        v,vp = v2((AG-DG)*z+BG),v2((AG-DG)*zp+BG)
        check((z,zp,v,vp) == (row['before'],row['after'],
              row['center_valuation_before'],row['center_valuation_after']) and vp > v,
              'actual mixed return replenishes the center valuation')
        check(n % 3 == 0 and all(rank(x) >= rank(n) for x in zs) and
              row['no_forward_drop_through'] == len(zs)-1,
              'mixed-return source remains unpaid on the declared prefix')
        for i in range(count):
            a,b0 = zs[54+len(mixed)+61*i],zs[54+len(mixed)+61*(i+1)]
            check(DG*((AG-DG)*b0+BG) == AG*((AG-DG)*a+BG),
                  'single-return integer potential identity')
            check(v2((AG-DG)*b0+BG) == v2((AG-DG)*a+BG)-61,
                  'single-return valuation decreases by sixty-one')
    check([r['b'] for r in data['small_b']] == list(range(1,10)),
          'complete small-precision prefix table')
    for row in data['small_b']:
        b, z, ww = row['b'], -9, ''
        for _ in range(b):
            ww += 'O' if z % 2 else 'E'
            z = step(z)
        check((ww,3**ww.count('O'),z) ==
              (row['word'],row['multiplier'],row['offset']), 'negative-nine forced suffix')
        for x in range(1,100,2):
            start = 2**b*x-9
            if start > 0:
                check(replay(start,ww,check)[-1] == row['multiplier']*x+row['offset'],
                      'positive realization of small-precision suffix')


def switching(check):
    data = load('switching_guards.json')
    for row in data['ratio_corrections']:
        n,m,u,w = (row[k] for k in ('n','m','u','w'))
        check((n+1) % w == 0 and gcd(u,w) == 1 and w % 2 and w % 3 and 0<u<w,
              'literal rational companion divisibility')
        z,a = u,0
        while z % 3 == 0:
            z //= 3
            a += 1
        check(m == u*((n+1)//w)-1 and
              F(rank(m),rank(n)) == F(row['rank_ratio']) == F(u,w)*F(2,3)**a,
              'complete numerator ternary factor in rank ratio')
        check([v2(n+1),v2(m+1)] == row['odd_run_lengths'] and
              v2(m+1) == v2(n+1)+v2(u), 'numerator binary factor changes odd run')
    for row in data['clock_transfer']:
        J,v = row['J'],row['v']
        endpoint = 3**J*v-1
        check(endpoint == row['endpoint'], 'fiber endpoint')
        for i in range(1,J+1):
            m = 2**i*3**(J-i)*v-1
            check(rank(m) == 2**J*v and orbit(m,i+10)[i:] == orbit(endpoint,10),
                  'equal-rank clocks agree after subtracting initial odd-run length')
    for row in data['prime_shadow']:
        L,K,n,m = (row[k] for k in ('L','K','n','m'))
        check(L in (24,36,48,72,96) and K % 2 and n == 2**L*K-5 and
              n % 3 == 0 and (n+1) % 11 == 0 and m == (2*n-9)//11,
              'same original prime-eleven packet guard')
        check(rank(m)*11 == 2*rank(n), 'prime-eleven companion is original-rank eligible')
        replay(n,'OOE'*(L//3),check)
        replay(m,('OOOE'*((L+4)//4))[:L+1],check)
        zs,xs = orbit(n,L+120),orbit(m,L+120)
        check((zs[L],xs[L]) == (row['last_forced_source'],row['last_forced_companion']),
              'forced packet endpoints')
        for t in range(24,L+1,12):
            check(11*xs[t] == 2*3**(t//12)*(zs[t]+5)-19 and xs[t]>zs[t],
                  'exact prime-eleven domination through the packet')
        drop = next((t for t,z in enumerate(zs) if rank(z)<rank(n)),None)
        loss = next((t for t in range(L,L+121) if zs[t] % 2 and xs[t]<zs[t]),None)
        check((drop,loss) == (row['first_forward_rank_drop'],
                              row['first_odd_source_dominance_loss']),
              'exact finite post-packet loss and payment clocks')
        m4 = 4*((n+1)//11)-1
        check(orbit(m4,6)[-1] == xs[5] and
              row['rank4_companion_merges_with_rank2_at'] == [6,5],
              'apparent second companion merges with the first')
        rr = L//12
        carry = 5*3**(rr+1)-23
        g,a = v2(zs[L]),v2(3**(9*rr+1)*K-23)
        z,x = zs[L+g],xs[L+1+a]
        expected = {'r':rr,'carry':carry,'g':g,'a':a,'Z':z,'X':x,
                    'source_clock':L+g,'companion_clock':L+1+a,
                    'valuation_equality':g == v2(carry),'dominates':x>=z}
        check(row['first_odd_boundary'] == expected and z % 2 and x % 2 and
              11*2**a*x == 3**(rr+1)*2**g*z+carry,
              'exact first odd boundary with both clocks and original companion')
        if g != v2(carry):
            check(a == min(g,v2(carry)) and x >= z,
                  'unequal valuations force post-packet domination')
        else:
            check(a > g and 11*2**(a-g)*x == 3**(rr+1)*z+(carry >> g),
                  'equality branch keeps its actual additional division')
    panel = data['rank_domination']
    n, N1 = 2098057969659,2098057969660
    zs = orbit(n,160)
    ts = [t for t in range(54,154) if zs[t] % 2]
    divs = [d for d in range(3,20001,2) if N1 % d == 0 and d % 3]
    candidates = []
    for w in divs:
        for u in range(1,w):
            if gcd(u,w) == 1:
                m = u*(N1//w)-1
                if m > 0 and rank(m)<rank(n):
                    candidates.append((u,w,m))
    candidates.append((None,None,(3*n+11)//4))
    check(len(candidates) == panel['candidate_count'] == 13213 and
          len(ts) == panel['checkpoints'] == 61, 'complete declared finite companion panel')
    value_covers,rank_covers = {},{}
    for candidate in candidates:
        xs = orbit(candidate[2],156)
        rs = [rank(x) for x in xs]
        value_covers[candidate] = {i for i,t in enumerate(ts)
                                   if max(xs[t-2:t+3])>=zs[t]}
        rank_covers[candidate] = {i for i,t in enumerate(ts)
                                  if max(rs[t-2:t+3])>=rank(zs[t])}
    for covers,key in ((value_covers,'value_plan'),(rank_covers,'rank_plan')):
        plan,i = [],0
        while i<len(ts):
            best,end = None,i
            for candidate,visits in covers.items():
                j = i
                while j in visits:
                    j += 1
                if j>end:
                    best,end = candidate,j
            if best is None:
                plan.append({'t':ts[i],'gap':True})
                i += 1
            else:
                plan.append({'first':ts[i],'last':ts[end-1],'companion':list(best)})
                i = end
        check(plan == panel[key], 'finite value-versus-rank comparison recomputed')
    covered = set()
    for k in range(1,v2(n+5)):
        m = ((n+5) >> k)-1
        xs = orbit(m,156)
        covered |= {t for t in ts if max(xs[t-2:t+3])>=zs[t]}
    row = data['binary_palette']
    check(row['n'] == n and row['count'] == 24 and row['covered'] == sorted(covered)
          and row['uncovered'] == [t for t in ts if t not in covered]
          and len(covered) == 5, 'binary companion palette fails the exact finite cover')


def run(check):
    reentry(check)
    switching(check)
    print('fractional re-entry rank; expanding and mixed returns; finite switching tests')
