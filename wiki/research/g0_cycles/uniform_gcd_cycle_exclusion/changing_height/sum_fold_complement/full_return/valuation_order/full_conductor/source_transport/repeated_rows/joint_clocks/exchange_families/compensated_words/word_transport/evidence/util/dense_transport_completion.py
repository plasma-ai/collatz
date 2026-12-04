"""Coupled entire-block compensation at the original 326-letter forcing.

Explicit word-pair identities supply the formerly absent plus-conductor
condition.  Remaining conductor tests and every ordinary phase are exact.
"""
from fractions import Fraction as F
from math import gcd
import json

from global_block_probe import (HERE, OWNER, full_target, initial_pair,
    need, numerator, ordinary_source, period, rational_source, signed_num)
from coupled_word_transport import transport


BASE_A=[1,1,5,2,1,3]
BASE_B=[6,2,1,1,1,2]
GEN_A=[1,1,1,1,5,1]
GEN_B=[2,2,1,1,2,2]
NEG_A=[2,1]
NEG_B=[1,2]


def make(order):
    a,b=BASE_A[:],BASE_B[:]
    for name in order:
        x,y=(GEN_A,GEN_B) if name=='G' else (NEG_A,NEG_B)
        a,b=transport(a,b,x,y,2)
    need(len(a)==len(b)==326 and sum(a)==sum(b)==517,'full original clocks')
    return a,b


def signed_dp(word,H,q,reversals):
    # (count,residue) -> (number of paths, one exact flag witness).
    states={(0,0):(1,())}; prefix=0
    for j,a in enumerate(word):
        nxt={}
        for (count,residue),(number,flags) in states.items():
            z=(3*residue-pow(2,prefix,q))%q
            choices=[(count,z,flags)]
            if a>H and count<reversals:
                choices.append((count+1,-z%q,flags+(j,)))
            for c,r,w in choices:
                if (c,r) in nxt:
                    old,_=nxt[c,r]
                    nxt[c,r]=(old+number,nxt[c,r][1])
                else:
                    nxt[c,r]=(number,w)
        states=nxt; prefix+=a
    return states.get((reversals,0),(0,()))


def distributed_flags():
    item=next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
              if x['name']=='active_sum_and_difference')
    H,gamma,oldflags,f=item['H'],item['gamma'],set(item['flags']),item['forcing']
    old=ordinary_source(H,gamma,oldflags,f)
    order=[]
    for j in range(24):order+=['G']+['N']*(3 if j%3==0 else 4)
    a,b=make(order); word=a+b
    X,Y,B=1 << 517,3**326,1 << H
    qm=(X-Y)//gcd(X-Y,f*(B+1))
    qp=(X+Y)//gcd(X+Y,f*(B+1))
    qM=(X*X+Y*Y)//gcd(X*X+Y*Y,f*(B-1))
    need((qm,qp,qM)==(7,X+Y,5),'unchanged complete conductors')
    need((numerator(a)+numerator(b))%qm==0,'complete sum condition')
    results=[]
    for count in [1,17,19,21,23,25]:
        number,flags=signed_dp(word,H,qM,count)
        need(number>0,'distributed ordinary signed completion exists')
        flags=set(flags)
        need(len(flags)==count and count%2 and signed_num(word,flags)%qM==0,
             'DP witness independently recomposed')
        target=full_target(H,a,b,{j for j in flags if j<326},
                           {j-326 for j in flags if j>=326},f)
        need(target is not None,'every actual ordinary inverse phase')
        pairs,sums,diffs=rational_source(H,word,flags,f=f)
        need(max(sums)<old['maximum'],'sum-only maximum bound covers every twist')
        need(target['period']==1304 and target['maximum']<old['maximum'],
             'original primitive rank decreases')
        need(target['minimum']>f,'every reconstructed rational forcing-one phase exceeds one')
        d=F(signed_num(word,flags),X*X+Y*Y).denominator
        results.append(dict(reversals=count,solutions=number,flags=sorted(flags),
            period=target['period'],maximum=target['maximum'],minimum=target['minimum'],
            max_floor=target['maximum']//f,min_floor=target['minimum']//f,
            maxS_floor=int(max(sums)//f),sum_denominator=F(sums[0],B+1).denominator,
            actual_d=d,actual_d_bits=d.bit_length(),height_divides=(B-1)%d==0))
    out=dict(H=H,source_name='active_sum_and_difference',forcing=f,
         generator_order=order,left=a,right=b,results=results,
         source_period=old['period'],source_maximum=old['maximum'],
         coarse_guards=[gcd((X*X-Y*Y),B+1),gcd(X*X+Y*Y,B-1)],
         forcing_one_residual_bits=[((X-Y)//gcd(X-Y,B+1)).bit_length(),
                                    ((X*X+Y*Y)//gcd(X*X+Y*Y,B-1)).bit_length()])
    (HERE/'dense_distributed_flags.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({**{k:v for k,v in out.items() if k not in
        ['forcing','generator_order','left','right','source_maximum','results']},
        'results':[{k:v for k,v in r.items() if k not in ['maximum','minimum','actual_d']}
                    for r in results]},indent=2))


def run():
    item=next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
              if x['name']=='active_sum_and_difference')
    H,gamma,oldflags,f=item['H'],item['gamma'],set(item['flags']),item['forcing']
    old=ordinary_source(H,gamma,oldflags,f)
    X,Y,B=1 << 517,3**326,1 << H
    qm=(X-Y)//gcd(X-Y,f*(B+1))
    qp=(X+Y)//gcd(X+Y,f*(B+1))
    qM=(X*X+Y*Y)//gcd(X*X+Y*Y,f*(B-1))
    need((qm,qM)==(7,5) and qp==X+Y,'both actual residuals and uncancelled plus factor')
    order=[]
    for j in range(24):
        order+=['G']+['N']*(3 if j%3==0 else 4)
    need(order.count('G')==24 and order.count('N')==88,'generator counts')
    records=[]; best=None
    counts=dict(orders=0,unsigned=0,flags=0,joint=0,lower=0,nonfolding=0)
    for cut in range(len(order)):
        shifted=order[cut:]+order[:cut]
        a,b=make(shifted)
        P1,P2=numerator(a),numerator(b)
        counts['orders']+=1
        need(P2-P1==2*(X+Y),'complete plus-conductor identity')
        if (P1+P2)%qm:
            continue
        counts['unsigned']+=1
        # Actual words, with one permissible reversal.  This is a first
        # test, not exhaustive over flag sets or all coupled completions.
        for j,e in enumerate(a+b):
            if e<=H:
                continue
            counts['flags']+=1
            fs1={j} if j<326 else set()
            fs2={j-326} if j>=326 else set()
            K=signed_num(a+b,{j})
            if K%qM:
                continue
            target=full_target(H,a,b,fs1,fs2,f)
            need(target is not None,'all inverse and literal phases at unchanged forcing')
            counts['joint']+=1
            lower=(target['period'],target['maximum'])<(old['period'],old['maximum'])
            counts['lower']+=lower
            delta=F(f*numerator(a+b),X*X-Y*Y).denominator
            counts['nonfolding']+=delta>1
            d=F(K,X*X+Y*Y).denominator
            row=dict(cut=cut,flag=j,rank=[target['period'],target['maximum']],
                maximum_over_f=str(F(target['maximum'],f)),
                minimum_over_f=str(F(target['minimum'],f)),
                lower=lower,sum_denominator=delta,actual_difference_bits=d.bit_length())
            records.append(row)
            if lower and (best is None or row['rank']<best['target_rank']):
                S,W,ell,sigma=initial_pair(H,a+b,{j})
                best=dict(order=shifted,left=a,right=b,flags=[j],forcing=f,
                    source_rank=[old['period'],old['maximum']],target_rank=row['rank'],
                    old_max_over_f=str(F(old['maximum'],f)),
                    target_max_over_f=row['maximum_over_f'],
                    target_min_over_f=row['minimum_over_f'],
                    old_sum_denominator=F(f*numerator(gamma),X-Y).denominator,
                    new_sum_denominator=delta,actual_difference_d=d,
                    actual_height_divides=(B-1)%d==0,
                    left_equals_old=a==gamma,right_equals_old=b==gamma,
                    root_periods=[period(a),period(b),period(a+b)],
                    unsigned_numerators=[P1,P2],signed_numerator=K,
                    residuals=[qm,qp,qM])
    need(best is not None,'coupled full-word first test supplies a rank decrease')
    need(not best['left_equals_old'] and not best['right_equals_old'],
         'both original blocks genuinely change')
    out=dict(counts=counts,best=best,records=records)
    (HERE/'dense_transport_completion.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(counts=counts,best={k:v for k,v in best.items()
          if k not in ['order','left','right','unsigned_numerators','signed_numerator']}),indent=2))


if __name__=='__main__':run()
