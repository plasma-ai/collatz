"""Complete finite odd-budget returns and exact matching-cut controls."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from .common import need, step, row, trace

OWNER=Path(__file__).resolve().parents[3]/'changing_heads/evidence/main.py'
spec=importlib.util.spec_from_file_location('changing_heads_evidence',OWNER)
changing=importlib.util.module_from_spec(spec)
spec.loader.exec_module(changing)

def reduce_two(x, third=False):
    """Every returned symbol is a literal whole block; no modular lifting."""
    start=x; inverse_blocks=[]; price=F(1)
    while x>1:
        if x%3==2:
            y=(2*x-1)//3; block='1'; cost=F(2,3)
        elif x%9==4:
            y=(8*x-5)//9; block='110'; cost=F(8,9)
        elif third and x%81==10:
            y=(64*x-73)//81; block='111010'; cost=F(64,81)
        else:
            break
        need(0<y<x,'monotone legal block')
        need(trace(y,block)[-1]==x,'full literal block guard')
        x=y; inverse_blocks.append(block); price*=cost
    word=''.join(reversed(inverse_blocks))
    need(trace(x,word)[-1]==start,'whole mixed stem')
    return x,word,price

def source_word(n,t):
    w=''; xs=[n]
    for _ in range(t):
        w+=str(xs[-1]%2); xs.append(step(xs[-1]))
    return w,xs

def least_realizer(w):
    s,c=row(w); M=1<<len(w)
    return (-c*pow(3,-s,M)-1)%M or M

def all_bank_test(n,w,cap=8,reducer=reduce_two):
    xs=trace(n,w)
    best=(n,'original',None)
    tested=0
    for p,s_p,states in changing.matching_cuts(w,cap):
        for j,b in sorted(states):
            B=F(2)**j*(xs[p]+1)+b
            need(B.denominator==1 and B>=2,'actual bank source integral')
            u,h,price=reducer(int(B)-1)
            full_price=F(2)**(j-p)*3**s_p*price
            tested+=1
            if u<best[0]:
                best=(u,dict(p=p,s_p=s_p,j=j,b=str(b),h=h,
                             excess=h.count('1')-s_p,price=str(full_price)),int(B)-1)
    return dict(n=n,t=len(w),n_bits=n.bit_length(),best=best,tested=tested)

def first_drop(x,odd_cap,paid=True,all_returns=False):
    """All positive odd predecessors through odd_cap, no height/clock cutoff.

    First-drop branches stop as soon as they drop numerically below x.
    A price constraint is imposed on the accepted prefix only. Padding bounds
    follow from the best possible remaining all-odd contraction in x+1.
    """
    stack=[(x,'',F(1))]; seen=set(); tested=0; best=None; returns={}
    while stack:
        y,w,price=stack.pop(); k=w.count('1')
        key=(y,k,price)
        if key in seen: continue
        seen.add(key); tested+=1
        need(tested<100000,'bounded first-drop state limit')
        if y<x and (not paid or price<1):
            need(trace(y,w)[-1]==x,'adaptive full literal first return')
            if best is None or (k,len(w),y)<(best[1].count('1'),len(best[1]),best[0]):
                best=(y,w,price)
            returns.setdefault(y,(y,w,price))
            continue
        left=odd_cap-k
        if not left or y%3==0: continue
        if (y+1)*2**left >= (x+1)*3**left: continue
        a=0 if y%3==2 else 1
        while True:
            z=(2**(a+1)*y-1)//3
            if (z+1)*2**(left-1) >= (x+1)*3**(left-1): break
            cost=price*F(2**(a+1),3)
            if paid and cost*F(2,3)**(left-1)>=1: break
            stack.append((z,'1'+'0'*a+w,cost)); a+=2
    return (list(returns.values()) if all_returns else best),tested

def reduce_tree(x,odd_cap=8):
    """All first numerical return branches, including unpaid individual blocks."""
    start=x; queue=[(x,'',F(1))]; seen=set(); best=(x,'',F(1))
    while queue:
        y,w,price=queue.pop()
        if y in seen: continue
        seen.add(y)
        need(len(seen)<100000,'bounded decreasing-return DAG size')
        if y<best[0]: best=(y,w,price)
        options,_=first_drop(y,odd_cap,paid=False,all_returns=True)
        for z,block,cost in options:
            queue.append((z,block+w,price*cost))
    need(trace(best[0],best[1])[-1]==start,'all-branch first-return ladder')
    return best

def record_segments(source,word):
    xs=trace(source,word); j=len(word); records=[]
    while j:
        below=[i for i in range(j) if xs[i]<xs[j]]
        if not below: break
        i=max(below); block=word[i:j]
        records.append(dict(start=xs[j],end=xs[i],word=block,
            odds=block.count('1'),price=str(F(2)**len(block)/3**block.count('1'))))
        j=i
    return records
