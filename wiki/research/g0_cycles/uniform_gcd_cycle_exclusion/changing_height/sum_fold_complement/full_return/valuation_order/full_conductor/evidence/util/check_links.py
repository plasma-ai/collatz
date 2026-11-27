"""Second affine implementation and literal checks; author evidence only."""
import json
import random
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from sum_cycles import coefficients, val2, induced_pair

def need(test, message):
    if not test:
        raise ArithmeticError(message)

def val(x):
    x=F(x)
    need(bool(x),'zero valuation')
    return val2(abs(x.numerator))-val2(x.denominator)

def check(H,beta,R,p=3,f=1):
    B=1 << H
    t,a=len(beta),sum(beta)
    E=O=A=parity=0
    for j,e in enumerate(beta):
        term=p**(t-1-j)*(1 << A)
        if parity:
            O+=term
        else:
            E+=term
        A+=e
        parity^=j in R
    D,M=(1 << a)-p**t,(1 << a)+p**t
    if D==0:
        return None
    P=F(f*((1 << a)*E+p**t*O),D*M)
    Q=F(f*(p**t*E+(1 << a)*O),D*M)
    l,sigma=Q+B*P,Q+P/B
    first=(l,sigma)
    S,W=F(f*(B+1)*(E+O),D),F(f*(B-1)*(E-O),M)
    need(l+B*sigma==S and l-B*sigma==W,'C1 coordinates')
    need(S.denominator%2==W.denominator%2==1,'odd denominators')
    integral=(f*(B+1)*(E+O)%D==0 and f*(B-1)*(E-O)%M==0)
    need(integral==(l.denominator==sigma.denominator==1),'C2 equivalence')
    need(val(l)==val(sigma)==0,'initial odd unit')
    actual=[]
    for j,e in enumerate(beta):
        el,es=(e+H,e-H) if j in R else (e,e)
        need(val(p*l+f)==el and val(p*sigma+f)==es,'literal valuation')
        actual.append((str(l),str(sigma),el,es))
        l,sigma=(p*l+f)/(1 << el),(p*sigma+f)/(1 << es)
        if j in R:
            l,sigma=sigma,l
        need((l.denominator==sigma.denominator==1)==integral,'every inverse phase')
    need((l,sigma)==first,'closure')
    return dict(H=H,beta=beta,R=sorted(R),p=p,f=f,first=list(map(str,first)),
                integral=integral,phases=actual)

def controls():
    rows=[]
    for p,f,start,expected in [(3,-1,5,2),(3,-1,17,7),(5,1,13,3),
                              (5,1,17,3),(5,1,1,2),(3,1,-1,1),
                              (3,1,-5,2),(3,1,-17,7)]:
        x=start; states=[]; word=[]
        for _ in range(expected):
            states.append(x)
            y=p*x+f; e=val2(abs(y)); word.append(e); x=y//(1 << e)
        need(x==start and len(set(states))==expected,'literal control')
        need(gcd(len(word),sum(word))==1,'coprime primitive totals')
        doubled=word*2;t=len(word);a=sum(word)
        need(all(sum(doubled[i:i+t])==a for i in range(t+1)),'zero doubled height')
        rows.append(dict(p=p,f=f,states=states,word=word))
    need((3*213+1)//128==5 and (3*35+1)//2==53,'local transition')
    # Natural multiplier-five counterexample to SH at H=3, delta=3.
    vals=[F(43,3),F(109,3),F(137,3)]; word=[1,2,4]
    need(all((5*vals[j]+1)/(1 << word[j])==vals[(j+1)%3]
             for j in range(3)),'SH five counterexample')
    need(min(vals)>1 and (2**3+1)%3==0 and max(word)>3,'SH five hypotheses')
    return rows

def main():
    rnd=random.Random(2338)
    cases=0; integral=0
    for _ in range(2000):
        H=rnd.randrange(1,9); t=rnd.randrange(1,14)
        r=rnd.randrange(1,t+1,2)
        R=set(rnd.sample(range(t-1),r-1)); R.add(t-1)
        beta=[rnd.randrange(1,6) for _ in range(t)]
        for j in R:
            beta[j]=H+rnd.randrange(1,6)
        z=check(H,beta,R)
        cases+=1;integral+=z['integral']
    f59=check(2,[1,1,3],{2},f=59)
    need(f59['integral'],'inhabited changed forcing criterion')
    mixed_order=check(6,[1,1,7],{2},f=7469)
    need(mixed_order['integral'] and mixed_order['first']==['17803','19'],
         'mixed height-order control')
    l,s=F(17803),F(19)
    need(((l+64*s)/65).denominator==5 and ((l-64*s)/63).denominator==7,
         'separate sum and difference denominators')
    need(pow(2,6,5)==4 and pow(2,2,5)==4 and pow(2,6,7)==1,
         'sum has smaller anti-period than joint order')
    # Its integral sum loop is (1121,1829,2891), so the actual pair returns
    # after one sum circuit with one reversal. This tests graph completeness.
    cyc=[1121,1829,2891]
    ans,fail=induced_pair(2,cyc,133,f=59)
    need(ans==(133,1) and fail is None,'inhabited pair graph control')
    out=dict(random_cases=cases,ordinary_integral=integral,
             forcing59=f59,mixed_order=mixed_order,literal_controls=controls(),
             graph_control=dict(sum_cycle=cyc,sigma=133,return_value=ans),
             SH_five_counterexample=dict(H=3,delta=3,
                values=['43/3','109/3','137/3'],word=[1,2,4]))
    return out
