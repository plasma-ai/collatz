"""Separate integer/Fraction certificate replay; no independent review is implied."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json,sys

sys.set_int_max_str_digits(0)

def replay(path, check):
    data=json.loads(path.read_text())
    a,eta,n,N,e=(data[key] for key in ('a','eta','n','N','e'))
    Y=int(data['Y']);bits=list(map(int,data['parity_prefix']))
    P=list(map(int,data['P']))
    check((a,eta,n,N,e,Y)==(3,1,181,289,353,2**89),'declared retained finite case')
    check(len(P)==n+1 and len(bits)>=e and set(bits)<={0,1},'complete input domain and coverage')
    f=[0]*(N+2);m=j=0;last_complete=-1
    for bit in bits:
        if bit:
            last_complete=m;m+=1
            if m>N+1:break
        else:
            f[m]+=eta*2**j;j+=1
    check(last_complete>=N+1,'entire source prefix retained')
    check(f==list(map(int,data['source'])),'source recomputed from parity prefix')
    pf=[sum(P[l]*f[t-l] for l in range(min(t,n)+1)) for t in range(N)]
    check(not any(pf[n+1:]),'integer polynomial contact')
    raw=[sum(P[l]*2**l*a**(n-l) for l in range(n+1)),
         sum(pf[t]*2**t*a**(n-t) for t in range(n+1))]
    check(raw==list(map(int,data['image'])),'integer image')
    g=gcd(*raw)
    check(g==int(data['complete_gcd']),'complete endpoint gcd')
    check(g.bit_length()==8363,'declared complete gcd size')
    w=[v//g for v in raw]
    check(w==list(map(int,data['primitive'])) and gcd(*w)==1,'complete primitive image')
    check(w[0]%a==0 and w[1]%a!=0,'primitive actual-root guard')
    norm=F(sum(abs(P[l])*2**l*a**(n-l) for l in range(n+1)),g)
    price=abs(Y)+sum(abs(F(f[t]*2**t,a**t)) for t in range(n+1))
    check(norm==F(data['normalized_source_norm']),'all coefficient payments')
    check(price==F(data['source_price']),'entire original-bank source price')
    carry=0;odds=0
    for t,bit in enumerate(bits[:e]):
        if bit:carry=a*carry+eta*2**t;odds+=1
    rho_x=-carry*pow(a**odds,-1,2**e)%2**e
    rho=((a-2)*rho_x+eta)%2**e
    check(rho==int(data['rho']),'independent source precision')
    effective=data['effective_precision']
    check(effective==352 and 0<effective<=e,'declared primitive precision scope')
    check((w[0]*rho+w[1])%2**effective==0,'primitive source congruence')
    value=w[0]*Y+w[1]
    check(value!=0 and abs(value)<=norm*price,'root escape and full real bound')
    check(norm*price*2**70<2**effective,'strict seventy-bit paid margin')
    check((Y-rho)%2**effective!=0,'formal bank is arithmetically incompatible')
    print(json.dumps(dict(n=n,N=N,e=e,effective=effective,
                          coefficient_count=len(P),complete_gcd_bits=g.bit_length())))

    return data
