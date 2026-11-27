"""Complete fixed-cardinality integer-mean graphs on native sources."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import json

from core import need, source, row, rank

HERE = Path(__file__).resolve().parent.parent


def graph(label,w,r):
    c,xs,D,G=source(w);nodes=set()
    # Every r-fold mean, including repetitions, and not only averages
    # sharing the next exponent. This contains the synchronized repair.
    if r==3:
        # No source state is zero modulo 3. A triple has integral mean
        # precisely when all three are in the same residue class.
        need(all(x%3 for x in xs),'source units')
        groups=[[x for x in xs if x%3==a] for a in [1,2]]
    else:groups=[xs]
    tuples=0
    for group in groups:
        for tup in combinations_with_replacement(group,r):
            s=sum(tup);tuples+=1
            if s%r==0:nodes.add(s//r)
    need(set(xs)<=nodes and all(y%2 for y in nodes),'source and odd means')
    print(label,'r',r,'tuples',tuples,'nodes',len(nodes),flush=True)
    image={};exps={};exits=0
    for y in nodes:
        z,a=row(y,c);exps[y]=a
        image[y]=z if z in nodes else None
        exits+=z not in nodes
    done=set();cycles=[];endpoint_counts=Counter()
    for start in nodes:
        if start in done:continue
        seen={};path=[];z=start
        while z is not None and z not in done and z not in seen:
            seen[z]=len(path);path.append(z);z=image[z]
        if z is not None and z in seen:
            loop=path[seen[z]:];ew=[exps[t] for t in loop]
            k=min(range(len(loop)),key=lambda j:loop[j])
            loop=loop[k:]+loop[:k];ew=ew[k:]+ew[:k]
            cycles.append(dict(minimum=min(loop),length=len(loop),rank=rank(ew),
                               word=ew,source=set(loop)==set(xs)))
        done.update(path)
    cycles.sort(key=lambda v:(v['rank'],v['minimum']))
    result=dict(label=label,source_word=w,c=c,G=G,cardinality=r,
                tuples=tuples,nodes=len(nodes),immediate_exits=exits,
                cycles=cycles)
    print('cycles',[(z['length'],z['rank'],z['source']) for z in cycles],
          'exits',exits,flush=True)
    return result


def charged_mean():
    w=list(map(int,'2222112211222122211122221112212221122121'))
    c,x,D,G=source(w)
    z=(x[0]+x[20])//2
    need(2*z==x[0]+x[20]==x[10]+x[30] and z%2,'common integer mean')
    ys=[];es=[]
    for t in range(100):
        ys.append(z)
        if z<min(x):break
        z,a=row(z,c);es.append(a)
    need(len(es)==8 and ys[4]==911499921524701,'mean leaves source hull')
    return dict(source_word=w,c=c,source_min=min(x),states=ys,word=es,
                first_hull_exit=len(es))


def main():
    data=json.loads((HERE/'assets'/'words.json').read_text())
    w=list(map(int,'2222112211222122211122221112212221122121'))
    out=[graph('large_carry40',w,r) for r in [3,5]]
    out.append(graph('graph306',data['graph306'],3))
    payload=dict(graphs=out,charged_mean=charged_mean())
    return payload
