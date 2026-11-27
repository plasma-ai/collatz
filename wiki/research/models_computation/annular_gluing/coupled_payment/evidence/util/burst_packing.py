"""Original-dependent center packing and its bounded-run consumers."""

from fractions import Fraction as F
import itertools
import json

from burst_native import check, orbit, word_source
from burst_coefficients import burst, ceilq, extrema



def packing_certificate():
    c52,where52,_,_ = extrema(52,1)
    c256,where256,_,_ = extrema(256,1)
    check(c52 < 74 and c256 < 480, 'finite center ceilings')
    # c_ell <= 2(2ell)^13.3 <= 2^15 ell^14 by the published input.
    # Denominator 2^ell-1 >=2^(ell-1). The tail majorant ratio is <3/4.
    check(2*258**14 < 3*257**14, 'polynomial tail ratio')
    gamma = F(480,2**51)+F(2**18*257**14,2**257)
    check(gamma < F(1,2**40), 'packing coefficient')
    ebody = (F(74)+gamma*2**31)/(1-gamma)
    check(ebody < 75,'body carry bound')
    tail = F(75)+F(4,3)+F(4*76,3*(2**20-1))
    check(tail < 77,'tail carry bound')
    return {'low_center':str(c52),'low_argmax':where52,
            'middle_center_ceiling':480,'middle_argmax':where256,
            'gamma_upper':'2^-40','original_cutoff_inclusive':2**31,
            'body_carry_upper':75,'tail_carry_upper':77,
            'tail_original_min':2**20}


def bounded_runs():
    # A run has T <= (9/4) log2(q+1); transporting it multiplies this
    # logarithmic height by at most 5/2. For <=5 runs use safe integer
    # bounds ell<=40L, sigma<=435L+3.
    check(2**5120 > 28**10*(80*513)**133,'five-run carry comparison')
    check(2**5120 > 18**10*(131072*513**2)**133,'five-run logarithm comparison')
    check(514**266 < 2*513**266,'five-run dyadic propagation')
    P0 = 2**20
    upper = 2**512
    out = []
    for iteration in range(12):
        L = (upper-1).bit_length()
        c,cwhere,r,rwhere = extrema(40*L,435*L+3)
        if upper <= 2**31:
            H = F(77)
            method = 'weighted original-center packing'
        else:
            H = c+F(4,3)+F(4,3)*(c+1)/(P0-1)
            method = 'maximum center'
        nxt = ceilq((H+1)/2+(3*H+1)*r/2)
        row = {'L':L,'ell_max':40*L,'time_max':435*L+3,
               'center_argmax':cwhere,'center_ceiling':ceilq(c),
               'inverse_gap_argmax':rwhere,'inverse_gap_ceiling':ceilq(r),
               'carry_ceiling':ceilq(H),'method':method,'source_upper':nxt}
        out.append(row)
        print(json.dumps(row),flush=True)
        if nxt <= P0:
            return {'closed':True,'native_cutoff':P0,'rows':out}
        check(nxt < upper,'five-run coefficient reduction stalled')
        upper = nxt
    raise RuntimeError('five-run reduction did not close')


def actual_prefix_packing():
    # All actual small originals are sampled through the maximal sequence
    # of complete expanding bursts, including any change of center.
    records = {'sources':0,'bursts':0,'max_body_carry':None,
               'max_burst_count':None,'bad_uniform_seven':0}
    bestE,bestK = F(0),0
    for p in range(3,2**18,2):
        n,A,C,base,k = p,0,0,1,0
        while k < 1000:
            q = n
            ell = ((q+1)&-(q+1)).bit_length()-1
            nn,aa,cc,bb = n,A,C,base
            # Complete the native burst without assuming its final exponent.
            for _ in range(ell):
                raw = 3*nn+1
                a = (raw&-raw).bit_length()-1
                cc = 3*cc+(1 << aa)
                aa += a
                bb *= 3
                nn = raw >> a
            Alocal = aa-A
            if (1 << Alocal) >= 3**ell:
                break
            check(ell>=2,'length-one burst cannot expand')
            check(nn>n,'expanding block did not increase native endpoint')
            n,A,C,base = nn,aa,cc,bb
            k += 1
            check(C < 75*base,'original-weighted body bound')
            if F(C,base)>bestE:
                bestE = F(C,base)
                records['max_body_carry'] = [p,k,ell,str(bestE)]
            if C>7*base:
                records['bad_uniform_seven'] += 1
        check(k<1000,'unclosed sample burst count cap')
        records['sources'] += 1
        records['bursts'] += k
        if k>bestK:
            bestK=k
            records['max_burst_count']=[p,k]
    return records


def five_run_first_tests():
    choices=[(2,2),(3,2),(7,5),(12,8),(53,32)]
    # 53-1+32=84, below log2(3^53), is the finite center record.
    counts={'sources':0,'steps':0,'center_increases':0,
            'max_bits':0,'max_carry_ceiling':0}
    for idx in range(240):
        params=[]
        for j in range(5):
            e,b=choices[(idx//(5**(j%3))+2*j)%len(choices)]
            k=1+(idx+3*j)%4
            params.append((e,b,k))
        body=[a for e,b,k in params for a in burst(e,b)*k]
        T=len(body)
        pat=[(2,),(3,),(2,3),(5,2,2)][idx%4]
        tail=[pat[j%len(pat)] for j in range(2*T+3)]
        p,A,C,alpha=word_source(body+tail)
        rows=orbit(p,cap=3*T+3)
        t,q,AA,CC,base,a=rows[-1]
        check(q<p and t>T,'five-run forced descent')
        check(CC <=(2*(p-q)-1)*base,'five-run WC')
        check(p**3*base-(1 << AA)*q**3>=p*t*base,'five-run CP')
        E=F(0)
        x=F(1)
        at=0
        lastc=None
        for e,b,k in params:
            c=F(3**e-2**e,3**e-2**(e-1+b))
            r=F(2**(e-1+b),3**e)**k
            E += c*x*(1-r)
            x *= r
            at += e*k
            check(E==F(rows[at][3],rows[at][4]),'successive actual carry')
            if lastc is not None and c>lastc:
                counts['center_increases'] += 1
            lastc=c
        check(2**(2*T) <= (p+1)**291,'five-run clock bound')
        # 2T <= 291 L follows from T <= 9279 L/64 < 145 L.
        counts['sources'] += 1
        counts['steps'] += t
        counts['max_bits']=max(counts['max_bits'],p.bit_length())
        counts['max_carry_ceiling']=max(counts['max_carry_ceiling'],ceilq(F(CC,base)))
    return counts
