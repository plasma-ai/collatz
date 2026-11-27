"""Exact checks for expanding periodic blocks followed by falling tails.

The infinite k>=64 exclusion consumes Rhin's published exponent 13.3.
This file checks the integer inequalities and the finite residual cases;
it does not purport to reprove that external logarithm theorem.
"""

from fractions import Fraction as F
import json

from burst_native import check, orbit, word_source



def close_drop_certificate():
    # 6/8^k < (9k)^(-13.3), initialized and propagated at k>=64.
    check(8**640 > 6**10 * (9*64)**133, 'Rhin crossover base')
    check(65**133 < 8*64**133, 'Rhin crossover induction')
    survivors = []
    for k in range(1,64):
        p_min = 2*8**k-5
        for s in range(1,k+4):
            t = 2*k+s
            alpha = 3**t
            A = alpha.bit_length()
            if A < 3*k+2*s:
                continue
            delta = (1 << A)-alpha
            if delta*(p_min-2) < 9*alpha:
                tailsum = A-3*k
                check(tailsum == 2*s, 'residual case needs non-2 tail')
                word = [1,2]*k+[2]*s
                r,AA,C,aa = word_source(word)
                check(AA == A and aa == alpha,'residual coefficient')
                p = F(C+2*(1 << A),delta)
                check(p.denominator > 1,'integral two-unit drop remains')
                survivors.append([k,s,t,A,str(p)])
    check(survivors == [[1,1,3,5,'87/5'],[1,2,4,7,'357/47'],
                        [2,1,5,8,'831/13']], 'unrecorded finite case')
    return {'k_ge':64,'tested_k':63,'residual_nonintegral_sources':survivors}


def native_families():
    patterns = [(2,),(3,),(2,3),(5,2,2),(12,2,3,2)]
    out = []
    counts = {'sources':0,'steps':0,'min_endpoint_drop':None,
              'max_carry':None,'max_time_over_source':None}
    maxE, maxT = F(0),F(0)
    for k in range(1,129):
        for pat in patterns:
            tail = [pat[i % len(pat)] for i in range(k+3)]
            word = [1,2]*k+tail
            r,A,C,alpha = word_source(word)
            for lift in (0,1):
                p = r+(1 << (A+1))*lift
                check((p+5) % (2*8**k) == 0, 'repeat source integrality')
                rows = orbit(p,cap=3*k+3)
                t,q,AA,CC,base,a = rows[-1]
                check(q < p,'falling tail failed to descend by 3k+3')
                check([rr[-1] for rr in rows[1:2*k+1]] == [1,2]*k,
                      'incorrect native repeated block')
                check(all(rr[-1] >= 2 for rr in rows[2*k+1:]),
                      'tail contains a new rise')
                check(rows[2*k][1] > p,'repeated block did not expand')
                d = p-q
                check(d >= 4,'two-unit descent in theorem class')
                check(CC < 7*base,'carry bound')
                check(CC <= (2*d-1)*base,'WC')
                check(t <= p,'duration')
                check(p**3*base-(1 << AA)*q**3 >= p*t*base,'CP')
                # Audit the actual scale at the repeat-to-tail exchange.
                u = F(8**k,9**k)
                check(F(rows[2*k][3],rows[2*k][4]) == 5*(1-u),
                      'periodic carry')
                for tt,nn,bb,cc,aa,_ in rows[2*k:]:
                    check(F(cc,aa) <= 5+F(1 << bb,aa)-6*u,
                          'tail compensated carry')
                counts['sources'] += 1
                counts['steps'] += t
                counts['min_endpoint_drop'] = d if counts['min_endpoint_drop'] is None else min(d,counts['min_endpoint_drop'])
                if F(CC,base) > maxE:
                    maxE = F(CC,base)
                    counts['max_carry'] = [k,pat,lift,str(maxE)]
                if F(t,p) > maxT:
                    maxT = F(t,p)
                    counts['max_time_over_source'] = [k,pat,lift,str(maxT)]
                if k in (1,2,16,64,128) and lift == 0:
                    out.append([k,pat,p.bit_length(),t,str(F(CC,base)),str(d)])
    return {'counts':counts,'selected':out}
