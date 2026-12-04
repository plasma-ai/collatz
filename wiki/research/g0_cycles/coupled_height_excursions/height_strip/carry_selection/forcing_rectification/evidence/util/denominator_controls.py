"""Exact internal replay, residue-location tests, and large-size repair test.

No universal target nonemptiness is inferred. All checks remain active under
Python -O. Native forcing and unit scaling are kept separate throughout.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from util.sum_cycle_control import construct, need, rho, v2

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def cycle(d, x0, multiplier=3, cap=20000):
    x, xs, word = x0, [], []
    seen = set()
    while x not in seen:
        seen.add(x); xs.append(x)
        z = multiplier*x+d
        need(z != 0, 'no zero numerator')
        e = v2(z); word.append(e); x = z >> e
        need(len(word) <= cap, 'fixture cycle closes within explicit cap')
    need(x == x0, 'fixture starts on its primitive cycle')
    return xs,word


def numerator(w, multiplier=3):
    value = A = 0
    for e in w:
        value = multiplier*value+(1 << A)
        A += e
    return value


def plus_cell(t,a,d):
    """Complete minimum bound, proved on the denominator_controls research page; no orbit cap."""
    def allowed(m):
        return (1 << a)*m**t <= (3*m+d)**t
    lo,hi = 0,1
    while allowed(hi): hi *= 2
    while hi-lo > 1:
        mid=(lo+hi)//2
        if allowed(mid): lo=mid
        else: hi=mid
    need((lo == 0 or allowed(lo)) and not allowed(lo+1), 'exact minimum boundary')
    hits=[]
    for x0 in range(1,lo+1,2):
        x=x0; total=0
        for i in range(t):
            z=3*x+d; e=v2(z); x=z >> e; total+=e
            if x < x0 or total > a: break
        else:
            if x == x0 and total == a: hits.append(x0)
    return hits,lo


def minus_cell(t,a,d):
    """Every odd-period cycle has a positive phase strictly below d/3."""
    hits=[]
    necklaces=set()
    for x0 in range(1,(d-1)//3+1,2):
        x=x0;total=0;word=[]
        for _ in range(t):
            z=-3*x+d
            if not z: break
            e=v2(z);x=z >> e;total+=e;word.append(e)
            if total>a: break
        if len(word)==t and total==a and x==x0:
            hits.append((x0,word))
            necklaces.add(min(tuple(word[i:]+word[:i]) for i in range(t)))
            M=(1 << a)+3**t
            need(d*numerator(word,-3) == M*x0, 'signed numerator, not absolute numerator')
    return hits,necklaces


def primitive(w):
    return all(w != w[:p]*(len(w)//p) for p in range(1,len(w)) if len(w)%p==0)


def modular_minus_word(t,a,modulus):
    """Exact residue DP, prefix unions remove the composition branching.

    Row j records all signed numerators after j letters, indexed by excess
    exponent E-j. A target word is reconstructed from the retained rows.
    """
    excess=a-t;full=(1 << modulus)-1;inv=pow(-3,-1,modulus)
    powers=[pow(2,e,modulus) for e in range(a+1)]
    perms=[(-3*r)%modulus for r in range(modulus)]
    def transform(mask,shift):
        if mask==full:return full
        out=0
        while mask:
            bit=mask&-mask;r=bit.bit_length()-1;mask-=bit
            out |= 1 << ((perms[r]+shift)%modulus)
        return out
    rows=[[1]+[0]*excess]
    for j in range(t):
        total=0;current=[]
        for k in range(excess+1):
            total |= transform(rows[-1][k],powers[j+k])
            current.append(total)
        rows.append(current)
    if not rows[t][excess]&1:return None
    E=a;r=0;reverse=[]
    for j in range(t,0,-1):
        for prev_E in range(j-1,E):
            k=prev_E-(j-1)
            if k>excess:break
            prev_r=(r-powers[prev_E])*inv%modulus
            if rows[j-1][k] >> prev_r & 1:
                reverse.append(E-prev_E);E=prev_E;r=prev_r;break
        else:raise AssertionError('reachable state has a predecessor')
    need(E==0 and r==0,'residue DP backtracks to the empty word')
    w=reverse[::-1]
    need(len(w)==t and sum(w)==a and min(w)>=1 and numerator(w,-3)%modulus==0,
         'reconstructed positive signed target word')
    return w


def seam_test(d,xs,w,cut):
    n=len(w);t=n//2;a=sum(w)//2
    ww=w[cut:]+w[:cut];xx=xs[cut:]+xs[:cut]
    H=sum(ww[:t])-a
    need(H>0,'oriented positive height cut')
    L=1 << H;c=3**t;D=(1 << a)-c;M=(1 << a)+c;B=1 << (a+H+1)
    A=numerator(ww[:t]);C=numerator(ww[t:]);S=F(A+L*C,D)
    need(S.denominator == 1, 'ordinary unit-scaled sum')
    S=int(S);G=L*C-A
    X,Y=xx[0],xx[t]
    u=X-L*Y
    need(X+L*Y == d*S and d*G == M*u,'one exchanged rational source')
    need(gcd(X,d)==1 and M%d==0, 'reduced source denominator')
    residue=((1 << (a+H))-A)*pow(c,-1,B)%B
    need((X-d*residue)%B==0,'full unit cylinder congruence')
    k0=(-X*pow(B,-1,d))%d if d>1 else 0
    need((X+k0*B)%d==0,'source-to-unit integer lift congruence')
    left,right=sorted((F(-u,2*B),F(u,4*c*L)))
    # Include positivity x in (0,S), which is necessary for both positive starts.
    left=max(left,F(-X,B));right=min(right,F(d*S-X,B))
    first=k0+((left-k0)//d+1)*d
    accepted=[]
    k=first
    while k<right:
        x=(X+k*B)//d;y=F(S-x,L)
        need(y.denominator==1 and x%2 and y.numerator%2,'ordinary odd paired starts')
        xt=F(c*x+A,1 << (a+H));yt=F(c*y+C,1 << (a-H))
        need(xt.denominator==yt.denominator==1,'both ordinary endpoints')
        delta=x-yt;kk=x-L*xt
        need(delta==2*L*(M//d)*k,'quantized exact seam defect')
        need(kk==F(u,d)+F(2*L*D*k,d),'signed shift in the other defect')
        need((2*x-S)*(L*xt-yt)==delta**2-kk**2<0,'exact reversal')
        accepted.append(dict(k=k,x=x,y=int(y),xt=int(xt),yt=int(yt)))
        k+=d
    return dict(cut=cut,H=H,S=S,u=u,k_residue=k0,k_modulus=d,
                interval=[str(left),str(right)],reversals=accepted,
                small_defect_exclusion=abs(u)<=4*c*L,
                x_star=str(F(X,d)))


def check_fixture(d,x0):
    xs,w=cycle(d,x0)
    t=len(w)//2;a=sum(w)//2;D=(1 << a)-3**t;M=(1 << a)+3**t;r=rho(w)
    need(len(w)%2==0 and sum(w)%2==0 and t%2==1 and a<2*t and primitive(w),'full domain')
    h=[sum((w+w)[i:i+t])-a for i in range(2*t)]
    need(len(set(map(abs,h)))>1 and gcd(x0,d)==1,'changing primitive forcing')
    need(d*r==D*M*x0,'full ordinary source closure')
    gD,gM=gcd(D,r),gcd(M,r)
    unit,B=plus_cell(t,a,1)
    own_plus,own_B=(plus_cell(t,a,d) if gM==M else (unit,None))
    fm=M//gM
    mh,mn=minus_cell(t,a,fm) if fm<=10000 else (None,None)
    seams=[seam_test(d,xs,w,i) for i in range(2*t) if h[i]>0] if gD==D else []
    U=[F((xs[i] << max(-h[i],0))-(xs[(i+t)%(2*t)] << max(h[i],0)),d)
       for i in range(2*t)]
    return dict(d=d,x0=x0,t=t,a=a,word=w,minimum=str(F(min(xs),d)),
                gD=gD,gM=gM,D=D,M=M,unit_bound=B,unit_targets=unit,
                own_plus_bound=own_B,own_plus_targets=own_plus,
                minus_forcing=fm,minus_positive_small_hits=None if mh is None else len(mh),
                minus_distinct_cycles=None if mn is None else len(mn),
                minus_first=None if not mh else mh[0],
                minimum_lattice_ratio=str(min(abs(u)/(2 if h[i]==0 else 1) for i,u in enumerate(U))),
                seams=seams)


def large_sum_repair():
    seed=json.loads((ASSETS/'sum_cycle.json').read_text())
    # The cycle arrays are mathematical input, not an asserted success log.
    baseline=construct(seed['S'],seed['H'],seed['alpha'],cut=len(seed['S'])-1)
    need(F(baseline['minimum'])>1000 and F(baseline['minimum_U'])<1,
         'first large-source construction still fails the trace magnitude floor')
    r=construct(seed['S'],seed['H'],seed['alpha'],cut=seed['chosen_cut'])
    need(r is not None and F(r['minimum'])>3375 and F(r['minimum_U'])>F(19,10),
         'large minimum and every signed trace above the ordinary lattice floor')
    need((r['t'],r['a'],int(r['gM']))==(559,886,247), 'reported large-source dimensions and cofactor')
    need(set(r['H'])=={1,2,3,4}, 'reported changing absolute heights')
    t,a=r['t'],r['a'];d=int(r['d']);D=int(r['D']);M=int(r['M']);w=r['word']
    need(gcd(d,D)==1 and d>1, 'missing ordinary U rather than D')
    hits,B=plus_cell(t,a,1)
    need(not hits and B==45088,'complete unit half cell, hence empty same-forcing plus cell')
    r['unit_bound']=B;r['unit_targets']=hits
    # Replay the explicit signed target; no discovery search is needed.
    v=[1]*554+[4,1,1,2,324]
    nm=numerator(v,-3);y0=F(d*nm,M);y=y0
    need(nm==(3**559-238*(1 << 554))//5, 'closed-form signed numerator')
    need(y0.denominator==1, 'signed target integral at actual forcing')
    for e in v:
        z=-3*y+d
        need(z.denominator==1 and v2(z.numerator)==e, 'signed target exact valuation')
        y=z/(1 << e)
    need(y==y0, 'signed target closes')
    signed=dict(word=v,x0=str(y0))
    r['simple_minus_target']=signed
    (HERE/'large_sum_source.json').write_text(json.dumps(r,indent=2)+'\n')
    return {k:r[k] for k in ['t','a','D_bits','M_bits','gM','minimum','minimum_U','unit_bound']} | {
        'minus_target_found':signed is not None,
        'minimum_decimal_for_display':float(F(r['minimum'])),
        'minimum_U_decimal_for_display':float(F(r['minimum_U']))}


def check_denominator_controls():
    signed_certificate=[]
    for start in range(1,17,2):
        x=start; total=0
        for _ in range(11):
            z=-3*x+49; e=v2(z); x=z >> e; total+=e
        signed_certificate.append((start,x,total))
    need(signed_certificate==[(1,-5,30),(3,-1,15),(5,13,14),(7,7,22),
                             (9,1,32),(11,23,32),(13,-1,13),(15,23,30)],
         'complete eight-start signed refutation certificate')
    # A local literal unit pair refutes automatic sign-of-V midpoint rounding.
    # It is deliberately not claimed to be a closed source counterexample.
    x,y,H=25,3,3
    e,f=v2(3*x+1),v2(3*y+1)
    xp,yp=(3*x+1) >> e,(3*y+1) >> f
    Hnext=H+f-e
    S=[x+(y << H),xp+(yp << Hnext)]
    U=[x-(y << H),xp-(yp << Hnext)]
    V=[U[0],-U[1]]
    rounded=[(s+1)//2 for s in S]
    need((e,f,Hnext,S,U,V,rounded)==(2,1,2,[49,39],[1,-1],[1,1],[25,20]),'local unit midpoint witness')
    need((rounded[1] << e)-3*rounded[0]==5,'unit midpoint forcing is not a power of two')
    rows=[check_fixture(d,x) for d,x in [(59,149),(2741,2219),(49,25),(193,91),
                                       (3787,379541),(1091,77213),(439,4513),(125,899),(251,1445)]]
    expected=[(59,3,5,5,2,3),(2741,9,17,1,27,8),(49,11,19,3,0,11),
              (193,25,42,4,0,20),(3787,29,46,386,0,26),
              (1091,41,65,1192,0,39),(439,63,100,205,0,62)]
    actual=[(r['d'],r['t'],r['a'],r['unit_bound'],r['minus_distinct_cycles'],
             len(r['seams'])) for r in rows[:7]]
    need(actual==expected, 'complete displayed D-full source and target table')
    need(all(r['gD']==r['D'] and r['d']==r['M']//r['gM'] and
             gcd(r['d'],r['D'])==1 for r in rows[:7]), 'all seven full-D source hypotheses')
    need(all(r['gM']==r['M'] for r in rows[7:]), 'both full-M mirror source hypotheses')
    need(all(s['small_defect_exclusion'] for r in rows[:7] for s in r['seams']),
         'all 169 positive-height control cuts satisfy the conditional bound')
    for r in rows:
        need(not r['unit_targets'],'all stated finite unit half cells empty')
        need(not r['own_plus_targets'],'own-forcing plus half target absent on all fixtures')
        need(not any(s['reversals'] for s in r['seams']),'fixture word unit cylinders have no reversal')
        if r['d'] in (49,193,3787,1091,439):
            need(r['minus_distinct_cycles']==0,'own-denominator minus rectification fails')
    need(rows[0]['minus_distinct_cycles']==2,'59 has two cycles, not six cycles')
    need(rows[-2]['own_plus_bound']==6220 and rows[-1]['own_plus_bound']==7985,'mirror complete bounds')
    # Simple complete trial division suffices for both modest prime-D claims.
    for p in [347141,3550757901661]:
        need(p>3 and p%2 and p%3,'prime-D small prime checks')
        k=5
        while k*k<=p:
            need(p%k and p%(k+2),'prime-D trial division')
            k+=6
    need(all(s['small_defect_exclusion'] for r in rows[:4] for s in r['seams']),
         '59/2741/49/193 pass the proved small-defect exclusion')
    controls=[]
    for multiplier,d,x in [(3,1,-1),(3,1,-5),(3,1,-17),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        xs,w=cycle(d,x,multiplier)
        controls.append(dict(multiplier=multiplier,forcing=d,start=x,primitive_odd=len(w),
                             primitive_shortcut=sum(w),word=w))
    out=dict(fixtures=rows,signed_controls=controls,large_sum=large_sum_repair())
    (HERE/'denominator_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(fixtures=[dict(d=r['d'],t=r['t'],a=r['a'],
                                        minus_cycles=r['minus_distinct_cycles'],unit_bound=r['unit_bound'],
                                        seam_cuts=len(r['seams']),small_defect_cuts=sum(s['small_defect_exclusion'] for s in r['seams']),
                                        minimum=r['minimum'],minimum_lattice_ratio=r['minimum_lattice_ratio']) for r in rows],
                         signed_controls=controls,large_sum=out['large_sum'])))
