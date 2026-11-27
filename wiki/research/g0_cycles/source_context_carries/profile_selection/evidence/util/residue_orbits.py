"""Exact projective residue-class diagnostics on supplied calibration targets.

Targets below are diagnosis inputs, never inputs to either constructor.
The finite group calculation certifies which classes common halving can reach.
"""
from math import gcd,isqrt
from pathlib import Path
import json
from triple_spans import source,charge,require,ASSETS

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def trial_prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def order_certificate(c,order,factors):
    product=1
    for p,e in factors.items():
        require(trial_prime(p),'prime order factor')
        product*=p**e
    require(product==order and pow(2,order,c)==1,'order exponent')
    require(all(pow(2,order//p,c)!=1 for p in factors),'exact order')


def log_solver(c,order):
    width=isqrt(order)+1
    baby={}
    x=1
    for j in range(width):
        baby.setdefault(x,j)
        x=x*2%c
    giant=pow(pow(2,width,c),-1,c)
    def solve(value):
        x=value%c
        for i in range(width+1):
            if x in baby:
                ans=i*width+baby[x]
                if ans<order:
                    require(pow(2,ans,c)==value%c,'discrete-log witness')
                    return ans
            x=x*giant%c
        return None
    return solve


def main():
    c=50480223258439
    order=2239741056
    factors={2:7,3:1,7:1,83:1,10039:1}
    order_certificate(c,order,factors)
    logs=log_solver(c,order)
    result=[]
    for record in json.loads((ASSETS/'profiles.json').read_text()):
        if record['name'] not in ('bad40','relation40'):
            continue
        word,xs,forcing,d=source(record['word'])
        require(word==record['word'] and forcing==c,'calibration alignment')
        hs=record['profile']
        rho,a=0,0
        for e,h in zip(word,hs):
            rho=3*rho+(1<<a)*((1<<h)-1)
            a+=e
        require(c*rho%d==0,'full native admission')
        u=[c*rho//d]
        for e,h in zip(word,hs):
            numerator=3*u[-1]+c*((1<<h)-1)
            require(numerator%(1<<e)==0,'carry integrality')
            u.append(numerator>>e)
        require(u.pop()==u[0],'carry closure')
        ys=[(x+v)>>h for x,v,h in zip(xs,u,hs)]
        f=[e+hs[(i+1)%len(hs)]-hs[i] for i,e in enumerate(word)]
        require(charge(f,ys,3)==[c]*len(word),'target recurrence')
        q=u[0]*pow(xs[0],-1,c)%c
        t=(q+1)%c
        require(all((v-q*x)%c==0 for x,v in zip(xs,u)),'source-mode residue')
        require(gcd(t,c)==gcd(*ys),'target common factor')
        seeds=sorted({0,1,2,c-1,c-2,pow(2,-1,c),pow(3,-1,c)})
        memberships=[]
        for seed in seeds:
            start=(seed+1)%c
            if gcd(start,c)!=1:
                memberships.append({'seed_class':seed,'reachable':False,'reason':'different common factor'})
                continue
            ratio=t*pow(start,-1,c)%c
            exponent=logs(ratio)
            memberships.append({'seed_class':seed,'reachable':exponent is not None,'power_exponent':exponent})
        result.append({'name':record['name'],'forcing':c,'order_of_two':order,
                       'target_minimum':min(ys),'target_class':q,'target_class_plus_one':t,
                       'memberships':memberships})
    (HERE/'residue_orbits.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
