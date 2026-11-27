"""Absorb the localized denominator, then certify a positive subunit value.

This is a finite certificate for a specified complete source, not a uniform
supplier. Independent modular replay checks every prescribed target parity.
"""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from adaptive_transport import CHARTS, source_values, two_val
from borrowed_cuts import need, core6, serialize
from coupled_exact import bit_rho, odd_word


def valuation(n,p):
    n=abs(n);v=0
    while n%p==0:
        n//=p;v+=1
    return v


def independent_replay(C,D,h,bits,value):
    M=lcm(h[0].denominator,h[1].denominator)
    need(core6(M)==1,'localized chart')
    A,B=int(M*h[0]),int(M*h[1])
    b,m=valuation(M,2),valuation(M,3)
    t=len(bits);O=sum(bits)
    need(O>=m,'multiplier absorbs every ternary denominator')
    modulus=2**(t+b)
    residue=C*pow(D,-1,modulus)%modulus
    z=A*residue+B
    need(z%(2**b)==0,'source residue cancels initial dyadic denominator')
    z=(z>>b)*pow(3**m,-1,2**t)%(2**t)
    for bit in bits:
        need(z%2==bit,'independent target parity')
        z=(3*z+1)//2 if bit else z//2
    numerator=3**O*(A*C+B*D)+M*D*bit_rho(bits)
    denominator=M*D*2**t
    need(F(numerator,denominator)==value and 0<numerator<denominator,
         'exact strict subunit certificate')
    return dict(A=str(A),B=str(B),M=M,dyadic_order=b,ternary_order=m,
                shortcut_steps=t,odd_steps=O,bits=''.join(map(str,bits)),
                target_value=str(value),strict_numerator=str(numerator),strict_denominator=str(denominator))


def certify(pads,h,budget):
    k,E,C,D,_=source_values(pads)
    y=h[0]*F(C,D)+h[1]
    need(y>0,'positive initial chart')
    clearing=valuation(y.denominator,2)
    h=tuple(v*2**clearing for v in h);y*=2**clearing
    M=lcm(h[0].denominator,h[1].denominator)
    m=valuation(M,3)
    n,d=y.numerator,y.denominator
    bits=[];seen={};odds=0
    for t in range(budget+1):
        if odds>=m and 0<n<d:
            cert=independent_replay(C,D,h,bits,F(n,d))
            return dict(outcome='subunit',initial_chart=serialize(h),initial_dyadic_shift=clearing,**cert)
        if n in seen:
            B=bits[seen[n]:]
            need(B and sum(B)>0,'positive periodic target')
            word=odd_word(B)
            return dict(outcome='strict_cycle' if sum(B)<2*k and any(e!=2 for e in word) else 'non_strict_cycle',
                        initial_chart=serialize(h),initial_dyadic_shift=clearing,
                        transient=seen[n],shortcut_steps=t,odd_steps=odds,
                        target_word=word,cycle_odds=sum(B),cycle_steps=len(B))
        if t==budget:
            return dict(outcome='undecided_at_bound',initial_chart=serialize(h),
                        initial_dyadic_shift=clearing,shortcut_steps=t,odd_steps=odds,
                        current_value=str(F(n,d)))
        seen[n]=t
        b=n&1;bits.append(b);odds+=b
        n=(3*n+d)//2 if b else n//2


def control_absorption():
    rows=[]
    for a,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,5,19),
                  (3,5,23),(3,5,187),(3,59,133),(3,59,217),(3,47,65),(3,1,1),(3,1,27)]:
        for m in (1,2,3):
            z=F(x+c,a**m);O=0;before=0;checked=0
            for _ in range(300):
                if z<=0:
                    break
                if O>=m:
                    need(z.denominator==1,'native multiplier absorption gives an ordinary integer')
                    need(z>=1,'no false native subunit exclusion')
                    checked+=1
                elif z<1:
                    before+=1
                bit=z.numerator&1
                O+=bit
                z=(a*z+c)/2 if bit else z/2
            rows.append(dict(multiplier=a,forcing=c,start=x,power=m,
                             subunit_before_absorption=before,ordinary_steps_after_absorption=checked))
    return rows


def main():
    raw=json.loads((OUT/'adaptive_transport.json').read_text())
    output=dict(controls=control_absorption(),sources=[])
    for s in raw['sources']:
        results=[]
        for rec in s['records']:
            i=rec['phase'];pads=s['padding'][i:]+s['padding'][:i]
            h=CHARTS[rec['chart_name']]
            ans=certify(pads,h,4*s['E'])
            results.append(dict(phase=i,chart_name=rec['chart_name'],**ans))
            print(s['name'],i,rec['chart_name'],ans['outcome'],ans['shortcut_steps'],ans['odd_steps'],flush=True)
        output['sources'].append(dict(name=s['name'],padding=s['padding'],k=s['k'],E=s['E'],results=results))
    # A fixed finite supplier proposal is subjected to fresh complete-source
    # falsification. This is not a claim that the supplier is a theorem.
    evidence=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
    sys.path.insert(0,str(evidence))
    from util.sources import physical,domain
    pads=next(s['padding'] for s in raw['sources'] if s['name']=='coprime_contents_61')
    rng=random.Random(386)
    trials=[];stats=Counter()
    for trial in range(200):
        w=list(pads);rng.shuffle(w)
        row=physical(w)
        if not domain(row):
            stats['outside_source_domain']+=1
            continue
        ans=certify(w,CHARTS['G'],row['e'])
        stats[ans['outcome']]+=1
        trials.append(dict(trial=trial,padding=w,physical_min_floor=int(min(row['nums'])//row['q']),**ans))
        if ans['outcome'] not in ('subunit','strict_cycle'):
            print('one-circuit supplier counterexample',trial,ans['outcome'],flush=True)
            break
        if len(trials)>=50:
            break
    output['one_circuit_first_test']=dict(seed=386,stats=dict(stats),trials=trials,
                                         claim='G at canonical phase zero supplies subunit or strict cycle within E shortcut steps')
    (OUT/'height_certificate.json').write_text(json.dumps(output,indent=2))
    print('fresh one-circuit first test',dict(stats),'complete sources',len(trials),flush=True)


if __name__=='__main__':
    main()
