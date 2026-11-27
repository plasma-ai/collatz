"""Exact first tests of canonical record-window transport and critical pricing."""
from pathlib import Path
from fractions import Fraction
import json

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS=0

def check(ok,label):
    global CHECKS
    CHECKS+=1
    if not ok: raise AssertionError(label)

def v2(n):
    check(n!=0,'nonzero valuation input')
    return (abs(n)&-abs(n)).bit_length()-1

def least_offset(M,a,K):
    return (2**K-3**a*M) % 2**(K+1)

def signed_offset(M,a,K):
    c=least_offset(M,a,K)
    return c if c<2**K else c-2**(K+1)

def score(a,K,c):
    e=2*K-a
    return Fraction(2**e,c*c) if e>=0 else Fraction(1,2**(-e)*c*c)

def actual_prefixes(seed,steps):
    d=v2(seed+1)
    source=(seed+1)//2**d
    x=seed
    D=K=A=0
    rows=[]
    for j in range(steps):
        d=v2(x+1)
        M=(x+1)//2**d
        even=3**d*M-1
        g=v2(even)
        x=even//2**g
        d1=v2(x+1)
        M1=(x+1)//2**d1
        A=3**d*A+2**K*(2**g-1)
        D+=d
        K+=g+d1
        check(2**K*M1==3**D*source+A,'composed original-bank equality')
        rows.append((source,M1,D,K,A))
    return rows

def test_prefix(prefix):
    M,M1,D,K,A=prefix
    count=0
    strong=0
    signed=0
    for a in range(9):
        for k in range(1,18):
            c=least_offset(M1,a,k)
            C=3**a*A+2**K*c
            E,L=D+a,K+k
            bar=C % 2**(L+1)
            original=least_offset(M,E,L)
            check(bar==original,'canonical query-window identity')
            check(v2(3**E*M+bar)==L,'exact original valuation')
            inverse=least_offset(M1,E-D,L-K)
            check(inverse==c,'exact converse for all local records')
            # The original query is independent of the chosen factorization.
            count+=1
            strong+=score(E,L,bar)>4
            r=signed_offset(M,E,L)
            check(r%2 and r and v2(3**E*M+r)==L,'centered signed record stays nonzero')
            signed+=score(E,L,r)>4
    return {'D':D,'K':K,'bank':M1,'queries':count,
            'positive_strong':strong,'signed_strong':signed}

def log_lift(N):
    # 9 generates 1+8Z modulo 2^N. Lift 9^b=-7 one bit at a time.
    b=0
    for n in range(3,N):
        if (pow(9,b,2**(n+1))+7) % 2**(n+1):
            b+=2**(n-3)
        check((pow(9,b,2**(n+1))+7) % 2**(n+1)==0,'binary lift of exponent')
    check(0<=b<2**(N-3),'least exponent range')
    a=2*b
    check(a>0 and a<2**(N-2),'positive exponent bound')
    check((pow(3,a,2**N)+7) % 2**N==0,'large precision at fixed positive offset')
    return a

def main():
    rows=[]
    for seed in (7,13,27,31,63,127):
        rows.append({'seed':seed,'prefixes':[test_prefix(t) for t in actual_prefixes(seed,8)]})
    critical=[]
    for N in (4,8,12,16,24,32,48,64,96,128,192,256):
        a=log_lift(N)
        # No expansion of 3^a: modular exponentiation is the fast exact test.
        # At kappa=1/2 and logarithmic penalty, quality lower bound diverges.
        check(2**(2*N)>49*a,'subcritical logarithmic score already positive')
        critical.append({'N':N,'a':a,'bit_length_a':a.bit_length()})
    out={'checks':CHECKS,'prefix_rows':rows,'positive_offset_lifts':critical,
         'scope':'All displayed transport queries are finite exact checks. The positive-offset lift verifies precision at least N without constructing 3^a. Infinite claims use the written induction and inequality.'}
    (BASE/'canonical_window_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'seeds':len(rows),'lifts':len(critical)}))

if __name__=='__main__': main()
