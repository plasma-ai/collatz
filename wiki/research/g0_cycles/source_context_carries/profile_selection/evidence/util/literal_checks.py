"""Independent exact finite checks of the profile constructions and scope.

No cached success is accepted. Literal witnesses and modular factorizations
are recomputed from their words; the new same-count native minima are checked
by direct positive-integer first returns, not by the min-plus recurrence.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from triple_spans import require, source, charge
from peak_profiles import solve as peak
from binary_profiles import solve as binary

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def get(name): return json.loads((HERE/name).read_text())


def literal(word,x,c,g=3):
    require(min(x)>0 and all(n%2 for n in x),'positive odd state')
    require(charge(word,x,g)==[c]*len(x),'literal recurrence')


def first_returns(c,bound,limit,g=3):
    result=[]; steps=0
    for n in range(1,bound,2):
        z=n; aa=0
        for k in range(1,limit+1):
            v=g*z+c
            require(v>0,'positive return scan')
            a=(v&-v).bit_length()-1
            z=v>>a; aa+=a; steps+=1
            if z<n: break
            if z==n:
                result.append((n,k,aa)); break
    return result,steps


def main():
    report={}; comparisons=[]
    old={r['name']:r for r in get('structural_checks.json')['block_tests']}
    for r in get('rounding_profiles.json'):
        require(r['admitted_profiles']==old[r['name']]['proper_zero_masks'],'complete profile count agrees')
        fit=r['first_fit']
        if fit:
            x=r['source']; u=fit['carry']; c=r['forcing']
            a=F(fit['alpha']); b=F(fit['beta'])
            q=0 if c==1 else u[0]*pow(x[0],-1,c)%c
            require(all((v-q*z)%c==0 for z,v in zip(x,u)),'one native source class')
            rounded=[q*z+c*((((a-q)*z/c+b).numerator)//(((a-q)*z/c+b).denominator)) for z in x]
            require(rounded==u,'all real affine floor parameters')
            residual=[v-a*z for z,v in zip(x,u)]
            require(max(residual)-min(residual)<c,'strict corridor width')
        comparisons.append(r['name'])
    report['rounding_counts_and_floor_witnesses']=comparisons
    # A true ordinary row already defeats replacing literal binary
    # charge by its average over a common floor offset.
    require(4*7-3*9==1,'ordinary positive row for averaging control')
    charges=[]
    for beta in (F(1,3),F(5,6)):
        vals=[F(z,3)+beta for z in (9,7)]
        uu=[v.numerator//v.denominator for v in vals]
        charges.append(4*uu[1]-3*uu[0])
    require(charges==[-1,3] and F(2,3)*charges[0]+F(1,3)*charges[1]==F(1,3),
            'averaged unit row does not supply a binary value')
    report['ordinary_rounding_average_control']={'row':[9,7],'exponent':2,
        'alpha':'1/3','charges':charges,'mean':'1/3'}
    r=get('rounding_census.json')['no_binary'][0]
    word,x,c,d=source(r['word']); k=len(word); mod=d//c
    weights=[]; a=0
    for i,e in enumerate(word): weights.append(3**(k-1-i)*2**a); a+=e
    one_rows=sum(1<<i for i,e in enumerate(word) if e==1)
    complete=(1<<k)-1; legal=admitted=0
    for tail in range(1<<(k-1)):
        hs=(tail<<1)|1
        if hs==complete: continue
        next_bits=(hs>>1)|((hs&1)<<(k-1))
        if hs&~next_bits&one_rows: continue
        legal+=1
        total=sum(w for i,w in enumerate(weights) if (hs>>i)&1)
        admitted+=total%mod==0
    require(admitted==0 and binary(word)['outcome']=='no_binary_profile','independent eighteen-letter failure')
    row=peak(word,3,2)
    require(row['outcome']=='strict' and row['target_minimum']==13291,'height-two repair')
    literal(row['target_word'],row['target_states'],c)
    report['binary18']={'proper_legal_masks':legal,'admitted':admitted,'height_two_minimum':13291}
    minima=[]
    follow=get('native_minima.json')
    for row in (follow[0],follow[-1]):
        require(not row['strict'] and row['complete_for_same_counts'],'complete height result')
        w=row['word']; xx=row['source']; cc=row['forcing']; kk=len(w); aa=sum(w)
        literal(w,xx,cc)
        returns,steps=first_returns(cc,min(xx),kk)
        require(not any(aa*t==s*kk for n,t,s in returns),'independent same-count minimum')
        minima.append({'forcing':cc,'minimum':min(xx),'odd_minima_checked':(min(xx)-1)//2,
                       'first_return_limit':kk,'steps':steps})
    report['independent_minima']=minima
    repeats=get('repeated_returns.json'); xs=repeats['source_states']; word=repeats['source_word']
    c=repeats['forcing']; kk=len(word); aa=sum(word); p=2**aa; q=3**kk; gg=(p-q)//c
    literal(word,xs,c)
    lap_counts=Counter(); dyadic_checks=0; two_factor_checks=0
    for r in repeats['same_average_returns']:
        w=r['target_word']; yy=r['target_states']; h=r['height']; u=r['carry']; n=r['source_laps']
        literal(w,yy,c); ew=word*n; xx=xs*n
        require(min(yy)<min(xs) and len(set(yy))==len(yy),'strict primitive native cycle')
        require(all((z+v)==(y<<hh) for z,v,y,hh in zip(xx,u,yy,h)),'literal profile relation')
        require(charge(ew,u,3)==[c*((1<<v)-1) for v in h],'full carry rows')
        # Direct monodromy checks F_c^K(z)=2^A z_next_lap, with
        # dyadic homogeneity paid using integer F_c at every substep.
        for j in range(n):
            z=xx[j*kk]+u[j*kk]; zz=z
            for i in range(kk):
                power=zz&-zz
                zz=3*zz+c*power
            expected=(xx[((j+1)%n)*kk]+u[((j+1)%n)*kk])*p
            require(zz==expected,'homogeneous source-lap map')
            dyadic_checks+=1
        if n==2:
            weights=[]; prefix=0
            for i,e in enumerate(word): weights.append(3**(kk-1-i)*2**prefix); prefix+=e
            s0=sum(w*((1<<v)-1) for w,v in zip(weights,h[:kk]))
            s1=sum(w*((1<<v)-1) for w,v in zip(weights,h[kk:]))
            require((s0+s1)%gg==0 and (s0-s1)%(p+q)==0,'both full coprime factors')
            require(gcd(gg,p+q)==1 and q*s0+p*s1==r['weighted_charge'],'factorization identity')
            require(u[0]+u[kk]==(s0+s1)//gg,'carry sum')
            require(u[kk]-u[0]==c*(s0-s1)//(p+q),'carry difference')
            two_factor_checks+=1
        lap_counts[n]+=1
    report['repeat_profiles']={'counts_by_laps':dict(lap_counts),'dyadic_monodromy_checks':dyadic_checks,
                               'two_lap_factor_checks':two_factor_checks}
    controls=[]
    for g,c,w,x in [(3,-1,[1,2],[5,7]),
                    (3,-1,[1,1,1,2,1,1,4],[17,25,37,55,41,61,91]),
                    (5,1,[1,1,5],[13,33,83]),(5,1,[1,3,3],[17,43,27])]:
        literal(w,x,c,g); controls.append({'multiplier':g,'forcing':c,'minimum':min(x)})
    five,steps=first_returns(1,13,6,g=5)
    require(not any(7*t==3*a for n,t,a in five),'five control has no smaller one/two-lap equal-average return')
    require(3*8+(8&-8)>3*9+(9&-9),'three map has a dyadic fold')
    require(5*8+(8&-8)>5*9+(9&-9),'five map also has a dyadic fold')
    report['literal_controls']=controls
    report['five_small_equal_average_returns']={'all_first_returns':five,'steps':steps,'qualified_matches':0}
    (HERE/'literal_checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
