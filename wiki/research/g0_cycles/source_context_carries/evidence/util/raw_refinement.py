"""Exact first nonzero source-context carries, with all count charges."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from core import excursion, need, numerator, rank, source, strip

HERE = Path(__file__).resolve().parent.parent


def primitive(w):
    return all(any(w[i]!=w[i%p] for i in range(len(w)))
               for p in range(1,len(w)) if len(w)%p==0)


def refine(w, supp, signs, mult=3, sign=1):
    c,xs,D,G=source(w,mult,sign)
    K=len(w)
    need(primitive(w),'primitive word')
    need(sum(signs)==0 and sum(e*xs[i] for i,e in zip(supp,signs))==0,
         'initial affine relation')
    counts=defaultdict(int)
    for i,e in zip(supp,signs):counts[w[i]]+=e
    need(not any(counts.values()),'initial exponent count balance')
    groups=[('',list(zip(supp,signs)))]
    rows=[]
    for t in range(K):
        new=[]
        for context,group in groups:
            X=sum(e*xs[(i+t)%K] for i,e in group)
            n=sum(e for i,e in group)
            need(X==n==0,'zero parent')
            by=defaultdict(list)
            for i,e in group:by[w[(i+t)%K]].append((i,e))
            W={a:sum(e*xs[(i+t+1)%K] for i,e in g) for a,g in by.items()}
            N={a:sum(e for i,e in g) for a,g in by.items()}
            need(sum(2**a*v for a,v in W.items())==mult*X+c*n,'full source charge')
            h=0; carries={}
            for a in range(min(W),max(W)+1):
                need((h+W.get(a,0))%2==0,'integer binary carry')
                h=(h+W.get(a,0))//2
                carries[a]=h
            need(h==0,'closed carry')
            rows.append(dict(depth=t,context=context,indices=[(i+t)%K for i,e in group],
                             W=W,N=N,carries=carries))
            if any(carries.values()):
                vals=[strip(z)[0] for z in carries.values() if z]
                return dict(word=w,c=c,G=G,source_rank=rank(w),
                            source_min_ratio=str(Fraction(min(xs),abs(c))),
                            support=supp,signs=signs,rows=rows,
                            first_depth=t,cores=vals,
                            core_ratios=[str(Fraction(z,abs(c))) for z in vals])
            for a,g in by.items():
                need(W[a]==0,'zero carries are zero children')
                need(N[a]==0,'small-support count payment')
                new.append((context+str(a)+',',g))
        groups=new
    raise RuntimeError('no primitive separation')


def examples():
    words=json.loads((HERE/'assets'/'words.json').read_text())
    base=words['relation40']
    blocks=[base[10*i:10*(i+1)] for i in range(4)]
    out={}
    for L in [0,1,2,6,20,100]:
        bs=[[2]*L+b for b in blocks]
        w=sum(bs,[]); n=len(bs[0])
        out[f'delay{L}']=refine(w,[i*n for i in range(4)],[1,-1,1,-1])
    bs=[[3,1]+b for b in blocks]
    w=sum(bs,[]);n=len(bs[0])
    out['nonbinary']=refine(w,[i*n for i in range(4)],[1,-1,1,-1])
    out['minus17']=refine([1,1,1,2,1,1,4],[0,5,2,4],[1,1,-1,-1],sign=-1)
    for k,r in out.items():
        print(k,'K',len(r['word']),'first depth',r['first_depth'],
              'cores/c',[float(Fraction(z)) for z in r['core_ratios']],flush=True)
    return out


def search(n,two_count):
    ws=[]
    for twos in combinations(range(n),two_count):
        w=[1]*n
        for i in twos:w[i]=2
        ws.append((numerator(w),w))
    table=defaultdict(list)
    tested=0;worst=None;bad=None
    for i,j in combinations(range(len(ws)),2):
        key=(ws[i][0]+ws[j][0], tuple(sorted((ws[i][1][0],ws[j][1][0]))))
        for a,b in table[key]:
            if len({a,b,i,j})<4:continue
            blocks=[ws[a][1],ws[i][1],ws[b][1],ws[j][1]]
            w=sum(blocks,[])
            if not primitive(w):continue
            r=refine(w,[0,n,2*n,3*n],[1,-1,1,-1])
            tested+=1
            score=min(Fraction(z) for z in r['core_ratios'])
            if worst is None or score>worst[0]:worst=(score,r)
            if score>=1 and bad is None:
                bad=r
        table[key].append((i,j))
    out=dict(n=n,two_count=two_count,tested=tested,
             worst=None if worst is None else worst[1],bad=bad)
    print('search',n,two_count,'relations',tested,'worst ratio',
          None if worst is None else float(worst[0]),flush=True)
    if bad:
        d=min(bad['cores'])
        out['bad_fate']=excursion(d,bad['c'],tuple(bad['source_rank']),10000)
        print('bad first carry fate',out['bad_fate']['kind'],flush=True)
    return out
