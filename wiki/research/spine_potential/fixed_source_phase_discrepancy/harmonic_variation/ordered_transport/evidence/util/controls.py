"""Exact first tests for the corrected source and transport identities.

Every asserted finite identity fails loudly even under python -O.
The nonrepeating weighted-loss theorem is proved in L10426 conditional
on L6000; this file checks identities, original endpoints and witnesses.
"""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
import json


def require(condition,label):
    if not condition:
        raise AssertionError(label)


def step(x,sign=1,a=3):
    return (a*x+sign)//2 if x%2 else x//2


def tree(n):
    states=[(2,3,2,3,0)]
    for _ in range(n):
        nxt=[]
        for r,q,m,P,h in states:
            for bit in (0,1):
                lift=int(r%2!=bit)
                mm=m+lift*P
                rr=step(r+lift*q)
                qq=q*(3 if bit else 1)
                nxt.append((rr,qq,mm,2*P,h+bit))
        states=nxt
    return states


def source_test(m,H):
    x=m
    lam=F(1)
    G4=F(1)
    for _ in range(H):
        if x%2:
            G4*=F(3,2)*F(3*x,3*x+1)**4
            lam*=F(3,2)
        else:
            G4*=F(1,2)
            lam/=2
        x=step(x)
    theta=F(x)/lam
    require(theta>=m,('positive carry',m,H))
    require(G4/F(m**4)==lam**5/F(x**4),('cocycle fourth power',m,H))
    return x,lam


def main():
    phase_count=loss_count=0
    for n in range(9):
        rows=tree(n)
        require({m for r,q,m,P,h in rows}==set(range(2,3*2**n,3)),('root source set',n))
        for r,q,m,P,h in rows:
            x,lam=source_test(m,n)
            require(r==x and q==3**(h+1) and lam==F(3**h,2**n),('terminal state',n,m))
            R=3**(n+1)
            t=3**(n-h)*r
            d=3**(n-h)
            te=3*(t+R*(t%2))//2
            to=(3*t+d+3*R*(1-t%2))//2
            er=(r+q*(r%2))//2
            or_=(3*r+1+3*q*(1-r%2))//2
            require(te==3**(n+1-h)*er and to==3**(n-h)*or_,('common grid recurrence',n,m))
            phase_count+=1
            if n<=6:
                odd_source=m+P*int(r%2==0)
                y=r+q*int(r%2==0)
                delta=drop=F(0)
                for j in range(8):
                    source=odd_source+2*P*j
                    xx=source
                    for _ in range(n):
                        xx=step(xx)
                    require(xx==y+2*q*j and xx%2==1,('same-source odd lift',n,m,j))
                    theta=F(xx)/lam
                    next_theta=F(step(xx))/(lam*F(3,2))
                    drop+=1/theta-1/next_theta
                    delta+=F(2*q,xx*(3*xx+1))
                require(delta/F(2**n)==6*drop,('loss fiber identity',n,m))
                loss_count+=1
    fixed=[]
    for original in (27,31):
        anchor=step(original)
        for H in (22,55,120,400,2000):
            x,lam=source_test(anchor,H-1)
            r,q=2,3
            y=anchor
            for _ in range(H-1):
                bit=y%2
                lift=int(r%2!=bit)
                r=step(r+lift*q)
                q*=3 if bit else 1
                y=step(y)
            require(r==x==y,('fixed original terminal',original,H))
            fixed.append(dict(original=original,anchor=anchor,H=H,x=x))
    for H in (10,22,55,120):
        original=2**H-1
        x=original
        for j in range(H):
            require(x%2==1,('all-odd input',H,j))
            x=step(x)
        require(x==3**H-1,('moving all-odd terminal',H))
    # The integral source relation also tests the coefficient exponent in
    # the low-temperature loss bound on distinct prefixes.
    prefix_terms=0
    for m in (1,2,5,27,31,703,10087):
        x=m
        lam=F(1)
        seen=set()
        while x not in seen:
            seen.add(x)
            theta=F(x)/lam
            if x%2:
                nl=lam*F(3,2)
                nx=step(x)
                drop=1/theta-nl/F(nx)
                require(drop==lam/F(x*(3*x+1))>0,('positive same-source loss',m,x))
                # [lambda^(1/80)*drop / (x^(-79/80)/(3m^(81/80)))]^80 <=1.
                require(lam*drop**80*3**80*m**81*x**79<=1,('weighted loss upper',m,x))
                prefix_terms+=1
            else:
                nl=lam/2
                nx=step(x)
            x,lam=nx,nl
    # Actual equal-conductor endpoint sets, not arbitrary countermodels.
    by_depth={n:{(r,q) for r,q,m,P,h in tree(n)} for n in (4,5)}
    require({(2,9),(20,81)}<=by_depth[4],'high crossing domain')
    require(F(2,9)<F(20,81) and F(17,27)>F(152,243),'high crossing')
    require({(1,9),(10,81)}<=by_depth[5],'low crossing domain')
    require(F(1,9)<F(10,81) and F(2,27)>F(5,81),'low crossing')
    # Check the fair two-child cumulative bound before integrating it.
    # Work with doubled masses so every jump is an integer.
    transport_checks=0
    for n in range(1,9):
        for k in range(n):
            events=defaultdict(lambda:[0,0,0])
            for r,q,m,P,h in tree(n):
                mu=(comb(h,k) if h>=k else 0)*(2*h-n-k)
                alpha=F(r,q)
                low,high=alpha/2,(alpha+1)/2
                ephase=high if r%2 else low
                obase=low if r%2 else high
                ophase=obase+F(1,6*q)
                events[ephase][0]+=mu
                events[ophase][0]+=mu
                events[low][1]+=mu
                events[high][1]+=mu
                events[obase][2]+=max(-mu,0)
                events[ophase][2]-=max(-mu,0)
            actual=ideal=repair=0
            for x,(da,di,dr) in sorted(events.items()):
                actual+=da
                ideal+=di
                repair+=dr
                require(max(actual,0)<=max(ideal,0)+repair,('fair current repair',n,k,str(x)))
                transport_checks+=1
            require(actual==ideal==repair==0,('fair current terminal boundary',n,k))
    # A uniform atomic bound on the biased branch forcing is false on
    # the ordinary source 2 itself: (EO)^h E ends at (1,3^(h+1)).
    for h in (1,2,4,8,16,32):
        q=3**(h+1)
        require(F(3*q,4)-F(3,2)>=F(q,2),'atomic biased forcing lower')
    # First two time rows of the positive three-map repeated-control orbit.
    x=5
    lam=F(1)
    for _ in range(3):
        lam*=F(3,2) if x%2 else F(1,2)
        x=step(x,sign=-1)
    require(x==5 and lam==F(9,8),'minus cycle')
    minus_G4=F(3,2)*F(15,14)**4*F(3,2)*F(21,20)**4*F(1,2)
    require(minus_G4==F(9,8)**5>1,'minus cocycle growth')
    # Fair fifth-map arithmetic mean exceeds the geometric mean,
    # which already exceeds one: sqrt(5)/2>1.
    require(F(5,4)>1,'five fair lower bound')
    return dict(root_phase_tests=phase_count,finite_loss_fibers=loss_count,
                fixed_originals=fixed,distinct_prefix_loss_terms=prefix_terms,
                fair_transport_cumulative_checks=transport_checks,
                crossings={'high':['2/9','20/81','17/27','152/243'],
                           'low':['1/9','10/81','2/27','5/81']},
                minus_cycle_multiplier='9/8',minus_h_fourth_growth=str(minus_G4))


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
