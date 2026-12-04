"""Exact conductor, product, height-divisor and comparison-cycle checks."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

from tools import Checker

EV = Path(__file__).resolve().parents[2] / 'evidence'
sys.path.insert(0, str(EV))
CHECKER = Checker(quiet=True)
from util.model import profile, rho, legal_heights, numerator
from util.cut_spacing import context_exponent

def need(test, message):
    if not CHECKER.check(message, bool(test)):
        raise ValueError(message)

def vp(x, p):
    x = abs(x)
    need(x != 0, 'nonzero valuation input')
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n

def cycle(multiplier, forcing, start):
    xs, word, x = [], [], start
    while x not in xs:
        need(len(xs)<1000, 'bounded control cycle')
        xs.append(x)
        top = multiplier*x+forcing
        exponent = vp(top, 2)
        need(exponent>=1, 'odd control branch')
        word.append(exponent)
        x = top // 2**exponent
    need(x == start, 'control closes at its first phase')
    return xs, word

def products(xs, word, multiplier=3, forcing=1):
    n = len(xs)
    need(n%2 == sum(word)%2 == 0, 'even totals for half products')
    t, a = n//2, sum(word)//2
    D, M = 2**a-multiplier**t, 2**a+multiplier**t
    for i in range(n):
        h = sum(word[(i+j)%n] for j in range(t))-a
        P, Q = 2**max(-h,0)*xs[i], 2**max(h,0)*xs[(i+t)%n]
        S, U = P+Q, P-Q
        p1=p2=F(1)
        for j in range(t):
            p1 *= 1+F(forcing, multiplier*xs[(i+j)%n])
            p2 *= 1+F(forcing, multiplier*xs[(i+t+j)%n])
        need(p1*p2 == F(2**(2*a), multiplier**(2*t)), 'exact product closure')
        need(Q/P == F(multiplier**t, 2**a)*p1, 'unsquared half identity and sign')
        need((Q/P)**2 == p1/p2, 'exact half-product identity')
        need(abs(U)*M < abs(D)*S, 'stronger exact proximity bound')
        if forcing == 1:
            need(abs(U)*2*multiplier**t < D*S, 'weaker positive-forcing proximity bound')
    return n

def profile_checks(word):
    p = profile(word)
    t,D,M = p['t'],p['D'],p['M']
    ds = {x.denominator for x in p['x']}
    need(len(ds)==1, 'common denominator')
    f=ds.pop()
    need({s.denominator for s in p['S']}=={gcd(f,D)}, 'exact S conductor')
    need({u.denominator for u in p['U']}=={gcd(f,M)}, 'exact U conductor')
    need((f==1)==all(s.denominator==u.denominator==1 for s,u in zip(p['S'],p['U'])), 'same-source integrality equivalence')
    need((f==1)==(rho(word)%(D*M)==0), 'cyclic numerator integrality')
    return p,f

def height_divisor(p, f):
    hs = [h for h in p['H'][:p['t']] if h]
    if not hs:
        return None
    g = reduce(gcd, hs)
    K=2**g-1
    K0=K//gcd(K,p['M'])
    need(all((p['M']*u).denominator==1 and int(p['M']*u)%K==0 for u in p['U']), 'forcing-gcd identity')
    full = all(u.denominator==1 for u in p['U'])
    switches=[]
    if full:
        need(all(int(u)%K0==0 for u in p['U']), 'complete-U phase divisor')
        for i in range(p['t']):
            if p['U'][i]*p['U'][i+1] < 0:
                H=p['H'][i]
                need(p['h'][i]*p['U'][i]>0, 'crossing orientation')
                need(3*abs(p['U'][i])+1 < 2**H, 'strict crossing inequality')
                need(3*K0+1 < 2**H, 'new height-divisor crossing bound')
                switches.append([i,H,int(p['U'][i])])
        need(switches, 'nonzero antiperiodic U crosses')
    return dict(height_gcd=g,forcing_gcd=K,phase_divisor=K0,full_U=full,switches=switches)

def zero_blocks(p):
    n=2*p['t'];result=[]
    for i in range(n):
        if p['H'][i] or not p['H'][(i-1)%n]:
            continue
        r=1
        while p['H'][(i+r)%n]==0:
            r+=1
            need(r<n,'nonconstant profile has finite zero blocks')
        word=tuple(p['alpha'][(i+j)%p['t']] for j in range(r))
        c=sum(word);end=(i+r)%n
        need(2**c*p['U'][end]==3**r*p['U'][i],'exact collapsed zero U')
        need(2**c*p['S'][end]==3**r*p['S'][i]+2*rho(word),'exact collapsed zero S reset')
        U=p['U'][i]
        need(c==vp(U.numerator,2)-vp(U.denominator,2),'zero-block length exhausts U valuation')
        need(r<=c,'zero-block length is bounded by its own initial valuation')
        result.append(dict(cut=i,length=r,total=c,word=word,U_start=str(U),U_end=str(p['U'][end]),S_reset_numerator=2*rho(word)))
    return result

def check_conductors():
    data=json.loads((EV/'assets/controls.json').read_text())['sources']
    out={'native':{},'controls':[]}
    phases=0
    for name,row in data.items():
        w=tuple(row['word']);p,f=profile_checks(w)
        phases += products(p['x'], w)
        out['native'][name]=dict(word=w,denominator=f,S_denominator=p['S'][0].denominator,
                                 U_denominator=p['U'][0].denominator,
                                 height_values=sorted(set(p['H'])),divisor=height_divisor(p,f))
        K=reduce(gcd,(2**h-1 for h in p['H']))
        actual_divisor=f*K//gcd(f*K,p['M']) if K else 1
        for i in range(p['t']):
            U=f*p['U'][i]
            need(U.denominator==1 and int(U)%actual_divisor==0,'changed-forcing complete divisor')
            if p['U'][i]*p['U'][i+1]<0:
                need(3*abs(U)+f < f*2**p['H'][i],'changed-forcing crossing retained')
        out['native'][name]['actual_forcing_phase_divisor']=actual_divisor
        out['native'][name]['cyclic_runs']=sum(w[i]==1 and w[i-1]!=1 for i in range(len(w)))
        out['native'][name]['zero_blocks']=zero_blocks(p)
    # Actual 3x-1, negative 3x+1, and 5x+1 controls for first-mismatch valuations.
    pair_count=0
    for m,c,s in ((3,-1,1),(3,-1,5),(3,-1,17),(3,1,-1),(3,1,-5),(3,1,-17),(5,1,1),(5,1,13),(5,1,17)):
        xs,w=cycle(m,c,s)
        need(len(w)%2 or sum(w)%2, 'comparison has no primitive even-even antecedent')
        for i,j in combinations(range(len(w)),2):
            _,total,first=context_exponent(w,i,j)
            gap=abs(xs[j]-xs[i])
            need(vp(gap,2)==total+first, 'first mismatch on integer controls')
            need(F(gap,2**vp(gap,2)*m**vp(gap,m)).denominator==1, 'smooth integer core')
            pair_count+=1
        if c==-1:
            phases += products(xs*2,w*2,m,c)
        out['controls'].append(dict(multiplier=m,forcing=c,values=xs,word=w))
    out['product_phases']=phases
    out['comparison_pairs']=pair_count
    # The old two-height corner proposal is already contradicted by den11.
    p=profile(data['den11']['word']);H=max(p['H']);k=2**H-1
    A=sum(p['c']);B=sum(c for c,h in zip(p['c'],p['H'][:p['t']]) if h)
    D=p['D']
    need((2*A+k*B)%D==0 and A%D!=0 and (A+k*B)%D!=0, 'both corners fail despite ordinary S')
    out['two_height_corner_failure']=dict(D=D,H=H,k=k,A=A,B=B,F=2*A+k*B,
        gcd_D_k=gcd(D,k),gcd_D_B=gcd(D,B),corner_residues=[A%D,(A+k*B)%D])
    noreturn=(1,2,1,1,1,1,1,1,1,3,1,2,1,1,3,2,1,2,4,2)
    p,f=profile_checks(noreturn)
    need(f==499 and min(p['x'])==F(4513,499),'no-return fixture')
    need(all(noreturn!=noreturn[j:]+noreturn[:j] for j in range(1,len(noreturn))), 'no-return word primitive')
    need(all(u.denominator==1 for u in p['U']),'no-return full U')
    need(len(set(zip(p['h'],p['U'])))==len(noreturn),'all signed states distinct')
    products(p['x'],noreturn)
    out['proximity_no_return']=dict(word=noreturn,forcing=f,minimum=str(min(p['x'])),
        h=p['h'],U=list(map(int,p['U'])),D=p['D'],M=p['M'],
        maximum_relative_gap=str(max(abs(u)/s for u,s in zip(p['U'],p['S']))))
    # First test on the retained 2538 sources; reconstruct their exact words.
    counts=Counter(); twoheight=[]; divisor_examples=[]
    for row in json.loads((EV/'assets/target_selection_sources.json').read_text())['sources']:
        f,start,K,Atotal=int(row[0]),int(row[1]),row[2],row[3]
        xs,w=cycle(3,f,start)
        need(len(w)==K and sum(w)==Atotal, 'retained totals reconstructed')
        p,f2=profile_checks(tuple(w));need(f==f2,'retained reduced forcing')
        d=height_divisor(p,f)
        counts['sources']+=1
        counts['height_gcd_'+str(d['height_gcd'])]+=1
        if d['phase_divisor']>1:
            divisor_examples.append(dict(forcing=f,start=start,word=w,divisor=d))
        if len(set(h for h in p['H'] if h))==1:
            twoheight.append(dict(forcing=f,start=start,word=w,divisor=d))
    out['sample_counts']=dict(counts)
    out['twoheight_full_U_sources']=twoheight
    out['nontrivial_height_divisor_examples']=divisor_examples
    return out
