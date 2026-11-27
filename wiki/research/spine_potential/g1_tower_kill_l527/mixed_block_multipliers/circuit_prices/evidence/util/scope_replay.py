"""Checks added scope, return endpoints, controls, and exact price receipts.

The construction scripts separately regenerate the full coefficient
expansions; this file does not treat cached data as their replacement.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
from . import toll_chains as T

OUT=Path(__file__).resolve().parents[1] / 'output'

def orbit(n,a=3,c=1):
    xs=[];seen={}
    while n not in seen:
        seen[n]=len(xs);xs.append(n)
        n=(a*n+c)//2 if n%2 else n//2
        T.require(n>0,'positive control orbit')
    return xs,seen[n],len(xs)-seen[n]

def depth(x):
    return T.valuation(x+1,2)

def check_return(n,t,cut,d):
    xs,k,p=orbit(n)
    T.require(depth(xs[t])==d,'actual anchor depth')
    T.require(all(3*d-2*t>3*depth(x)-2*j for j,x in enumerate(xs) if j>t),
              'global present domination: later cycles lower the score')
    j=t
    while xs[j]%2:j+=1
    while xs[j]%2==0:j+=1
    T.require(j==cut,'whole odd run and every following even halving')
    return dict(source=n,anchor=t,cut=cut,depth=d,preperiod=k,period=p)

def control(a,c,n,p):
    xs,k,actual=orbit(n,a,c)
    T.require(k==0 and actual==p,'exact control cycle')
    v=[(a-2)*x+c for x in xs]
    T.require(all(z>0 for z in v),'positive character marks')
    terms=defaultdict(int)
    for t in range(2*p):
        terms[t,v[t%p]]+=1
        terms[t+p,v[t%p]]-=1
    E=2+sum(z*z for z in terms.values())
    occupied=len({(t%p,v[t%p]) for t in range(2*p)})
    T.require(E==2+2*p and occupied==p and E>=1+occupied,'periodic full price and coset floor')
    return dict(a=a,c=c,n=n,p=p,energy=E,cosets=occupied)

def check_gram(row):
    aa=list(map(F,row['alpha']));gg=[list(map(F,r)) for r in row['gram']]
    value=sum(aa[i]*gg[i][j]*aa[j] for i in range(len(aa)) for j in range(len(aa)))
    T.require(value==F(row['energy']), 'exact stored Gram price')
    T.require(all(sum(gg[i][j]*aa[j] for j in range(len(aa)))==0 for i in range(1,len(aa))),
              'all variable-coordinate Euler equations')
    T.require(value==F(row['multiplier_norm'])+F(row['product_norm']), 'two separate complete norms')
    T.require(row['last_product_time']==2*row['N'],'full terminal product time')

def main():
    returns=[check_return(871,76,84,6),check_return(871,84,91,4),check_return(97,9,14,4)]
    controls=[control(3,1,1,2),control(3,-1,5,3),control(5,1,13,7)]
    lin=json.loads((OUT/'growing_rank.json').read_text())
    nonlinear=json.loads((OUT/'quadratic_repair.json').read_text())
    for row in lin['nested_returns']+nonlinear['rows']:check_gram(row)
    ee=[F(r['energy']) for r in nonlinear['rows']]
    T.require(ee[1]-ee[0]>F(308,100) and ee[2]-ee[1]>F(450,100) and ee[2]-ee[0]>F(759,100),
              'strict nonlinear complete-return lower comparisons')
    T.require(F(lin['after']['energy'])<F(5151,100),'crossing the old all-degree lower bound')
    T.require([F(T.binomial_trial(N,F(0))['energy']) for N in [9,14]]==[10,12], 'binomial diagonal replay')
    T.require([F(T.binomial_trial(N,F(1))['energy']) for N in [9,14]]==[18,20], 'binomial cross replay')
    out=dict(returns=returns,controls=controls,nonlinear_prices=list(map(str,ee)),status='PASS')
    (OUT/'scope_replay.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
