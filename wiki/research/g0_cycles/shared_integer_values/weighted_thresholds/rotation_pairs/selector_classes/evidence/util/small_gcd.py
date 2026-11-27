"""First tests in the d=2,3 residue patterns left by the high-gcd proof."""
from math import gcd
from random import Random
from fractions import Fraction as F
import json
from .diagnostics import nums, core, primitive, require


def run():
    rng=Random(10348)
    reports=[]
    for d in (2,3):
        seen=set()
        qualified=0
        over_three_descents=0
        worst=F(0)
        worst_word=None
        for _ in range(6000):
            n=rng.randrange(3,22)
            k=n*d
            s=rng.choice([j for j in range(1,n) if gcd(j,n)==1])
            h=d*s
            delta=[0]*(k+1)
            if d==3:
                val=rng.choice([-1,1])
                for r in range(d):
                    i=rng.choice([j for j in range(1,k) if j%d==r])
                    delta[i]=val
            else:
                r=rng.randrange(2)
                ii=rng.sample([j for j in range(1,k) if j%2==r],2)
                jj=rng.choice([j for j in range(1,k) if j%2!=r])
                vals=rng.choice([(1,1),(1,2),(2,1),(-1,-1),(-1,-2),(-2,-1)])
                delta[ii[0]],delta[ii[1]]=vals
                delta[jj]=sum(vals)
            diff=[delta[i+1]-delta[i] for i in range(k)]
            w=[None]*k
            for r in range(d):
                orbit=[]
                i=r
                value=0
                for _ in range(n):
                    w[i]=value
                    orbit.append(i)
                    value-=diff[i]
                    i=(i+h)%k
                require(i==r and value==0,'coset consistency')
                lift=1-min(w[j] for j in orbit)
                for j in orbit:
                    w[j]+=lift
            key=tuple(w)
            if key in seen:
                continue
            seen.add(key)
            if not primitive(w):
                continue
            dd,ns=nums(w)
            if dd<=0 or min(ns)<=dd:
                continue
            p=q=0
            count=0
            for j in range(k-1):
                p+=w[j]
                q+=w[(h+j)%k]
                count+=p!=q
            require(count==3,'three-cut witness')
            qualified+=1
            over_three_descents+=sum(x>=2 for x in w)>3
            best=min(core(ns[i]-ns[j]) for i in range(k) for j in range(i))
            require(best<dd,'selector counterexample '+str(w))
            ratio=F(best,dd)
            if ratio>worst:
                worst,worst_word=ratio,w
        reports.append({'gcd':d,'generated':6000,'distinct':len(seen),
                        'qualified':qualified,'qualified_with_more_than_three_descents':over_three_descents,
                        'maximum_minimum_core':str(worst),'maximizing_word':worst_word})
    return reports


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
