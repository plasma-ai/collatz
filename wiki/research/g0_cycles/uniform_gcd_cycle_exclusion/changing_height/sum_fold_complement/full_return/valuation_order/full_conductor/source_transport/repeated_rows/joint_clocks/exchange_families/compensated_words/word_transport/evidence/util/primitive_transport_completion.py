"""Repeat the global construction from an already primitive sum source.

The source is reconstructed, not accepted from a cached search output.
This is a changed-forcing operation test, never a forcing-one conclusion.
"""
from fractions import Fraction as F
from math import gcd
import json
from global_block_probe import (HERE,OWNER,full_target,need,numerator,period,
                               rational_source,signed_num)
from coupled_word_transport import transport
from dense_transport_completion import GEN_A,GEN_B,NEG_A,NEG_B,make,signed_dp
from transport_search import pairs as collision_pairs


def run(base_index=0):
    item=next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
              if x['name']=='active_sum_and_difference')
    H,f=item['H'],item['forcing']
    order=[]
    for j in range(24):order+=['G']+['N']*(3 if j%3==0 else 4)
    olda,oldb=make(order)
    number,oldflags=signed_dp(olda+oldb,H,5,21)
    old=full_target(H,olda,oldb,{j for j in oldflags if j<326},
                   {j-326 for j in oldflags if j>=326},f)
    need(old is not None and period(olda+oldb)==652 and old['minimum']>f,
         'primitive, nontrivial, fully ordinary original source')
    X,Y,B=1 << 517,3**326,1 << H
    qm=(X-Y)//gcd(X-Y,f*(B+1)); qM=(X*X+Y*Y)//gcd(X*X+Y*Y,f*(B-1))
    need((qm,qM)==(7,5),'actual source residuals')
    bases=collision_pairs(10,16,2,True)
    basea=bases[base_index]['left']
    baseb=bases[base_index]['right']
    need(numerator(baseb)-numerator(basea)==2*((1 << 16)+3**10),
         'new near-critical base has exact plus collision')
    order=[]
    for j in range(27):order+=['G']+['N']*(2 if j in [0,7,14,21] else 3)
    need(order.count('G')==27 and order.count('N')==77,'matching complete clocks')
    counts=dict(orders=0,unsigned=0,signed=0,lower=0,all_above_forcing=0)
    best=None; records=[]
    for cut in range(len(order)):
        shifted=order[cut:]+order[:cut]
        a,b=basea[:],baseb[:]
        for name in shifted:
            a,b=transport(a,b,GEN_A if name=='G' else NEG_A,
                          GEN_B if name=='G' else NEG_B,2)
        need(len(a)==len(b)==326 and sum(a)==sum(b)==517,'source clocks unchanged')
        counts['orders']+=1
        if (numerator(a)+numerator(b))%qm:continue
        counts['unsigned']+=1
        number,flags=signed_dp(a+b,H,qM,21)
        if not number:continue
        counts['signed']+=1
        target=full_target(H,a,b,{j for j in flags if j<326},
                           {j-326 for j in flags if j>=326},f)
        need(target is not None,'complete target ordinary at original forcing')
        _,sums,_=rational_source(H,a+b,set(flags),f=f)
        lower=(target['period'],target['maximum'])<(old['period'],old['maximum'])
        counts['lower']+=lower; counts['all_above_forcing']+=target['minimum']>f
        delta=F(sums[0],B+1).denominator
        d=F(signed_num(a+b,set(flags)),X*X+Y*Y).denominator
        record=dict(cut=cut,solutions=number,primitive_sum_period=period(a+b),
            original_period=target['period'],lower=lower,sum_denominator=delta,
            max_floor=target['maximum']//f,min_floor=target['minimum']//f,
            maxS_floor=int(max(sums)//f),actual_d_bits=d.bit_length())
        records.append(record)
        if lower and (best is None or target['maximum']<best['maximum']):
            best=dict(cut=cut,left=a,right=b,flags=flags,order=shifted,
                maximum=target['maximum'],minimum=target['minimum'],
                original_period=target['period'],primitive_sum_period=period(a+b),
                sum_denominator=delta,actual_d=d,
                maxS=int(max(sums)),max_floor=record['max_floor'],min_floor=record['min_floor'],
                solutions=number)
    diagnostic=dict(base_index=base_index,basea=basea,baseb=baseb,counts=counts,
                    old_maximum=old['maximum'],records=records,best=best)
    (HERE/f'primitive_transport_base_{base_index}.json').write_text(json.dumps(diagnostic,indent=2)+'\n')
    print(json.dumps(dict(base_index=base_index,counts=counts),indent=2),flush=True)
    if best is None:
        return False
    need(best['original_period']==old['period']==1304,
         'explicit primitive-sum rank decrease')
    need(best['primitive_sum_period']==652 and best['sum_denominator']==17,
         'new sum remains primitive and nonfolding')
    need(best['minimum']>f and best['maxS']<old['maximum'],
         'strict positive normalized floor and sum-only maximum certificate')
    out=dict(H=H,forcing=f,base_index=base_index,base_left=basea,base_right=baseb,
        source_left=olda,source_right=oldb,source_flags=oldflags,
        source_maximum=old['maximum'],source_max_floor=old['maximum']//f,
        source_minimum=old['minimum'],source_min_floor=old['minimum']//f,
        counts=counts,best=best,records=records)
    (HERE/'primitive_transport_completion.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(counts=counts,old_max_floor=old['maximum']//f,
         best={k:v for k,v in best.items() if k not in
              ['left','right','order','maximum','minimum','actual_d','maxS']}),indent=2))
    return True


if __name__=='__main__':
    for base_index in range(len(collision_pairs(10,16,2,True))):
        if run(base_index):break
