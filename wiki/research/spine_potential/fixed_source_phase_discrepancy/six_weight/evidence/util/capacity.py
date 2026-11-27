"""Ordered-capacity diagnostics, using integer hinge costs and exact quotas.

Both choices of quota give necessary constraints on the same literal source
family. These computations are first tests, not all-depth inequalities.
"""
from __future__ import annotations
from fractions import Fraction as Q
from bisect import bisect_right
from collections import defaultdict
from .phase import word_phases, win
from .primitives import SuffixCapacity



def benefit(r,q,o,A,D):
    total=0
    for parity in (0,1):
        y=r+(q if r%2!=parity else 0)
        first=(3*y+1)//2 if parity else y//2
        step=3*q if parity else q
        count=max(0,(A-1-D*first)//(D*step)+1)
        total+=6**(o+parity)*(count*(A-D*first)-D*step*count*(count-1)//2)
    return total


def prepare(n,causal=False,halfbit=True):
    previous=word_phases(n-1);literal=word_phases(n)
    fixed=[w for w in literal if w[2]>=n-2]
    capacity=defaultdict(int)
    for r,q,o in previous:
        if o<=n-3:capacity[(r,q,o)]+=1
        if o+1<=n-3:
            for lift in range(3):capacity[(r+lift*q,3*q,o+1)]+=1
    cells=[];common=3**n
    for (r,q,o),cap in capacity.items():
        if o and r%3==0:continue
        bit=max(0,q.bit_length()-n) if halfbit else 0
        if 2*2**n*r<max(2,bit)*q:continue
        cells.append((2**n*r*3**(n-o),r,q,o,cap))
    cells.sort();keys=[c[0] for c in cells]
    actual=defaultdict(int)
    for r,q,o in literal:
        if o<n-2:actual[(r,q,o)]+=1
    if any(number>capacity.get(cell,0) for cell,number in actual.items()):
        raise AssertionError('literal suffix capacity')
    available={(r,q,o) for key,r,q,o,cap in cells}
    if any(cell not in available for cell in actual):
        raise AssertionError('literal excluded by source/half-bit filter')
    fixedkeys=sorted(2**n*r*3**(n-o) for r,q,o in fixed)
    if causal:
        quota=sorted(2**(n-1)*r*3**(n-o)+lift*2**(n-1)*common
                     for r,q,o in previous for lift in (0,1))
        count=lambda key:bisect_right(quota,key)
    else:count=lambda key:key//common
    total=2**n-len(fixed);caps=[total]*len(cells)
    for key in sorted(set(keys+fixedkeys)):
        at=bisect_right(keys,key)-1
        price=count(key)-bisect_right(fixedkeys,key)
        if at<0:
            if price<0:raise AssertionError('fixed source quota')
        else:caps[at]=min(caps[at],price)
    for i in range(len(caps)-2,-1,-1):caps[i]=min(caps[i],caps[i+1])
    literal_running=0
    for (_,r,q,o,cap),limit in zip(cells,caps):
        literal_running+=actual.get((r,q,o),0)
        if literal_running>limit:raise AssertionError('literal source quota')
    return previous,literal,fixed,cells,caps,actual


class BenefitRanks:
    def __init__(self,costs):
        self.values=sorted(set(costs));self.N=len(self.values)
        self.indices={v:i+1 for i,v in enumerate(self.values)}
        self.count=[0]*(self.N+1);self.value=[0]*(self.N+1)
        self.total_count=0;self.total_value=0
    def add(self,value,count):
        self.total_count+=count;self.total_value+=count*value
        i=self.indices[value]
        while i<=self.N:
            self.count[i]+=count;self.value[i]+=count*value;i+=i&-i
    def top(self,limit):
        remove=self.total_count-min(limit,self.total_count)
        i=0;removed=0;paid=0;bit=1<<(self.N.bit_length()-1)
        while bit:
            k=i+bit
            if k<=self.N and removed+self.count[k]<=remove:
                i=k;removed+=self.count[k];paid+=self.value[k]
            bit>>=1
        if removed<remove:paid+=(remove-removed)*self.values[i]
        return self.total_value-paid


def run(n,causal=False,halfbit=True):
    previous,literal,fixed,cells,caps,actual=prepare(n,causal,halfbit)
    rows=[]
    for h,j,A,Rint in win(n+1):
        D=2**(n+1);den=A*6**h
        base=sum(benefit(*w,A,D) for w in fixed)
        costs=[benefit(r,q,o,A,D) for key,r,q,o,cap in cells]
        allvalue=base+sum(cost*cell[4] for cost,cell in zip(costs,cells))
        residual=SuffixCapacity(caps);value=base;selection=[]
        for i in sorted(range(len(cells)),key=lambda i:costs[i],reverse=True):
            if costs[i]<=0:break
            count=min(cells[i][4],residual.query(i))
            if count:
                residual.add(i,-count);value+=count*costs[i];selection.append((i,count))
        selected=dict(selection);running=0
        for i,limit in enumerate(caps):
            running+=selected.get(i,0)
            if running>limit:raise AssertionError('ordered greedy infeasible')
        literal_value=base+sum(cost*actual.get((r,q,o),0)
            for cost,(key,r,q,o,cap) in zip(costs,cells))
        if value<literal_value:raise AssertionError('literal domination')
        onecut=allvalue;bestcut=None
        ranks=BenefitRanks(costs)
        for i,(cell,cost,limit) in enumerate(zip(cells,costs,caps)):
            ranks.add(cost,cell[4])
            bound=allvalue-ranks.total_value+ranks.top(limit)
            if bound<onecut:onecut=bound;bestcut=Q(cell[0],3**n)
        if onecut<value:raise AssertionError('single-cut dual smaller than optimum')
        # Dropping all filters and fixed-family restrictions gives precisely
        # seven times the genuine n-step endpoint hinge, at this same radius.
        unrestricted=sum(benefit(*w,A,D) for w in previous)
        available=0
        for r,q,o in previous:
            available+=benefit(r,q,o,A,D)
            for lift in range(3):available+=benefit(r+lift*q,3*q,o+1,A,D)
        if available!=7*unrestricted:raise AssertionError('seven-fold identity')
        row=dict(n=n,causal=causal,halfbit=halfbit,h=h,j=j,
                 ratio=str(Q(value,den)),passes=2*value<den,
                 literal=str(Q(literal_value,den)),unpaid=str(Q(allvalue,den)),
                 onecut=str(Q(onecut,den)),bestcut=str(bestcut),
                 unrestricted=str(Q(available,den)),cells=len(cells))
        rows.append(row)
    return rows
