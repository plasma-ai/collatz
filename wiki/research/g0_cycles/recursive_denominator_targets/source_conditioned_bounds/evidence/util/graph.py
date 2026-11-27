"""Source-paid approximate transition graphs; all arithmetic is exact.

Native approximate edges are not actual returns.  At forcing one the strict
even-integer error <2 makes every retained edge an actual transition.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction
from pathlib import Path
import json
import sys
import heapq

from audit import need, numer, step
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"

from near_return import source, ROOT


def build(w, floor_on=True, radius=3, edge_mode='nearest', dyadic=False):
    w, d, g, c, xs = source(w)
    E = sum(w)-len(w)
    floor = min(xs) if floor_on else 0
    seeds = {}
    for i, u in enumerate(xs):
        for j, v in enumerate(xs):
            if radius == 3:
                z, chart = 2*u-v, dict(plus=[i,i],minus=[j],height=0)
            else:
                delta = u+v-2*c
                while delta and delta % 2 == 0:
                    h = (u+v-2*c)//delta
                    if delta % 4 == 2:
                        z = c+delta
                        chart = dict(plus=[i,j],minus=[],height=h.bit_length()-1)
                        break
                    delta //=2
                else:
                    continue
            if z>c and 2*z>=floor:
                seeds.setdefault(z,chart)
            if dyadic:
                delta=z-c
                if delta>0:
                    for h in range(1,(delta & -delta).bit_length()-1):
                        zz=c+delta//2**h
                        if 2*zz>=floor:
                            seeds.setdefault(zz,dict(plus=chart['plus'],minus=chart['minus'],height=h))
    zs = sorted(seeds)
    index = {z:i for i,z in enumerate(zs)}
    edges = [[] for _ in zs]
    for i,z in enumerate(zs):
        y,e = step(z,c)
        if y<=c or 2*y<floor:
            continue
        lo = bisect_right(zs,y-2*c)
        hi = bisect_left(zs,y+2*c)
        dest = range(lo,hi)
        if edge_mode=='nearest' and lo<hi:
            dest = [min(dest,key=lambda j:(abs(y-zs[j]),zs[j]))]
        for j in dest:
            edges[i].append((j,e,y-zs[j]))
    out = dict(K=len(w), A=sum(w), E=E, c=c, G=g,
               source_min=min(xs), source_b=sum(e>1 for e in w),seed_count=len(zs),dyadic=dyadic,
               edges=sum(map(len,edges)), floor_on=floor_on, mode=edge_mode,
               all_exact=sum(err==0 for row in edges for _,_,err in row))
    return out,zs,seeds,edges


def functional_cycles(edges):
    seen = set()
    ans = []
    for i in range(len(edges)):
        if i in seen:
            continue
        order, loc = [], {}
        j=i
        while j not in seen and j not in loc and edges[j]:
            loc[j]=len(order)
            order.append(j)
            j=edges[j][0][0]
        if j in loc:
            ans.append(order[loc[j]:])
        seen.update(order)
        seen.add(j)
    return ans


def components(edges):
    rev=[[] for _ in edges]
    for i,row in enumerate(edges):
        for j,_,_ in row:
            rev[j].append(i)
    seen=set(); finish=[]
    for i in range(len(edges)):
        if i in seen:continue
        seen.add(i); stack=[(i,0)]
        while stack:
            j,pos=stack[-1]
            if pos==len(edges[j]):
                finish.append(j);stack.pop();continue
            stack[-1]=(j,pos+1)
            h=edges[j][pos][0]
            if h not in seen:
                seen.add(h);stack.append((h,0))
    seen=set(); comps=[]
    for i in reversed(finish):
        if i in seen:continue
        seen.add(i); comp=[]; stack=[i]
        while stack:
            j=stack.pop();comp.append(j)
            for h in rev[j]:
                if h not in seen:seen.add(h);stack.append(h)
        if len(comp)>1 or any(h==i for h,_,_ in edges[i]):comps.append(comp)
    return comps


def short_cycle(comp,edges,E,b,fullrank=False):
    allowed=set(comp)
    factor=E+1 if fullrank else 1
    limit=E*factor+(b if fullrank else 0)
    for origin in sorted(comp):
        dist={origin:0}; prev={}; queue=[(0,origin)]
        while queue:
            d,i=heapq.heappop(queue)
            if d!=dist.get(i):continue
            for j,e,err in edges[i]:
                if j not in allowed:continue
                nd=d+(e-1)*factor+int(fullrank and e>1)
                if nd>=limit:continue
                if j==origin:
                    cyc=[i]
                    while cyc[-1]!=origin:cyc.append(prev[cyc[-1]])
                    return list(reversed(cyc))
                if nd<dist.get(j,limit):
                    dist[j]=nd;prev[j]=i;heapq.heappush(queue,(nd,j))
    return None


def certificate(cyc, info,zs,seeds,edges):
    w, errors, states, charts = [],[],[],[]
    for i,j in zip(cyc,cyc[1:]+cyc[:1]):
        found=[(e,err) for h,e,err in edges[i] if h==j]
        need(bool(found),'cycle edge')
        e,err=found[0]
        y,f=step(zs[i],info['c'])
        need(e==f and y-zs[j]==err,'actual edge and error')
        need(abs(err)<2*info['c'] and err%2==0,'strict even edge error')
        w.append(e); errors.append(err); states.append(zs[i]); charts.append(seeds[zs[i]])
    k,a=len(w),sum(w)
    # 2^a z0 = 3^k z0+c*N(w)-sum_i 3^(k-i-1)*2^(S_(i+1))*err_i.
    s=0; transport=0
    for i,(e,err) in enumerate(zip(w,errors)):
        s+=e
        transport+=3**(k-i-1)*2**s*err
    need((2**a-3**k)*states[0]==info['c']*numer(w)-transport,'whole error transport')
    return dict(k=k,a=a,E=a-k,b=sum(e>1 for e in w),word=w,
                states=states,charts=charts,errors=errors,
                error_ratios=[str(Fraction(z,info['c'])) for z in errors],
                minimum_over_c=str(Fraction(min(states),info['c'])),
                positive_cell=2**a>3**k,
                exact=not any(errors),transport=transport)


def run(w, floor_on=True, edge_mode='nearest',dyadic=False,fullrank=False):
    info,zs,seeds,edges=build(w,floor_on,edge_mode=edge_mode,dyadic=dyadic)
    if edge_mode!='nearest':
        comps=components(edges)
        info['component_sizes']=sorted(map(len,comps),reverse=True)
        cyc=None
        for comp in sorted(comps,key=len):
            cyc=short_cycle(comp,edges,info['E'],info['source_b'],fullrank)
            if cyc is not None:break
        info['hit']=certificate(cyc,info,zs,seeds,edges) if cyc is not None else None
        return info
    cycles=functional_cycles(edges)
    certs=[certificate(cyc,info,zs,seeds,edges) for cyc in cycles]
    certs.sort(key=lambda r:(r['E'],r['k'],r['states'][0]))
    info['cycles']=[dict(k=r['k'],a=r['a'],E=r['E'],exact=r['exact']) for r in certs]
    info['hit']=next((r for r in certs if 0<r['E']<info['E'] and r['positive_cell']),None)
    return info
