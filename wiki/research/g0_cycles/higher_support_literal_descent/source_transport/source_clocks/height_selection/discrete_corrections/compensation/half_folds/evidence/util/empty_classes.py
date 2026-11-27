"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from math import gcd


from pathlib import Path


from class_checks import minimum_bound


def returns(k,a,b,B,maxg,above=False):
    out = []
    for z in range(b+2 if above else 1,B+1,2):
        if above and gcd(z,b)!=1:
            continue
        x,sa= z,0
        xs,es=[],[]
        for j in range(1,maxg*k+1):
            xs.append(x)
            n=3*x+b
            e=(n & -n).bit_length()-1
            x=n>>e
            sa+=e
            es.append(e)
            if x<z:
                break
            if x==z:
                if j%k==0 and sa*k==a*j:
                    g=j//k
                    E=(2**sa-3**j)//(2**a-3**k)
                    if gcd(b,E)==1:
                        out.append(dict(b=b,k=k,a=a,g=g,word=es,phases=xs,root=z,
                                        K=j,A=sa,E=E,D0=2**a-3**k,bound=B))
                break
    return out


def splices(w,xs):
    hits=[]
    K=len(w)
    for i in range(K):
        sa,alltwo=0,True
        for j in range(1,K):
            letter=w[(i+j-1)%K]
            sa+=letter
            alltwo=alltwo and letter==2
            d=2**sa-3**j
            if d>0 and not alltwo and (xs[(i+j)%K]-xs[i])%d==0:
                hits.append(dict(i=i,k=j,a=sa))
    return hits


def run():
    rows=[]
    skipped=[]
    candidates=[]
    for k in range(12,51):
        for a in range(k+1,2*k):
            D0=2**a-3**k
            if gcd(k,a)!=1 or D0<=0:
                continue
            for b in range(3,20002,2):
                if D0%b or b==D0:
                    continue
                B=minimum_bound(k,a,b)
                if B>250000:
                    skipped.append((k,a,b,B))
                    continue
                base=returns(k,a,b,B,1)
                row=dict(k=k,a=a,b=b,B=B,base_roots=[r['root'] for r in base])
                rows.append(row)
                if base:
                    continue
                for r in returns(k,a,b,B,8,above=True):
                    if r['g']<=1:
                        raise RuntimeError('source search disagrees with empty base class')
                    r['splices']=splices(r['word'],r['phases'])
                    candidates.append(r)
                    print('empty-base source', {n:r[n] for n in ('b','root','K','A','k','a')},
                          'splices',len(r['splices']),flush=True)
                    if not r['splices']:
                        return dict(rows=rows,skipped=skipped,candidates=candidates,counterexample=r,
                                    stop='first H counterexample')
        print('k',k,'cases',len(rows),'empty',sum(not r['base_roots'] for r in rows),
              'candidates',len(candidates),'skipped',len(skipped),flush=True)
    return dict(rows=rows,skipped=skipped,candidates=candidates,counterexample=None,
                stop='finite scope exhausted')
