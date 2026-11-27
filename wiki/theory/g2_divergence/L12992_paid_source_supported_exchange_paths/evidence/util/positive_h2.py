"""Positive full-H2 finite-minimum controls, encoded by small exact parameters.

Choose h with 2^h=-5 mod3^(2k). Then
 n=2^(3k)*(2^h+5)/3^(2k)-5
follows (110)^k to2^h and then reaches1. No source is declared divergent.
The tail's full run bound is exact, without iterating a huge power of two.
"""
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'assets'


def need(p,msg):
    if not p:
        raise AssertionError(msg)


def exponent(k):
    # Lift the discrete logarithm of -5 under the generator2 modulo3^a.
    # At modulus3 its exponent is0 modulo2. Each lift tests all3 possibilities.
    h,order,modulus=0,2,3
    for _ in range(1,2*k):
        newmod=3*modulus
        lifts=[h+j*order for j in range(3) if (pow(2,h+j*order,newmod)+5)%newmod==0]
        need(len(lifts)==1,'unique ternary lift')
        h=lifts[0]
        order*=3
        modulus=newmod
    need(h>=2 and (pow(2,h,modulus)+5)%modulus==0,'exact endpoint congruence')
    return h


def screen(k):
    h=exponent(k)
    need((2**h+5)%3**(2*k)==0,'integral positive source')
    n=2**(3*k)*((2**h+5)//3**(2*k))-5
    need(n>=2**(3*k)-5 and n>=3,'source grows with prefix')
    x=n
    min_seen=x
    max_run=0
    run=0
    for t in range(3*k):
        need(x%2==[1,1,0][t%3],'actual prescribed parity, not a changing lift')
        if x%2:
            run+=1; max_run=max(max_run,run)
            x=(3*x+1)//2
        else:
            run=0; x//=2
        min_seen=min(min_seen,x)
        need(x>=n,'actual source remains its prefix minimum')
    need(x==2**h and min_seen==n and max_run==2,'exact power-two endpoint')
    b=n.bit_length()-1
    first=3*k+h-b
    need(2**b<n<2**(b+1) and h>b,'exact first subsequent descent')
    # All prefix runs <=2 and the power-two tail followed by1,2 has runs <=1.
    # At the source v2(n+1)=2, hence full D(n)=6 exactly; all later D<=6.
    need((n+1)%4==0 and (n+1)%8!=0,'source run gives full depth exactly6')
    return dict(k=k,h=h,source_formula='2^(3k)*(2^h+5)/3^(2k)-5',
                source=n if n.bit_length()<200 else None,source_bits=n.bit_length(),
                increasing_block_boundaries=k,prefix_minimum_clocks=3*k,
                first_descent=first,full_depth=6,all_future_depths_at_most=6)
