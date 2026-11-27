"""First tests of odd-conductor descent in complete delayed kernels.

The corpus import is only for the small saturated-kernel calculations.
The modular shadows are reconstructed independently from finite words.
They are varying positive integer realizers, never an infinite DIV orbit.
"""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/util'))
import adaptive_kernels as ad
from span_controls import need,history,v2


def strip6(n):
    n=abs(n)
    if n==0:
        return 0
    while n%2==0:
        n//=2
    while n%3==0:
        n//=3
    return n


def strip_at(n,primes):
    n=abs(n)
    if not n:
        return 0
    for p in primes:
        while n%p==0:
            n//=p
    return n


def matrix_image_index(H,T,S):
    rho=[2**(S-t) for t in range(S+1)]
    C=[[H[T+t][0] for t in range(S+1)]]
    K=ad.saturated(C,S+1)
    R=[(rho[t]*H[T+t+1][1],H[T+t+1][0]) for t in range(S+1)]
    I=[ad.ker.mix(k,R) for k in K]
    index=0
    for i,f in enumerate(I):
        for g in I[:i]:
            index=gcd(index,f[0]*g[1]-f[1]*g[0])
    return index


def consecutive_C_conductor():
    count=0
    unit_count=0
    samples=[]
    for z in tuple(range(2,80))+(704,77032):
        H=history(z,60)
        for T in (0,3,7):
            for S in (4,7,10,14):
                branches=''.join('E' if H[T+t][0]%2==0 else 'C' for t in range(S+1))
                base=branches.find('CC')
                if base<0:
                    continue
                yb,ab,_=H[T+base]
                defects=[]
                for t in range(S+1):
                    val=(2**(t+1)*ab*(H[T+t+1][0]-H[T+t][0])
                         +2**base*(yb-1)*H[T+t+1][1])
                    defects.append(val)
                G=0
                for val in defects:
                    G=gcd(G,val)
                conductor=strip6(G)
                independent=strip6(matrix_image_index(H,T,S))
                need(conductor==independent,'exact consecutive-C conductor versus saturated image')
                if not conductor:
                    continue
                # Complete branch runs only; do not treat boundary truncations as runs.
                runs=[]
                start=0
                for t in range(1,len(branches)+1):
                    if t==len(branches) or branches[t]!=branches[start]:
                        if start>0 and t<len(branches):
                            runs.append((branches[start],t-start))
                        start=t
                ge=gc=0
                for typ,length in runs:
                    if typ=='E':
                        ge=gcd(ge,length)
                        need((3**length-2**length)%conductor==0,'complete E-run order constraint')
                    else:
                        gc=gcd(gc,length)
                        need((2**length-1)%conductor==0,'complete C-run order constraint')
                if ge and gc:
                    bound=gcd(3**ge-2**ge,2**gc-1)
                    need(bound%conductor==0,'whole-run gcd conductor bound')
                if 'ECE' in branches:
                    need(conductor==1,'CC plus a complete singleton C kills all outside-six conductor')
                    unit_count+=1
                if len(samples)<12 and (conductor>1 or len(samples)<3):
                    samples.append(dict(z=z,T=T,S=S,word=branches,conductor=conductor,
                                        complete_E_gcd=ge,complete_C_gcd=gc))
                count+=1
    return dict(exact_formula_cases=count,CC_plus_ECE_unit_cases=unit_count,samples=samples)


def conductor_controls():
    count=0
    for p,beta,seeds in ((3,-1,(7,11,15,23,31,43)),(5,1,(4,22,52,82,112))):
        for z in seeds:
            H=history(z,40,p,beta)
            if p==5:
                need(all(y%3==1 for y,_,_ in H),'quinary source lattice')
            for T in (0,2,5):
                for S in (5,8,12):
                    word=''.join('E' if H[T+t][0]%2==0 else 'C' for t in range(S+1))
                    base=word.find('CC')
                    if base<0:
                        continue
                    yb,ab,_=H[T+base]
                    G=0
                    for t in range(S+1):
                        r=(2**(t+1)*ab*(H[T+t+1][0]-H[T+t][0])
                           +2**base*(yb-beta)*H[T+t+1][1])
                        G=gcd(G,r)
                    need(strip_at(G,(2,p))==strip_at(matrix_image_index(H,T,S),(2,p)),
                         'signed/quinary exact residual formula')
                    count+=1
    return count


def singleton_C_conductor():
    count=0
    samples=[]
    for z in tuple(range(2,80))+(704,77032):
        H=history(z,60)
        for T in (0,3,7):
            for S in (4,7,10,14):
                word=''.join('E' if H[T+t][0]%2==0 else 'C' for t in range(S+1))
                if 'ECE' not in word:
                    continue
                G=0
                for t,c in enumerate(word):
                    if c=='C':
                        G=gcd(G,2*H[T+t][0]-1)
                conductor=strip6(G)
                need(conductor==strip6(matrix_image_index(H,T,S)),
                     'exact singleton-C conductor versus saturated image')
                if 'CC' in word:
                    need(conductor==1,'two exact formulas agree at overlapping patterns')
                runs=[]
                start=0
                for t in range(1,len(word)+1):
                    if t==len(word) or word[t]!=word[start]:
                        if start>0 and t<len(word) and word[start]=='E':
                            runs.append(t-start)
                        start=t
                ge=0
                for r in runs:
                    ge=gcd(ge,r+1)
                    need((3**(r+1)-2**(r+1))%conductor==0,
                         'singleton-C complete E-run shifted order constraint')
                if ge:
                    need((3**ge-2**ge)%conductor==0,'shifted run-gcd constraint')
                if conductor>1 and len(samples)<10:
                    samples.append(dict(z=z,T=T,S=S,word=word,conductor=conductor))
                count+=1
    return dict(exact_formula_cases=count,samples=samples)


def shallow_singleton_return():
    count=0
    records=[]
    for z in (28,704,77032,63728128):
        H=history(z,2500)
        end=next(t for t,row in enumerate(H) if row[0]==2)
        need(H[end+1][0]==3 and H[end+2][0]==2,'future cycle certificate')
        depths=[v2(row[0]) for row in H[:end+3]]
        suffix=-10**9
        pds=set()
        for T in range(end+2,-1,-1):
            score=3*depths[T]-2*T
            suffix=max(suffix,score)
            if suffix==score:
                pds.add(T)
        for T in sorted(pds):
            if T>=end or not 1<=depths[T]<=4:
                continue
            e=depths[T]
            C=T+e
            if H[C+1][0]%2:
                continue
            r=v2(H[C+1][0])
            need(3*r<=5*e+2,'actual full-future pd bound at the next E run')
            S=e+1+r
            word=''.join('E' if H[T+t][0]%2==0 else 'C' for t in range(S+1))
            need('ECE' in word,'conductor pivot lies in the charged support')
            G=0
            for t,c in enumerate(word):
                if c=='C':
                    G=gcd(G,2*H[T+t][0]-1)
            conductor=strip6(G)
            need((3**(r+1)-2**(r+1))%conductor==0,'bounded shallow-return conductor')
            u=H[C][0]
            need(conductor==gcd(2*u-1,3**(r+1)-2**(r+1)),
                 'exact two-exit conductor')
            index=matrix_image_index(H,T,S)
            need(index==H[T+1][1]*conductor,
                 'complete normalized index, including binary and ternary parts')
            need(S<=e+1+(5*e+2)//3,'explicit bounded span')
            count+=1
            if len(records)<12:
                records.append(dict(z=z,T=T,e=e,next_E_run=r,S=S,conductor=conductor))
    return dict(actual_global_pd_cases=count,samples=records)


def conductor_chains():
    out=[]
    for z,T in ((28,6),(28,5),(704,24),(63728128,233)):
        H=history(z,T+100)
        for n in (1,2,3):
            rows=[]
            old=None
            for S in range(n+1,21):
                rho=[2**(S-t) for t in range(S+1)]
                C=[[H[T+t+j][0] for t in range(S+1)] for j in range(n)]
                K=ad.saturated(C,S+1)
                R=[(rho[t]*H[T+t+n][1],H[T+t+n][0]) for t in range(S+1)]
                I=[ad.ker.mix(k,R) for k in K]
                index=0
                for i,f in enumerate(I):
                    for g in I[:i]:
                        index=gcd(index,f[0]*g[1]-f[1]*g[0])
                if not index:
                    rows.append([S,0])
                    continue
                odd=index//(index&-index)
                anchor=H[T+n][1]
                need(odd % anchor == 0,'unrestricted leading prefix divides index')
                relative=odd//anchor
                if old is not None:
                    need(old % relative == 0,'odd relative conductor decreases by divisibility')
                old=relative
                rows.append([S,relative])
            out.append(dict(z=z,T=T,n=n,rows=rows))
    return out


def finite_realizer(word,q):
    # End integrality fixes the entire prefix parity cylinder.
    a,b=1,0
    for t,c in enumerate(word):
        if c=='E':
            a,b=3*a,3*b
        else:
            b+=2**t
    modulus=2**len(word)
    residue=(-b*pow(a,-1,modulus))%modulus
    target=3*pow(4,-1,q)%q
    lift=(target-residue)*pow(modulus,-1,q)%q
    z=residue+modulus*lift
    if z < 2:
        z+=modulus*q
    H=history(z,len(word)+1)
    need(all((H[t][0]%2==0)==(c=='E') for t,c in enumerate(word)),
         'actual one-source finite parity realization')
    need(z%q==target,'independent odd modulus retained')
    return z,H


def modular_shadows():
    out=[]
    need(3**64>2**100,'all superblocks have positive multiplier drift')
    for r in (1,2,3):
        q=5**r
        h=5**(r-1)
        e=16*h
        short='E'*e+'C'*(4*h)
        long='E'*e+'C'*(24*h)
        word=short*3+long
        z,H=finite_realizer(word,q)
        d=(-pow(4,-1,q))%q
        for t in range(len(word)):
            alpha_next=H[t+1][1]*pow(2,-t-1,q)%q
            need((H[t+1][0]-H[t][0]+d*alpha_next)%q==0,
                 'modular first-difference identity')
            need((H[t+1][1]*(z+d)+H[t+1][2]-2*(H[t][1]*z+H[t][2]))%q==0,
                 'original-prefix transported evaluation identity')
        # Three actual positions: E start, C start, next E start.
        # Their two elementary evaluated-root rows retain an index divisible by q.
        positions=[0,e,e+4*h]
        S=positions[-1]
        images=[]
        prices=[]
        for t in positions[1:]:
            g=gcd(H[0][0],H[t][0])
            v0,vt=H[t][0]//g,-H[0][0]//g
            w0,wt=2**S*v0,2**(S-t)*vt
            f=tuple(w0*H[1][i]+wt*H[t+1][i] for i in (1,2))
            need(w0*H[0][0]+wt*2**t*H[t][0]==0,'original evaluated root')
            need((f[0]*(z+d)+f[1])%q==0,'extra image congruence')
            images.append(f)
            prices.append(abs(w0)+abs(wt))
        det=images[0][0]*images[1][1]-images[0][1]*images[1][0]
        need(det != 0 and det%q==0,'nonzero two-dimensional image with persistent q factor')
        # Formal periodic superblocks, or an aperiodic 3/4-short-block sequence,
        # have exact depth 1 just before each long C run. After that time,
        # the next E run starts 24h+1 steps later; all E runs have length 16h.
        need(3*e-2*(24*h+1)<=3,'whole-future depth-one pd bound')
        out.append(dict(q=q,run_scale=h,E_run=e,short_C=4*h,long_C=24*h,
                        realized_steps=len(word),positive_seed_bits=z.bit_length(),
                        seed_mod_q=z%q,shift_d=d,image_det_bits=abs(det).bit_length(),
                        displayed_price_bits=[p.bit_length() for p in prices],
                        formal_pd_depth=1,
                        scope='finite ordinary source; global H2 and drift concern the formal continuation'))
    return out


def main():
    (Path(__file__).resolve().parent.parent / 'output').mkdir(exist_ok=True)
    result=dict(conductor_chains=conductor_chains(),modular_shadows=modular_shadows(),
                consecutive_C_conductor=consecutive_C_conductor(),
                conductor_controls=conductor_controls(),
                singleton_C_conductor=singleton_C_conductor(),
                shallow_singleton_return=shallow_singleton_return())
    (HERE.parent / 'output' / 'conductor_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    for row in result['conductor_chains']:
        print(json.dumps(row))
    print(json.dumps(result['modular_shadows'],indent=2))
    print(json.dumps(result['consecutive_C_conductor'],indent=2))
    print('signed_quinary_conductor_controls',result['conductor_controls'])
    print(json.dumps(result['singleton_C_conductor'],indent=2))
    print(json.dumps(result['shallow_singleton_return'],indent=2))


if __name__=='__main__':
    main()
