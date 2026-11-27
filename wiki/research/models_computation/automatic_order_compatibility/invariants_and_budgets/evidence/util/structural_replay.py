"""Exact finite products, clique witnesses, and exposed integer examples."""
import json
from pathlib import Path
from itertools import combinations
from invariant import exact_check, run
from invariant_scope import counterexample
from levels import build_level_dfa, minimize
from fold_invariant import merge
from conflicts import pair, reaches, graph, greedy, exact
A=Path(__file__).resolve().parent.parent/'assets'
def require(value,message):
    if not value:raise ValueError(message)
def read(name):return json.loads((A/name).read_text())
def odd(n):
    while n%2==0:n//=2
    return n
def T(n):return n//2 if n%2==0 else (3*n+1)//2
u=read('invariant_7_7.json');dt,acc=u['transitions'],u['accepting']
require(exact_check(dt,acc,3,1)==(None,35),'Whole invariant product')
require(acc[run(dt,11)] and not acc[run(dt,7)],'Literal separation')
for n in range(1,100001):
    require(acc[run(dt,n)]==(odd(3*odd(n)+1) in (1,5,13,17)),'Arithmetic description replay')
level=minimize(3,[(0,1),(2,2),(2,2)],{1},0)
for r in range(1,5):
    level=build_level_dfa(level,3,1)
    if r==3:require(counterexample(dt,acc,level)==11,'Not level three')
require(counterexample(dt,acc,level) is None,'Whole level four containment')
require(not acc[run(dt,9)] and not acc[run(dt,14)],'Failed order edge')
v=read('fold_41.json');vt,va=v['transitions'],v['accepting']
require(len(vt)==58 and va[run(vt,62)] and not va[run(vt,41)],'Second invariant anchors')
require(exact_check(vt,va,3,1)[0] is None,'Second whole invariant product')
for a,b in combinations(range(58),2):
    t,f=merge(vt,va,a,b)
    require(f[run(t,41)] or exact_check(t,f,3,1)[0] is not None,'Every one-pair merge fails')
for name,size in [('conflicts_4096_3.json',52),('conflicts_16384_5.json',170)]:
    d=read(name);ps=d['prefixes'];require(len(ps)==size,'Clique size');seen=set()
    for a,b,s,n,m,x,y in d['witnesses']:
        require(0<=a<size and 0<=b<size and a!=b,'Prefix indices')
        key=tuple(sorted((a,b)));require(key not in seen,'Unique pair');seen.add(key)
        require(pair(tuple(ps[a]+s))==(n,m) and pair(tuple(ps[b]+s))==(x,y),'Canonical common suffix')
        require(reaches(n,m) and (x==y or reaches(y,x)),'Literal positive and negative witnesses')
    require(len(seen)==size*(size-1)//2,'Every prefix pair distinguished')
_,adj,_,_,_=graph(4096,3,3,1);clique,complete=exact(adj,greedy(adj),30)
require(complete and len(clique)==52,'Exact small graph maximum')
for k in range(2,9):
    j=3**(k-1);require((2**j+1)%3**k==0,'Integral family')
    H=(2**j+1)//3**k;n=2**k*H-1
    for i in range(k):
        require(n>1 and n%2==1,'Literal odd family');n=T(n)
    require(n==2**j,'Known terminating endpoint')
print('structural products, 170-prefix clique, exact small maximum, and terminating family verified')
