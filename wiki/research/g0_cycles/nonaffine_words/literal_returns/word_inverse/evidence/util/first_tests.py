"""Exact first tests of block moves, hybrid tails, and adaptive coding.

Finite control outcomes; no universal ordinary selector assertion.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/nonaffine_words/literal_returns/evidence/util'))
from finite_mean_graph import SOURCES, require
from weighted_returns import edge, bounded_return, integer_clear, inverse_check, json_ready
from convolution import literal

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)

def bits(exps):
    return tuple(b for e in exps for b in (1,)+(0,)*(e-1))

def carry(w, m=3):
    c = 0
    for i,b in enumerate(w):
        if b:
            c = m*c+2**i
    return c

def point(w,m=3,d=1):
    return Q(d*carry(w,m),2**len(w)-m**sum(w))

def primitive(w):
    for j in range(1,len(w)+1):
        if len(w)%j == 0 and w[:j]*(len(w)//j) == w:
            return w[:j]
    raise ArithmeticError('primitive word')

def canon(w):
    w=primitive(w)
    return min(w[i:]+w[:i] for i in range(len(w)))

def orbit(w,m=3,d=1):
    w=primitive(w)
    vals=tuple(point(w[i:]+w[:i],m,d) for i in range(len(w)))
    for i,x in enumerate(vals):
        require(x.denominator%2 and x.numerator%2==w[i], 'literal parity')
        require((m*x+d if w[i] else x)/2==vals[(i+1)%len(w)], 'literal shortcut row')
    return vals

def rank(w,m=3,d=1):
    w=primitive(w)
    vals=orbit(w,m,d)
    odd=tuple(x for x,b in zip(vals,w) if b)
    return (len(odd),max(map(abs,odd), default=Q(0))),odd

def moves(w):
    ans=[]
    n=len(w)
    for l in range(n):
        for r in range(l+2,n+1):
            u=w[l:r]
            choices=[]
            if u[-1]==0:
                choices.append((0,)+u[:-1])
            if u[0]==0:
                choices.append(u[1:]+(0,))
            for z in set(choices):
                if z!=u:
                    v=w[:l]+z+w[r:]
                    ans.append((l,r,v,((1<<(r-l))-1)<<l))
    return ans

def block_moves():
    out=[]
    for name,exps,m,d in SOURCES:
        if name=='unit_fixed':
            continue
        source=bits(exps)
        src_rank,src_vals=rank(source,m,d)
        source_canon=canon(source)
        D=2**len(source)-m**sum(source)
        counts=Counter()
        targets={}
        exact_residue=set()
        for rot in range(len(source)):
            w=source[rot:]+source[:rot]
            C=carry(w,m)
            ms=moves(w)
            candidates={}
            for l,r,v,mask in ms:
                candidates.setdefault(v,('single',(l,r)))
            for a,b in combinations(ms,2):
                if a[3]&b[3]:
                    continue
                v=tuple(a[2][j] if (a[3]>>j)&1 else b[2][j] if (b[3]>>j)&1 else w[j] for j in range(len(w)))
                require(carry(v,m)-C==carry(a[2],m)+carry(b[2],m)-2*C, 'disjoint move carry additivity')
                candidates.setdefault(v,('pair',(a[:2],b[:2])))
            for v,how in candidates.items():
                delta=carry(v,m)-C
                counts['anchored_candidates']+=1
                if delta%D==0:
                    exact_residue.add(canon(v))
                if (d*delta)%D:
                    continue
                counts['native_integral_candidates']+=1
                rk,Y=rank(v,m,d)
                require(all(y.denominator==1 for y in Y), 'whole native integer cycle')
                if canon(v)==source_canon:
                    counts['source_rotations']+=1
                    continue
                sign=1 if src_vals[0]>0 else -1
                if not Y or not all(sign*y>0 for y in Y):
                    counts['wrong_sign_or_zero']+=1
                    continue
                if len(Y)<=1 or any(abs(y)==1 for y in Y):
                    counts['trivial']+=1
                    continue
                if rk>=src_rank:
                    counts['rank_not_lower']+=1
                    continue
                counts['accepted']+=1
                targets.setdefault(canon(v),dict(rotation=rot,source=w,target=v,how=how,delta=delta,source_rank=src_rank,target_rank=rk,phases=Y))
        out.append(dict(name=name,counts=dict(counts),zero_residue_nonrotation=len(exact_residue-{source_canon}),targets=list(targets.values())))
        print(name,dict(counts),'targets',len(targets),'zero residue nonrotations',len(exact_residue-{source_canon}),flush=True)
    return out

def apply_rule(code,r,w):
    return tuple((code>>sum(w[(i+j)%len(w)]<<j for j in range(r)))&1 for i in range(len(w)))

KNOWN=[(0,),(1,),bits((2,)),bits((1,2)),bits((1,1,1,2,1,1,4))]

def known_rules():
    good=[]
    for code in range(65536):
        if all(point(apply_rule(code,4,w)).denominator==1 for w in KNOWN):
            good.append(code)
    require(len(good)==576,'reproduce retained finite-cycle rule count')
    return good

def eventual(x,m,d):
    seen={}
    exps=[]
    while x not in seen:
        require(len(seen)<200,'known finite eventual orbit')
        seen[x]=len(exps)
        x,e=edge(x,m,d)
        exps.append(e)
    t=seen[x]
    return bits(exps[:t]),bits(exps[t:])

def transformed_eventual(code,r,prefix,tail,m,d):
    L=len(prefix)
    at=lambda i:prefix[i] if i<L else tail[(i-L)%len(tail)]
    out_prefix=tuple((code>>sum(at(i+j)<<j for j in range(r)))&1 for i in range(L))
    out_tail=apply_rule(code,r,tail)
    Y=point(out_tail,m,d)
    z=(2**L*Y-d*carry(out_prefix,m))/m**sum(out_prefix)
    z0=z
    for b in out_prefix:
        require(z.denominator%2 and z.numerator%2==b,'transformed eventual literal parity')
        z=(m*z+d if b else z)/2
    require(z==Y,'transformed actual tail')
    # A tail prime not dividing 2m must also occur in the full preimage.
    tail_core=Y.denominator
    while gcd(tail_core,2*m)>1:
        tail_core//=gcd(tail_core,2*m)
    require(z0.denominator%tail_core==0,'tail conductor cannot be repaired by prefix')
    return z0,out_tail

def hybrid():
    good=known_rules()
    cases=[]
    name,w,m,d=next(row for row in SOURCES if row[0]=='forcing83')
    X=literal(w,m,d)
    Fs={}
    for i,j in combinations(range(len(w)),2):
        for c in (1,2):
            s=(c*X[i]+(3-c)*X[j])/3
            why,result=bounded_return(s,w,X,m,d)
            if result:
                inverse_check(s,X,w,i,j,c,3,result,m,d)
                F,_=integer_clear(X[i],X[j],1,c,m,d)
                Fs.setdefault(F,(i,j,c))
    cases += [dict(name='forcing83',F=F,m=m,d=d,source_word=w,seed_choice=data) for F,data in Fs.items()]
    cases.append(dict(name='prime186793_native',F=Q(599*186793),m=3,d=2428309,source_word=(1,)*12+(2,3,7)))
    results=[]
    for case in cases:
        prefix,tail=eventual(case['F'],case['m'],case['d'])
        counts=Counter()
        newtails={}
        for code in good:
            z,v=transformed_eventual(code,4,prefix,tail,case['m'],case['d'])
            Y=point(v,case['m'],case['d'])
            if Y.denominator!=1:
                counts['tail_nonintegral']+=1
                require(z.denominator!=1,'prefix cannot fix tail')
                continue
            if z.denominator!=1:
                counts['prefix_nonintegral']+=1
                continue
            if z<=0 or Y<=0:
                counts['nonpositive']+=1
                continue
            rk,ys=rank(v,case['m'],case['d'])
            if rk[0]<=1 or any(abs(y)==1 for y in ys):
                counts['trivial']+=1
                continue
            if canon(v)==canon(tail):
                counts['same_existing_tail']+=1
            else:
                counts['new_nontrivial_tail']+=1
                newtails.setdefault(canon(v),dict(rule=code,image=z,rank=rk,phases=ys))
        results.append(dict(**case,prefix=prefix,tail=tail,counts=dict(counts),newtails=list(newtails.values())))
    print('hybrid cases',len(results),'sum counts',dict(sum((Counter(row['counts']) for row in results),Counter())),flush=True)
    return results

def adaptive():
    src=(1,)*12+(2,3,7)
    target=(1,1,3,2,1)
    u,v=bits(src),bits(target)
    require(len(u)%len(v)==0,'shortcut period divisibility')
    trials=[]
    for r in range(1,len(u)+max(map(len,KNOWN))+1):
        winners=[]
        for rot in range(len(v)):
            table={}
            okay=True
            for a,b in [(u,v[rot:]+v[:rot])]+[(w,w) for w in KNOWN]:
                for i in range(len(a)):
                    key=tuple(a[(i+j)%len(a)] for j in range(r))
                    val=b[i%len(b)]
                    if key in table and table[key]!=val:
                        okay=False
                        break
                    table[key]=val
                if not okay:
                    break
            if okay:
                winners.append(dict(rotation=rot,table={''.join(map(str,k)):v for k,v in table.items()}))
        trials.append((r,len(winners)))
        if winners:
            witness=winners[0]
            # Unspecified windows get the first input bit; finite, explicit rule.
            table=witness['table']
            actual=tuple(table.get(''.join(str(u[(i+j)%len(u)]) for j in range(r)),u[i]) for i in range(len(u)))
            require(canon(actual)==canon(v),'exact adaptive target')
            rk,Y=rank(actual)
            require(rk[0]==5 and all(y.denominator==13 for y in Y),'full p cancellation and actual period')
            print('adaptive minimal width',r,'rank',rk,'constraints',len(table),flush=True)
            return dict(source=u,target=v,min_width=r,trials=trials,witness=witness,actual=actual,phases=Y)
    raise ArithmeticError('adaptive finite-source interpolation must succeed')

if __name__=='__main__':
    task=sys.argv[1]
    result={'blocks':block_moves,'hybrid':hybrid,'adaptive':adaptive}[task]()
    (OUT/(task+'.json')).write_text(json.dumps(json_ready(result),indent=2)+'\n')
