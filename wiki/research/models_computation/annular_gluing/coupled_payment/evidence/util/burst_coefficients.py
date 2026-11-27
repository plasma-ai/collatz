"""Exact coefficient certificates for at most two expanding burst runs.

A burst is 1^(ell-1), b with b>=2 and 2^(ell-1+b)<3^ell.
Each run repeats one burst. The final tail has all valuations >=2.
Rhin's published logarithm lower bound is an explicitly external input.
"""

from fractions import Fraction as F
import itertools
import json

from burst_native import check, orbit, word_source



def ceilq(v):
    return -(-v.numerator//v.denominator)


def extrema(ell_max,time_max):
    alpha = 1
    cbest, cwhere = F(0),None
    for ell in range(1,ell_max+1):
        alpha *= 3
        A = alpha.bit_length()-1
        if A < ell+1:
            continue
        v = F(alpha-(1 << ell),alpha-(1 << A))
        if v > cbest:
            cbest,cwhere = v,(ell,A)
    alpha, ba, bA, btime = 1,1,1,0
    for t in range(1,time_max+1):
        alpha *= 3
        A = alpha.bit_length()
        # Maximize alpha/2^A, hence alpha/(2^A-alpha), using shifts.
        if (alpha << bA) > (ba << A):
            ba,bA,btime = alpha,A,t
    return cbest,cwhere,F(ba,(1 << bA)-ba),(btime,bA)


def descent_certificate():
    # For h>=512 these exact inequalities propagate: the right-hand
    # polynomial ratios are at most their h=512 ratio, smaller than 2.
    check(2**5120 > 28**10*(8*513)**133, 'p > 4(H+1) base')
    check(2**5120 > 18**10*(1024*513**2)**133, 'end logarithm base')
    check(514**266 < 2*513**266, 'dyadic induction ratio')
    P0 = 2**20
    upper = 2**512
    rows = []
    for _ in range(10):
        L = (upper-1).bit_length()
        c,cwhere,r,rwhere = extrema(4*L,60*L+3)
        H = c+F(4,3)+F(4,3)*(c+1)/(P0-1)
        bound = (H+1)/2+(3*H+1)*r/2
        nxt = ceilq(bound)
        rows.append({'source_upper_bits':L,'ell_max':4*L,'time_max':60*L+3,
                     'center_argmax':cwhere,'center_ceiling':ceilq(c),
                     'inverse_gap_argmax':rwhere,'inverse_gap_ceiling':ceilq(r),
                     'carry_ceiling':ceilq(H),'new_source_exclusive_upper':nxt})
        print(json.dumps(rows[-1]),flush=True)
        if nxt <= P0:
            return {'native_cutoff':P0,'rows':rows,'closed':True}
        check(nxt < upper,'coefficient reduction stalled')
        upper = nxt
    raise RuntimeError('coefficient reduction did not close')


def burst(ell,b):
    check(ell >= 2 and b >= 2,'invalid burst parameter')
    alpha,bb = 3**ell,1 << (ell-1+b)
    check(bb < alpha,'burst is not expanding')
    return [1]*(ell-1)+[b]


def verify(p,word_length,tail_cap):
    rows = orbit(p,cap=word_length+tail_cap)
    t,q,A,C,alpha,a = rows[-1]
    check(q < p,'no descent in forced tail')
    check(t > word_length,'descent inside expanding body')
    check(all(rr[-1]>=2 for rr in rows[word_length+1:]),'new rise in tail')
    check(C <= (2*(p-q)-1)*alpha,'WC failure')
    check(p**3*alpha-(1 << A)*q**3 >= p*t*alpha,'CP failure')
    return rows


def native_first_tests():
    choices = [(2,2),(3,2),(4,3),(6,4),(7,5),(12,8)]
    counts = {'sources':0,'steps':0,'center_increases':0,'carry_above_seven':0,
              'largest_bits':0,'max_carry_ceiling':0}
    selected = []
    for (e1,b1),(e2,b2),k1,k2,tail in itertools.product(
            choices,choices,(1,2,7,16),(1,3,10),((2,),(2,3),(5,2,2))):
        w1,w2 = burst(e1,b1),burst(e2,b2)
        T1,T2 = e1*k1,e2*k2
        T = T1+T2
        tt = [tail[i%len(tail)] for i in range(3*(T+1))]
        src,A,C,alpha = word_source(w1*k1+w2*k2+tt)
        # The least source is one actual integer supporting the entire word.
        # No splice of different CRT originals is made here.
        p = src
        rows = verify(p,T,len(tt))
        t,q,AA,CC,base,a = rows[-1]
        n1 = rows[T1][1]
        c1 = F(3**e1-2**e1,3**e1-2**(e1-1+b1))
        c2 = F(3**e2-2**e2,3**e2-2**(e2-1+b2))
        u1 = F(2**(e1-1+b1),3**e1)**k1
        u2 = F(2**(e2-1+b2),3**e2)**k2
        check(F(rows[T][3],rows[T][4]) == c1*(1-u1)+u1*c2*(1-u2),
              'joint exchange carry')
        check((3**e1-2**(e1-1+b1))*p+(3**e1-2**e1) >= 2*2**((e1-1+b1)*k1),
              'initial run source bound')
        check((3**e2-2**(e2-1+b2))*n1+(3**e2-2**e2) >= 2*2**((e2-1+b2)*k2),
              'transported second source bound')
        check(2**T <= (p+1)**15,'two-run source clock')
        # Uniform carry follows after charging both centers at actual scale.
        cmax = max(c1,c2)
        Ebound = cmax+F(4,3)+F(4,3)*(cmax+1)/(p-1)
        check(F(CC,base) <= Ebound,'tail carry majorant')
        counts['sources'] += 1
        counts['steps'] += t
        counts['center_increases'] += (c2 > c1)
        counts['carry_above_seven'] += (CC > 7*base)
        counts['largest_bits'] = max(counts['largest_bits'],p.bit_length())
        counts['max_carry_ceiling'] = max(counts['max_carry_ceiling'],ceilq(F(CC,base)))
        if len(selected)<6 and CC > 7*base:
            selected.append({'bursts':[[e1,b1,k1],[e2,b2,k2]],'tail':tail,
                             'source_bits':p.bit_length(),'time':t,
                             'carry_ceiling':ceilq(F(CC,base))})
    return {'counts':counts,'examples_above_constant_seven':selected}


def explicit_tests():
    # A rational near-return is a counterexample to a real-only WC argument.
    k,s = 7,3
    alpha,b = 9**k*3**s,8**k*4**s
    C = 5*alpha+b-6*8**k*3**s
    p = F(C+2*b,b-alpha)
    n = p
    native = []
    for a in [1,2]*k+[2]*s:
        raw = 3*n+1
        aa = (raw.numerator & -raw.numerator).bit_length()-1
        check(raw.denominator%2 and aa == a,'rational native valuation')
        n = raw/(1 << a)
        native.append(n)
    check(n == p-2 and min(native[:-1])>p,'rational first descent')
    check(C > 3*alpha,'rational WC does not fail')
    rational = {'k':k,'tail_twos':s,'p':str(p),'q':str(n),'carry':str(F(C,alpha))}

    # A fixed actual source with a high-center burst refutes the old cap E<7.
    w = burst(7,5)
    k = 10
    tail = [2]*3
    p,A,C,alpha = word_source(w*k+tail)
    rows = verify(p,7*k,len(tail))
    t,q,AA,CC,base,a = rows[-1]
    check(CC > 7*base,'high-center example did not refute E<7')
    native = {'burst':[7,5],'repetitions':k,'tail':2,'source':str(p),
              'endpoint':str(q),'time':t,'A':AA,'carry':str(F(CC,base))}
    return {'rational_WC_failure':rational,'native_E_above_seven':native}
