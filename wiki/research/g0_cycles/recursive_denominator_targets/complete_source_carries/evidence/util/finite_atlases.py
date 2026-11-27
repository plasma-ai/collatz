"""First test of a finite chart atlas derived from complete return certificates."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from return_dictionaries import data,decode,require,root,rank,values,rotations

S=((1,1,2),(1,1,2,2),(1,1,2,2,2,2))


def aff(w):
    k,a,n,_=data(w)
    return F(3**k,2**a),F(n,2**a)


def compose(f,g):
    return f[0]*g[0],f[0]*g[1]+f[1]


def inv(f):
    return 1/f[0],-f[1]/f[0]


def valuation(q,p):
    count=0
    while q.numerator%p==0:
        q/=p;count+=1
    while q.denominator%p==0:
        q*=p;count-=1
    return count,q


def make_atlas(seed,prefix_depth=1):
    h=(F(seed['alpha']),F(seed['beta']))
    charts={h}
    for depth in range(1,prefix_depth+1):
        for tokens in product((0,1),repeat=depth):
            source_prefix=sum((S[i] for i in tokens),())
            ww=source_prefix+S[2]
            k,a,n,d=data(ww)
            t=decode(h[0]*n+h[1]*d,k,a)
            if t is None:
                continue
            pp=()
            for symbol in tokens:
                pp+=S[symbol]
                for j in range(len(t)+1):
                    charts.add(compose(aff(t[:j]),compose(h,inv(aff(pp)))))
    charts=sorted(charts)
    return finish_atlas(charts,h[0])


def finish_atlas(charts,base_alpha):
    charges=[]
    for al,be in charts:
        kk,q=valuation(al/base_alpha,3)
        aa,q=valuation(q,2)
        require(q==1,'single slope class')
        charges.append((kk,-aa))
    edges=[{} for _ in S]
    for i,s in enumerate(S):
        ks,ass,ns,_=data(s)
        for u,(al,be) in enumerate(charts):
            for v,(al2,be2) in enumerate(charts):
                kt=ks+charges[v][0]-charges[u][0]
                at=ass+charges[v][1]-charges[u][1]
                if kt<0 or at<kt or (kt==0 and at):
                    continue
                nt=2**at*(al2*F(ns,2**ass)+be2)-3**kt*be
                t=() if kt==at==0 and nt==0 else (decode(nt,kt,at) if kt else None)
                if t is not None:
                    require(compose(aff(t),(al,be))==compose((al2,be2),aff(s)), 'edge affine identity')
                    edges[i][u,v]=t
    return charts,charges,edges


def merged_atlases(seeds,prefix_depth=1):
    groups={}
    for seed in seeds:
        if not seed['smooth'] or not seed['strict_types']:
            continue
        p=F(seed['alpha']).numerator
        for q in (2,3):
            while p%q==0:
                p//=q
        groups.setdefault(p,set()).update(make_atlas(seed,prefix_depth)[0])
    return {p:finish_atlas(sorted(charts),F(p)) for p,charts in groups.items()}


def close_word(tokens,atlas):
    charts,charges,edges=atlas
    for start in range(len(charts)):
        paths={(start,False):()}
        for symbol in tokens:
            nxt={}
            for (cur,strict),w in paths.items():
                for (u,v),t in edges[symbol].items():
                    if u==cur:
                        nxt.setdefault((v,strict or any(e>2 for e in t)),w+t)
            paths=nxt
            if not paths:
                break
        if (start,True) in paths:
            return start,paths[start,True]
    return None


def main():
    seeds=json.load(open(HERE/'return_dictionaries.json'))['solutions']
    if '--repair' in sys.argv:
        rows=json.load(open(HERE/'strong_atlas_first_test.json'))
        witness=next(r for r in rows if not r['atlas_hits'])
        tokens=tuple(witness['tokens'])
        w=sum((S[i] for i in tokens),())
        k,a,n,d=data(w)
        results=[]
        for depth in (2,3):
            atlases=merged_atlases(seeds,depth)
            hits=[]
            for p,atlas in atlases.items():
                ans=close_word(tokens,atlas)
                if ans is not None:
                    state,t=ans;al,be=atlas[0][state]
                    require(data(t)[:2]==(k,a) and data(t)[2]==al*n+be*d,'repaired full identity')
                    require(rank(t)<rank(w),'repaired original primitive rank')
                    g=gcd(n,d)
                    require(gcd(data(t)[2],d)==g*gcd(al.numerator,d//g),'repaired full gcd')
                    hits.append({'slope_class':p,'state':state,'target':t,'alpha':str(al),'beta':str(be)})
            row={'prefix_depth':depth,'total_states':sum(len(z[0]) for z in atlases.values()),
                 'largest_atlas':max(len(z[0]) for z in atlases.values()),'hits':hits}
            results.append(row)
            print('repair depth',depth,'states',row['total_states'],'largest',row['largest_atlas'],'hits',len(hits),flush=True)
            if hits:
                break
        (HERE/'atlas_repair.json').write_text(json.dumps({'source':w,'tokens':tokens,'results':results},indent=2)+'\n')
        return
    if '--merged' in sys.argv:
        atlases=merged_atlases(seeds)
        rows=[]
        for tokens in product((0,1,2),repeat=7):
            if sorted(tokens)!=[0,0,1,2,2,2,2] or tokens!=min(tokens[j:]+tokens[:j] for j in range(7)):
                continue
            w=sum((S[i] for i in tokens),())
            require(root(w)==w and data(w)[:2]==(34,54),'first residual count class')
            require(data(w)[3]>0,'positive whole source')
            hits=[]
            for p,atlas in atlases.items():
                answer=close_word(tokens,atlas)
                if answer is not None:
                    state,t=answer
                    k,a,n,d=data(w);al,be=atlas[0][state]
                    require(data(t)[:2]==(k,a) and data(t)[2]==al*n+be*d,'full numerator transport')
                    require(rank(t)<rank(w),'original primitive rank')
                    g=gcd(n,d)
                    require(gcd(data(t)[2],d)==g*gcd(al.numerator,d//g),'exact complete gcd factor')
                    hits.append({'slope_class':p,'state':state,'target':t})
            rows.append({'tokens':tokens,'hits':hits})
        u=(0,0,1,2,2,2,2)
        v=(0,1,0,2,2,2,2)
        mixed=[]
        for tokens in (u+v,u+u+v,u+v+v):
            hits=[p for p,atlas in atlases.items() if close_word(tokens,atlas)]
            require(not hits,'specified mixed positive-block atlas miss')
            mixed.append({'tokens':tokens,'hits':hits})
        out={'atlas_sizes':{p:len(a[0]) for p,a in atlases.items()},'tests':rows,'mixed_tests':mixed,
             'atlases':{p:{'charts':[list(map(str,h)) for h in a[0]],'charges':a[1],
                            'edges':[{f'{u},{v}':t for (u,v),t in ee.items()} for ee in a[2]]} for p,a in atlases.items()}}
        (HERE/'atlas_merged.json').write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps({'atlas_sizes':out['atlas_sizes'],'total_states':sum(out['atlas_sizes'].values()),
                         'first_residual_necklaces':len(rows),'accepted':sum(bool(r['hits']) for r in rows),
                         'failures':[r['tokens'] for r in rows if not r['hits']]},indent=2))
        return
    seed=next(r for r in seeds if r['alpha']=='3709/4374' and r['beta']=='-4033/4374')
    atlas=make_atlas(seed)
    charts,charges,edges=atlas
    rows=[]
    for prefix_len in range(3):
        for prefix in product((0,1),repeat=prefix_len):
            for n in range(1,9):
                tokens=prefix+(2,)*n
                w=sum((S[i] for i in tokens),())
                k,a,nn,dd=data(w)
                if dd<=0:
                    continue
                answer=close_word(tokens,atlas)
                row={'tokens':tokens,'K':k,'A':a,'accepted':answer is not None}
                if answer is not None:
                    state,t=answer
                    al,be=charts[state]
                    require(data(t)[:2]==(k,a),'entire original cell')
                    require(data(t)[2]==al*nn+be*dd,'entire source identity')
                    g=gcd(nn,dd)
                    require(gcd(data(t)[2],dd)==g*gcd(al.numerator,dd//g),'entire gcd factor')
                    require(rank(t)<rank(w),'original primitive rank, including pure-power presentations')
                    rotations(w,g)
                    row.update(state=state,target=t,source_rank=list(map(str,rank(w))),target_rank=list(map(str,rank(t))))
                rows.append(row)
    out={'seed':seed,'charts':[list(map(str,h)) for h in charts],'charges':charges,
         'edges':[{f'{u},{v}':t for (u,v),t in ee.items()} for ee in edges], 'tests':rows}
    (HERE/'finite_atlases.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'states':len(charts),'edges_by_symbol':list(map(len,edges)),
                      'positive_tests':len(rows),'accepted':sum(r['accepted'] for r in rows),
                      'two_defect_accepts':[r['tokens'] for r in rows if r['accepted'] and len([i for i in r['tokens'] if i<2])==2],
                      'first_failure':next((r for r in rows if not r['accepted']),None)},indent=2))


if __name__=='__main__':
    main()
