"""Exact downward depth-word rewrites, with complete coset and row checks.

One- and two-coordinate lowerings are exhausted on the five retained sources.
The 94-state source has only nineteen coefficients above one; all 2**19
coordinatewise lower vectors are tested (even the inadmissible word vectors).
This is a first test of a source-conditioned descent, not uniform coverage.
"""
from arithmetic import OUTPUT
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parent
from arithmetic import field, gamma, controls, require
from pattern_carries import pair
from arithmetic import CORE_ASSETS as ASSETS


def bezout(a,b):
    if b == 0:
        return 1,0
    x,y=bezout(b,a%b)
    return y,x-(a//b)*y


def word_from_depth(nus,A):
    K=len(nus)
    es=[K*nus[(-A*j)%K]+(-A*j)%K for j in range(K)]
    require(es[0]==0, 'fixed minimum depth chart')
    word=tuple((es[(j+1)%K]-es[j]+A)//K for j in range(K))
    return word if min(word)>=1 else None


def data_and_options(word,mu,c):
    data=field(word,mu,c,2)
    K,A,D=data['n'],sum(word),data['D']
    nus=[(x//c).bit_length()-1 for x in data['f']]
    require(all(x//c==2**v for x,v in zip(data['f'],nus)), 'actual binary depth powers')
    u,v=bezout(K,A)
    M=D//gcd(D,c)
    r=(pow(2,u,M)*pow(mu,v,M))%M if M>1 else 0
    if M>1:
        require(pow(r,K,M)==2%M and pow(r,A,M)==mu%M, 'complete closing residue')
    options=[]
    for i,nu in enumerate(nus):
        for lower in range(nu):
            delta=2**nu-2**lower
            options.append((i,lower,(delta*pow(r,i,M))%M if M>1 else 0))
    return data,nus,options,M


def witness(data,nus,changes,mu,c):
    after=nus[:]
    for i,lower in changes:
        after[i]=lower
    word=word_from_depth(after,sum(data['word']))
    if word is None:
        return None
    other=field(word,mu,c,2)
    rec=pair(data,other)
    require(all(a>=b for a,b in zip(nus,after)) and nus!=after, 'strict coordinatewise descent')
    rec['changes']=changes
    rec['mass_before']=str(Fraction(sum(data['theta_numerator']),data['D']))
    rec['mass_after']=str(Fraction(sum(other['theta_numerator']),other['D']))
    # Actual odd labels are theta coefficients divided by their depth powers.
    xs=[Fraction(t,data['D']*2**nu) for t,nu in zip(data['theta_numerator'],nus)]
    ys=[Fraction(t,other['D']*2**nu) for t,nu in zip(other['theta_numerator'],after)]
    rec['minimum_before']=str(min(xs));rec['minimum_after']=str(min(ys))
    if min(xs)>0:
        require(all(x>0 for x in rec['Q']), 'positive Green inverse gives coefficient descent')
    return rec


def sparse(word,mu,c):
    data,nus,opts,M=data_and_options(word,mu,c)
    output=dict(word=data['word'],mu=mu,c=c,D=data['D'],modulus=M,
                options=len(opts),single_congruences=0,pair_congruences=0,
                admissible_singles=0,admissible_pairs=0,witnesses=[])
    for i,low,residue in opts:
        if residue==0:
            output['single_congruences']+=1
            rec=witness(data,nus,[(i,low)],mu,c)
            if rec is not None:
                output['admissible_singles']+=1
                if len(output['witnesses'])<4:output['witnesses'].append(rec)
    buckets=defaultdict(list)
    for pos,(i,low,residue) in enumerate(opts):
        for j,low2 in buckets[(-residue)%M]:
            if i==j:continue
            output['pair_congruences']+=1
            rec=witness(data,nus,[(i,low),(j,low2)],mu,c)
            if rec is not None:
                output['admissible_pairs']+=1
                if len(output['witnesses'])<4:output['witnesses'].append(rec)
        buckets[residue].append((i,low))
    return output


def full_binary(word,mu,c):
    data,nus,opts,M=data_and_options(word,mu,c)
    require(max(nus)==1, 'complete binary downward box')
    index=[i for i,nu in enumerate(nus) if nu]
    require(len(index)==len(opts), 'one lowering per nonzero depth')
    weights=[r for i,lower,r in opts]
    residue=0;previous=0; hits=[]
    for number in range(1,2**len(index)):
        current=number^(number>>1)
        bit=(current^previous).bit_length()-1
        residue=(residue+(weights[bit] if current&(1<<bit) else -weights[bit]))%M
        if residue==0:
            changes=[(index[i],0) for i in range(len(index)) if current&(1<<i)]
            rec=witness(data,nus,changes,mu,c)
            hits.append(dict(mask=current,admissible=rec is not None,witness=rec))
        previous=current
    return dict(n=len(nus),eligible=len(index),checked=2**len(index)-1,hits=hits)


def main():
    out=dict(sources=[],controls=[])
    selections=json.loads((ASSETS/'selected_jets.json').read_text())
    for s in selections:
        row=next(r for r in s['fields'] if r['p']==2)
        rec=sparse(row['word'],3,1);rec['name']=s['name']
        if s['name']=='bounded range 94':
            rec['complete_downward_box']=full_binary(row['word'],3,1)
        out['sources'].append(rec)
        print(s['name'],'options',rec['options'],'single',rec['admissible_singles'],
              'pair',rec['admissible_pairs'],'fullhits',
              len(rec.get('complete_downward_box',{}).get('hits',[])),flush=True)
    for name,w,mu,c in controls():
        if gcd(len(w),sum(w))!=1:continue
        rec=sparse(w,mu,c);rec['name']=name;out['controls'].append(rec)
        print('CONTROL',name,rec['admissible_singles'],rec['admissible_pairs'],flush=True)
    (OUTPUT/'downward_words.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
