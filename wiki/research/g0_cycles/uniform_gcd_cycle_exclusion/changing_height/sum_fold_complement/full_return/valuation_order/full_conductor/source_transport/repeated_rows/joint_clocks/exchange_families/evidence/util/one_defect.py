"""Exact one-nonunit-letter denominator bound and its Q-conditioned repair.

The H49 test is a targeted symbolic cylinder decision, not a seed-orbit
census. It covers every position, exceptional letter and appended ones tail
in the stated class for that one height/denominator.
"""
from paths import ASSETS, write_result
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from first_tests import need, v2, normal_numerator, JC, rotated_build
from denominator_cut import cut, order2
from joint_square_clock import inspect


def reference_checks():
    count=0
    for J in range(1,65):
        for delta in range(1,33):
            p=3**J+((1 << delta)-1)*(1 << J)
            pp,qq=(1 << (delta+1))+1,3
            for _ in range(J-1):
                pp,qq=2*pp+qq,3*qq
            need((pp,qq)==(p,3**J),'arbitrary-letter reference')
            for k in (0,1,5):
                m=J+k+1
                R=3**(k+1)*p-(1 << (m+delta))
                rr,A=normal_numerator([1]*(J-1)+[delta+1]+[1]*k+[7])
                need(rr==R and A==m+delta+6,'prefix numerator with arbitrary one defect')
                count+=1
    # Rational logarithm certificates used in the uniform denominator cut.
    need(3**5 < 2**8 and 3**12 > 2**19, 'binary logarithm bounds')
    need(6**95 > 2**24*5**95, 'lambda*log2(6/5)>2/5')
    return count


def classify_word(word):
    defects=[i for i,a in enumerate(word[:-1]) if a != 1]
    if len(defects)!=1:return None
    J=defects[0]+1
    return J,word[J-1]-1,len(word)-J-1


def actual_path_checks():
    fixtures=json.loads((JC/'assets/sources.json').read_text())
    checked=0
    high=0
    sample=[]
    for row in fixtures:
        H,gamma,rev=row['H'],row['gamma'],set(row['rev'])
        beta=gamma*2;t=len(beta);B=1 << H;c=B-1
        phases,_=rotated_build(H,beta,rev)
        W=[l-B*s for l,s in phases]
        d=(W[0]/c).denominator
        need(all((w*d/c).denominator==1 for w in W),'actual reduced numerators')
        V=[int(w*d/c) for w in W]
        for i in range(t):
            if i in rev or not 0<3*V[i]<d:continue
            word=[];j=i
            while True:
                word.append(beta[j])
                if j in rev:break
                j=(j+1)%t
            info=classify_word(word)
            if info is None:continue
            J,delta,k=info
            m=len(word);ell=word[-1]
            if ell < 2:continue
            p=3**J+((1 << delta)-1)*(1 << J);q=3**J
            v=V[i];s=V[(j+1)%t]
            need(v2(d-v)==J,'exact first-defect clock')
            need(v2(d*p-q*v)==m+delta,'exact terminal clock')
            # The power form follows from ell-1 < lambda*log2(d*p/2^(J+delta)).
            need((d*p)**8 > 1 << (8*(J+delta)+5*(ell-1)),'integer one-defect necessary bound')
            need(d**64 > 1 << (25*(ell-1)+10),'coarser denominator-only bound')
            checked+=1
            high+=ell>=2*H+2
            if len(sample)<5:sample.append(dict(H=H,d=d,seed=v,word=word,output=s))
    return dict(complete_source_path_checks=checked,doubled_terminal_paths=high,samples=sample)


def changed_map_controls():
    cycles=[(3,-1,5,[1,2]),(3,-1,17,[1,1,1,2,1,1,4]),
            (3,1,-1,[1]),(3,1,-5,[1,2]),(3,1,-17,[1,1,1,2,1,1,4]),
            (5,1,13,[1,1,5]),(5,1,17,[1,3,3])]
    for p,f,start,word in cycles:
        x=start
        for a in word:
            n=p*x+f
            need(v2(n)==a,'literal changed-map exponent')
            x=n >> a
        need(x==start,'literal control cycle')
    need((3*213+1)//128==5 and v2(3*213+1)==7
         and (3*35+1)//2==53 and v2(3*35+1)==1,'ordinary local control')
    reference_cases=0
    for p in (3,5):
        for J in range(1,13):
            for delta in range(1,9):
                num=p**J+((1 << delta)-1)*(1 << J)
                expected=F(num,(p-2)*p**J)
                got=F(1,p-2)
                for a in ([1]*(J-1)+[delta+1])[::-1]:
                    got=((1 << a)*got+1)/p
                need(got==expected,'natural changed-multiplier backwards reference')
                reference_cases+=1
    # A deterministic upgrade of 3d/4^ell to an event-count upper bound
    # is false. This says nothing against an explicitly heuristic model.
    d=19;y=1;path=[y];letters=[]
    for _ in range(7):
        q=3*y+d;a=v2(q);y=q >> a;path.append(y);letters.append(a)
    need(path==[1,11,13,29,53,89,143,7] and letters[-1]==6
         and 3*y>=d and F(3*d,4**6)<1,'eligible d19 event below heuristic expectation one')
    return dict(literal_cycles=7,local_transition=True,changed_reference_cases=reference_cases,
                d19=dict(crossing_seed=1,first_crossing_valuation=4,
                         magnitude_path=path,letters=letters,eligible_valuation=6,
                         heuristic_count=str(F(3*d,4**6))))


def h49_clocks():
    H=49;d=4432676798593;delta_sum=43;B=1 << H
    qi=inspect(d)
    need(qi['joint_admissible'] and qi['factors']=={d:1},'exact prime and joint-clock test')
    need(order2(d)==H and (B-1)//d==127 and (B-1)%d==0,'actual height divisor')
    need(not cut(d,H),'Q does not imply the small-denominator cut')
    n0=qi['witness']['n']
    # Odd scaling retains the root of -1 and permits every scalar length
    # bound to be met. Keep b=0 modulo both binary orders 49 and 14.
    scale=1
    while n0*scale < 1000*B:scale+=2
    n=n0*scale
    b=98*((8*n+5*98-1)//(5*98))
    s=2*B+1
    need(5*b>=8*n and b<2*n,'positive near-critical sum slope by 3^5<2^8')
    need(b >= n+H*s,'room for s differing high letters')
    need(pow(3,2*n,d)==d-1 and pow(2,b,d)==1,'joint half root')
    need(pow(3,n,delta_sum)==pow(2,b,delta_sum)==1,'nontrivial sum clock')
    need(lcm(order2(d),order2(delta_sum))==2*H,'full joint height order')
    # r=s has s>2^H; the exact sharper two-row count inequality follows
    # from 5s/4 > 2B and log2(2B)>H+2/5.
    need(5*s>8*B,'two-row count lower bound has room')
    return dict(H=H,d=d,g=127,order=H,Q=qi['witness'],sum_divisor=delta_sum,
                joint_order=2*H,scale=scale,n=n,b=b,differing_columns=s,
                standing='Arithmetic clocks and scalar room only; no word numerators, ordinary rows or source.')


def fixed_denominator_certificate(H,d):
    need(H>=2 and d<(1 << H) and (1 << H)%d==1,'fixed height divisor')
    candidates=[]
    pairs=cuts=cylinders=0
    max_delta=max_m=0
    for J in range(1,d.bit_length()):
        delta_max=(3**J).bit_length()-1-J
        for delta in range(1,delta_max+1):
            pairs+=1
            p=3**J+((1 << delta)-1)*(1 << J)
            if (d*p)**8 <= 1 << (8*(J+delta)+5*(2*H+1)):
                cuts+=1
                continue
            max_delta=max(max_delta,delta)
            mmax=(d*p).bit_length()-1-delta
            for m in range(J+1,mmax+1):
                max_m=max(max_m,m)
                P=m+delta-1
                R=3**(m-J)*p-(1 << (m+delta))
                mod=1 << (P+2*H+2)
                v=(d*R*pow(3**m,-1,mod))%mod
                cylinders+=1
                if not 0<3*v<d:continue
                word=[1]*(J-1)+[delta+1]+[1]*(m-J-1)
                z=v
                for ell in word:
                    val=3*z-d
                    need(v2(val)==ell,'candidate exact prefix')
                    z=val >> ell
                last=3*z-d
                ell=v2(last)
                need(last<0 and ell>=2*H+2,'actual doubled event')
                candidates.append(dict(J=J,delta=delta,m=m,seed=v,ell=ell,output=(-last)>>ell))
    need(not candidates,'no one-defect doubled events in the targeted source denominator')
    return dict(H=H,d=d,position_limit=d.bit_length()-1,core_pairs=pairs,
                core_pairs_cut_by_size=cuts,cylinders=cylinders,
                max_surviving_delta=max_delta,max_m=max_m,events=candidates,
                coverage='all single nonunit normal letters, their positions and arbitrary appended ones')


def main():
    out=dict(reference_cases=reference_checks(),source_checks=actual_path_checks(),
             arithmetic_obstruction=h49_clocks(),
             targeted_certificate=fixed_denominator_certificate(49,4432676798593),
             controls=changed_map_controls())
    write_result('one_defect.json', out)
    print(json.dumps(out,indent=2))

    return out


if __name__=='__main__':main()
