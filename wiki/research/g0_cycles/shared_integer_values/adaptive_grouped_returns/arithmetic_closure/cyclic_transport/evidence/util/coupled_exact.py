"""All count allocations for 43-removing two-path mixing at specified cuts.

W can be absorbed into both arcs, so W=empty loses no literal target.
For initial h exponents 1 or5, the actual phase ratio is a square mod43.
If the arc slopes differ mod43, coupling is exactly q=-1 mod43; when
they agree the phase ratio is1 and coupling is impossible. Every feasible
Q count (l,s) with l-27s=21 mod42 is tested, including signed mixtures.
"""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
from mixing_test_lib import rho,decode
from shared import root


def segment_bits(c,l,s):
    if l==0:
        return [0]*s if c==0 else None
    if c<=0:
        return None
    lead=(c&-c).bit_length()-1
    if s-lead<l:
        return None
    w=decode(c>>lead,l,s-lead)
    if w is None:
        return None
    return [0]*lead+sum(([1]+[0]*(e-1) for e in w),[])


def bit_rho(bits):
    c=0
    for i,b in enumerate(bits):
        c=(3 if b else 1)*c+b*(1<<i)
    return c


def odd_word(bits):
    lead=bits.index(1)
    b=bits[lead:]+bits[:lead]
    places=[i for i,v in enumerate(b) if v]
    return [j-i for i,j in zip(places,places[1:]+[len(b)])]


def scan(name,w,first_only=False,coupled_only=True,general_phases=False):
    h=[];starts=[]
    for a in w:
        starts.append(len(h));h += [1]*(a+3)+[5]
    m=len(h);E=sum(h);D=2**E-3**m
    if D%43:
        raise ArithmeticError('resonant source')
    pw2=[1<<s for s in range(E+1)]
    pw3=[3**l for l in range(m+1)]
    all_candidates=[(l,s,pw3[l],pw2[s]) for l in (range(m+1) if general_phases else range(1,m))
                for s in range(l,l+E-m+1) if (l-27*s-21)%42==0]
    pref=[0];cp=[0]
    for e in h*2:
        cp.append(3*cp[-1]+(1<<pref[-1]));pref.append(pref[-1]+e)
    def path(i,length):
        s=pref[i+length]-pref[i]
        c=(cp[i+length]-pw3[length]*cp[i])>>pref[i]
        return s,c
    counts=Counter();hits=[];failed_complements=[]
    initial=starts[:1] if first_only else starts
    for ti,i in enumerate(initial):
        for j in starts:
            if i==j:
                continue
            L=(j-i)%m
            su,cu=path(i,L);sv,cv=path(j,m-L)
            u=F(pw3[L],pw2[su]);v=F(pw3[m-L],pw2[sv])
            b=F(cu,pw2[su]);d=F(cv,pw2[sv])
            if u==v:
                counts['equal_slope_pairs']+=1
                continue
            if coupled_only and (v-u).numerator%43==0:
                counts['uncouplable_pairs']+=1
                continue
            aa=(d-b)/(v-u);bb=(v*b-u*d)/(v-u)
            den=aa.denominator*bb.denominator//gcd(aa.denominator,bb.denominator)
            an=int(aa*den);bn=int(bb*den)
            counts['couplable_pairs']+=1
            candidates=all_candidates if coupled_only else [
                (L+x,su-y,pw3[L+x],pw2[su-y])
                for x in range(-3,4) for y in range(-7,8)
                if 1<=L+x<m and L+x<=su-y<=L+x+E-m]
            for l,s,three,two in candidates:
                counts['count_allocations']+=1
                top=an*three+bn*two
                if top<0 or (top==0 and l>0):
                    continue
                rq,rem=divmod(top,den)
                if rem:
                    continue
                counts['integer_Q_numerator']+=1
                Q=segment_bits(rq,l,s) if general_phases else decode(rq,l,s)
                if Q is None:
                    continue
                counts['literal_Q']+=1
                q=F(three,two);r=(q-u)/(v-u)
                if r in (0,1):
                    continue
                rp=(r*v*b+(1-r)*u*d)/q*pw2[E-s]
                if rp.denominator!=1:
                    counts['noninteger_P_numerator']+=1
                    if len(failed_complements)<3:
                        failed_complements.append(dict(i=i,j=j,Q=Q,r=str(r),P_counts=[m-l,E-s],P_rho=str(rp)))
                    continue
                P=segment_bits(int(rp),m-l,E-s) if general_phases else decode(int(rp),m-l,E-s)
                if P is None:
                    counts['nonliteral_P']+=1
                    if len(failed_complements)<3:
                        failed_complements.append(dict(i=i,j=j,Q=Q,r=str(r),P_counts=[m-l,E-s],P_rho=str(rp)))
                    continue
                counts['literal_target']+=1
                target=P+Q;M=r.denominator
                htarget=odd_word(target) if general_phases else target
                rt=root(htarget);Dh=2**sum(rt)-3**len(rt)
                adm=gcd(M,Dh)==1 or 15%M==0
                counts['source_admitted']+=adm
                rr=bit_rho(target) if general_phases else rho(target)
                rot=h[i:]+h[:i]
                other=h[j:]+h[:j]
                if rr!=r*rho(rot)+(1-r)*rho(other):
                    raise ArithmeticError('actual mixed fixed-point identity')
                if coupled_only and rr%43:
                    raise ArithmeticError('coupled numerator')
                hits.append(dict(i=i,j=j,r=str(r),M=str(M),source_admitted=adm,
                                 target=target,odd_word=htarget,root=rt,root_D=str(Dh)))
        if ti%10==9:
            print(name,ti+1,'of',len(initial),dict(counts),flush=True)
    result=dict(name=name,m=m,E=E,first_phase_only=first_only,
                coupled_only=coupled_only,general_phases=general_phases,candidate_counts=len(all_candidates),phase_indices=starts,
                counts=dict(counts),hits=hits,failed_complements=failed_complements)
    print(name,'finished',dict(counts),flush=True)
    return result


if __name__=='__main__':
    base=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'
    words=json.loads((base/'matched_paths/evidence/assets/words.json').read_text())
    other=json.loads((base/'evidence/assets/fixtures.json').read_text())
    result={}
    for name,w,one in [('run_zeros_39',words['run_zeros_39'],False),
                       ('coprime_contents_61',words['coprime_contents_61'],False),
                       ('square_free_179',list(map(int,other['anchor_counterexample'])),True)]:
        result[name]=scan(name,w,one)
        (OUT/'coupled_exact.json').write_text(json.dumps(result,indent=2))
