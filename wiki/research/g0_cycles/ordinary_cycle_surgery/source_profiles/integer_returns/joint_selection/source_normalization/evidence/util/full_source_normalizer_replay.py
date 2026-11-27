"""Exact ordinary source normalizer and tested termination-potential repairs."""
from __future__ import annotations
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parents[1] / "assets"
OUTPUT = HERE.parent / "output"
OUTPUT.mkdir(exist_ok=True)
checks=0

def require(test,why):
    global checks
    checks+=1
    if not test:raise RuntimeError(why)

def nu(n,p):
    require(n!=0,'nonzero valuation')
    r=0
    while n%p==0:n//=p;r+=1
    return r

def coord(x,c=1):
    d=x-c
    require(d>0,'normalizer above its fixed point')
    h=nu(d,2);d>>=h;s=nu(d,3);w=d//3**s
    return h,s,w

def step(x,c=1):
    y=3*x+c;e=nu(y,2)
    return y>>e,e

def ordinary_laws():
    cases=0
    for h in range(1,25):
        for s in range(17):
            for w in range(1,26,2):
                if w%3==0:continue
                x=1+(1<<h)*3**s*w;y,e=step(x)
                if h>=3:
                    require(e==2 and coord(y)==(h-2,s+1,w),'all coasting coordinates')
                else:
                    q=3**s*w;v,a=step(q)
                    if h==1:
                        require(e==1 and y==1+(1<<a)*v,'one-row source identity')
                        require(coord(y)==(a,0,v),'complete one-row normalizer')
                    else:
                        require(e==a+2 and y==v,'high-row actual image identity')
                cases+=1
    return cases

def unit_core():
    cases=0
    for h in range(1,81):
        for s in range(81):
            x=1+(1<<h)*3**s;events=0
            while x>1 and coord(x)[2]==1:
                H,S,W=coord(x)
                if H>=3:
                    t=(H-1)//2
                    # Exact exponent-two coasting, not a free clock reset.
                    for _ in range(t):
                        x,e=step(x);require(e==2,'every coasting row paid')
                    continue
                y,e=step(x);events+=1
                if H==1:
                    require((coord(y)[2]==1)==(S==0),'complete h1 core-one classification')
                elif y>1:
                    require((coord(y)[2]==1)==(S in (1,2)),'complete h2 core-one classification')
                else:
                    require(S==0,'only h2 s0 reaches base directly')
                x=y
                require(events<=2,'core-one excursion has at most two boundary events')
            cases+=1
    # The same fibre contains an actual signed cycle; positivity of forcing is used.
    require(coord(5,-1)==(1,1,1) and coord(7,-1)==(3,0,1),'signed unit-core states')
    require(step(5,-1)==(7,1) and step(7,-1)==(5,2),'signed cycle is retained')
    require(coord(7)[2]==1 and coord(11)[2]==5 and step(7)==(11,1),
            'ordinary open transition refutes local core monotonicity')
    return cases

def termination(n,limit=20000):
    xs=[];es=[]
    while n!=1:
        require(len(xs)<limit,'declared finite convergence replay bound')
        xs.append(n);n,e=step(n);es.append(e)
    return xs,es

def clock_test():
    out=[]
    for k in (2,5,8,11):
        u=((1<<(2*k))-1)//3;q=3*u
        require(u%6==5 and step(u)[0]==1,'ordinary normalized quotient residue and paid base edge')
        x=q
        for j in range(2*k-1):
            require(x==3**j*(1<<(2*k-j))-1,'literal Mersenne prefix identity')
            x,e=step(x);require(e==1,'compulsory exponent-one prefix')
        xu,eu=termination(u);xq,eq=termination(q)
        require(len(eq)-len(eu)>=2*k-1,'actual clock cost of one ternary multiplication')
        out.append(dict(k=k,u=u,q=q,u_steps=len(eu),q_steps=len(eq),extra_steps=len(eq)-len(eu),q_word=eq))
    xs,e=termination(15)
    require(xs[:5]==[15,23,35,53,5],'literal source of positive potential increment')
    product=F(1)
    for x in xs[:4]:product*=F(3*x+1,3*x)
    require(product>1,'logarithmic base potential increases under multiplication by three')
    return out,str(product)

if __name__=='__main__':
    a=ordinary_laws();b=unit_core();rows,ratio=clock_test()
    out=dict(checks=checks,normalizer_cases=a,core_one_cases=b,clock_rows=rows,
             lambda15_minus_lambda5_exponential=ratio,
             negative_forcing_core_one_cycle=[5,7],ordinary_core_growth=[7,11])
    (OUTPUT / "full_source_normalizer_results.json").write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({**out,'clock_rows':[{k:v for k,v in r.items() if k!='q_word'} for r in rows]},indent=2))
