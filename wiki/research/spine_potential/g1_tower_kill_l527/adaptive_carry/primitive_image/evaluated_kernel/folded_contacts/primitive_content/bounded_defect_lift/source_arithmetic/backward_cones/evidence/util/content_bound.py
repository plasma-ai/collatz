"""Exact all-prime content upper bounds from the leading divisor and values.

For critical a=1 pencils, six-free content divides F_N. For each factor
delta_j=3^(32j)-2^(40j), compute full-head determinants modulo delta_j.
Gcd one with a value eliminates every prime of that factor without factoring.
Unit row/column factors, and denominators with only primes 2 and 3, preserve
the test. No extrapolation from the tested orders is made.
"""
import argparse
import json
import math
import time
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)
from flint import fmpz, fmpz_mat


def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def build_blocks(maxk):
    # Literal complete blocks after 1110. The divided fifth is an integer.
    blocks=[]
    for i in range(2*maxk):
        d=7+5*i+i.bit_count()%2
        h=5+i
        slope=3**(d+3*h)
        deposit=27**h*(3**d-2**d)+2**(d+1)*23*((32**h-27**h)//5)
        blocks.append((d+1+5*h,slope,deposit))
    return blocks


def heads_mod(maxk,mod,blocks):
    carry,odds,t=19,3,4
    heads=[(carry+2**t)%mod]
    for i,(length,slope,deposit) in enumerate(blocks):
        carry=(slope*carry+pow(2,t,mod)*deposit)%mod
        # slope is exactly 3^(d+3h); avoid logarithms.
        d=7+5*i+i.bit_count()%2
        h=5+i
        odds+=d+3*h
        t+=length
        if i%2:
            k=(i+1)//2
            b=16*k*k+37*k
            require(odds==b+3,"complete prefix odd count")
            require(t==20*k*k+57*k+4,"complete prefix length")
            heads.append((carry+pow(2,t,mod))*pow(pow(3,b,mod),-1,mod)%mod)
    require(len(heads)==maxk+1,"all original heads included")
    return heads


def run_order(N):
    start=time.monotonic()
    maxk=2*N-1
    blocks=build_blocks(maxk)
    rows=[]
    for j in range(1,N):
        mod=3**(32*j)-2**(40*j)
        require(math.gcd(mod,6)==1,"six-free leading factor")
        heads=heads_mod(maxk,mod,blocks)
        lam=pow(3,32,mod)*pow(pow(2,40,mod),-1,mod)%mod
        # Divide the Gaussian rows/columns by their 2,3-units to use lam^(ij).
        weights=[[pow(lam,i*k,mod) for k in range(N)] for i in range(N)]
        remaining=mod
        evaluations=[]
        for x in (0,1,2,3):
            matrix=fmpz_mat(N,N,[(weights[i][k]*(27*x+heads[1+i+k]))%mod
                                  for i in range(N) for k in range(N)])
            determinant=matrix.det()
            rem=int(determinant%mod)
            before=remaining
            remaining=math.gcd(remaining,rem)
            evaluations.append(dict(x=x,determinant_mod=str(rem),gcd=str(remaining)))
            if remaining==1:
                break
        rows.append(dict(j=j,modulus=str(mod),remaining=str(remaining),evaluations=evaluations))
        print(json.dumps(dict(N=N,j=j,remaining=str(remaining),seconds=time.monotonic()-start)),flush=True)
    result=dict(N=N,all_prime_content_one=all(row['remaining']=='1' for row in rows),
                rows=rows,seconds=time.monotonic()-start)
    OUTPUT.joinpath(f'content_bound_N{N}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('orders',nargs='+',type=int)
    args=parser.parse_args()
    for order in args.orders:
        run_order(order)
