"""Exact signed lift with full integral residual kernel and retained row gcds.

This optional construction supports the retained head witnesses. The default
normal-form evidence verifies those witnesses directly instead of repeating
lattice reduction. It makes no asymptotic or optimal-price assertion.
"""
from collections import Counter
from functools import reduce
from math import gcd, log2
from time import monotonic
import json

from flint import fmpz_mat
from util.checks import require as need


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit_eliminate(mat, ncols, head, weights):
    rows=[{j:x for j,x in enumerate(row) if x} for row in mat]
    alive=set(range(len(rows)))
    left=set(range(ncols))
    colrows=[set() for _ in range(ncols)]
    divisors=Counter()
    for i,row in enumerate(rows):
        g=reduce(gcd,row.values(),0)
        if g>1:
            divisors[g]+=1
            row={j:x//g for j,x in row.items()}
            rows[i]=row
        for j in row:
            colrows[j].add(i)
    pivots=[]
    hh=list(head)
    ww=list(weights)
    max_row=0
    started=monotonic()
    while True:
        candidates=[]
        for i in alive:
            row=rows[i]
            unit=[j for j,x in row.items() if abs(x)==1]
            if unit:
                j=min(unit,key=lambda t:len(colrows[t]))
                candidates.append(((len(row)-1)*(len(colrows[j])-1),len(row),i,j))
        if not candidates:
            break
        _,_,i,j=min(candidates)
        row=rows[i]
        pivot=row[j]
        expr={t:-x//pivot for t,x in row.items() if t!=j}
        max_row=max(max_row,sum(abs(x) for x in row.values()))
        hhj=hh[j];wwj=ww[j]
        for t,x in expr.items():
            hh[t]+=hhj*x
            ww[t]+=wwj*abs(x)
        hh[j]=ww[j]=0
        pivots.append((j,expr))
        alive.remove(i)
        left.remove(j)
        for t in row:
            colrows[t].remove(i)
        for ii in list(colrows[j]):
            target=rows[ii]
            val=target.pop(j)
            colrows[j].remove(ii)
            for t,x in expr.items():
                was=t in target
                z=target.get(t,0)+val*x
                if z:
                    target[t]=z
                    if not was:
                        colrows[t].add(ii)
                elif was:
                    del target[t]
                    colrows[t].remove(ii)
            g=reduce(gcd,target.values(),0)
            if g>1:
                divisors[g]+=1
                for t in target:
                    target[t]//=g
        if len(pivots)%200==0:
            print(json.dumps({'stage':'unit_pivots','count':len(pivots),
                              'elapsed':monotonic()-started}),flush=True)
    rem=sorted(left)
    core=[[rows[i].get(j,0) for j in rem] for i in alive if rows[i]]
    print(json.dumps({'stage':'core','rows':len(core),'cols':len(rem),
                      'unit_pivots':len(pivots),'elapsed':monotonic()-started}),flush=True)
    if core:
        at=fmpz_mat(core).transpose()
        h,u=at.lll(transform=True,delta=0.75)
        need(u*at==h,'residual exact LLL transform')
        need(abs(u.det())==1,'residual transform unimodular')
        nonzero=[i for i in range(len(rem)) if any(h[i,j] for j in range(len(core)))]
        need(len(nonzero)==h.rank(),'remaining image rows independent')
        kb=[[int(u[i,j]) for j in range(len(rem))]
            for i in range(len(rem)) if all(h[i,j]==0 for j in range(len(core)))]
        if kb:
            print(json.dumps({'stage':'core_LLL','rank':len(kb),
                              'height_bits':max(abs(x).bit_length() for v in kb for x in v)}),flush=True)
            ns,nul=fmpz_mat(core).nullspace()
            wb=[[int(ns[j,i]) for j in range(len(rem))] for i in range(nul)]
            wb=[[x//reduce(gcd,v) for x in v] for v in wb]
            need(all(all(dot(row,v)==0 for row in core) for v in wb),
                 'remainder sublattice lies in the exact kernel')
            private=[]
            for i,v in enumerate(wb):
                jj=next(j for j,x in enumerate(v) if x and all(w[j]==0 for t,w in enumerate(wb) if t!=i))
                private.append(jj)
            small=[]
            for v in kb:
                v=list(v)
                for w,j in zip(wb,private):
                    quot=v[j]//w[j]
                    if quot:
                        v=[x-quot*y for x,y in zip(v,w)]
                small.append(v)
            combined=wb+small
            print(json.dumps({'stage':'core_remainders','rows':len(combined),
                              'height_bits':max(abs(x).bit_length() for v in combined for x in v)}),flush=True)
            red=fmpz_mat(combined).lll(delta=0.75)
            kb=[[int(red[i,j]) for j in range(len(rem))] for i in range(red.nrows())
                if any(red[i,j] for j in range(len(rem)))]
            need(len(kb)==nul,'remainder reduction retains full rank')
    else:
        kb=[[int(i==j) for j in range(len(rem))] for i in range(len(rem))]
    kernel=[]
    charges=[]
    for b in kb:
        v=[0]*ncols
        for j,x in zip(rem,b):
            v[j]=x
        for j,expr in reversed(pivots):
            v[j]=sum(x*v[t] for t,x in expr.items())
        need(all(dot(row,v)==0 for row in mat),'reconstructed exact kernel')
        need(dot(head,v)==sum(hh[j]*x for j,x in zip(rem,b)), 'transported head')
        price=sum(abs(x)*w for x,w in zip(v,weights))
        upper=sum(abs(x)*ww[j] for j,x in zip(rem,b))
        need(price<=upper,'transported positive charge')
        kernel.append(v)
        charges.append((price,upper,dot(head,v)%3))
    rec={'unit_pivots':len(pivots),'core_rows':len(core),'core_cols':len(rem),
         'rank':len(kernel),'row_divisors':dict(sorted(divisors.items())),
         'largest_pivot_row_l1':max_row,
         'least_pre_reduction_paid_bits':min((log2(a) for a,b,h in charges if h),default=None),
         'least_positive_transport_bits':min((log2(b) for a,b,h in charges if h),default=None)}
    return kernel,rec
