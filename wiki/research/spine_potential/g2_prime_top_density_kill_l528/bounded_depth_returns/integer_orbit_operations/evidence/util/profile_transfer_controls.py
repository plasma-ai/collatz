"""Exact adjacent-depth and cousin-map controls for the profile repair."""

from fractions import Fraction
from pathlib import Path
import json

from profile_descent import need

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'


def deposit(d,k):
    return 3**d+2**k*3**(d-k)-2**(d+1)


def main():
    adjacent=[]
    for d in range(1,13):
        input1=3**d-2**d
        input2=3**(d+1)-2**(d+1)
        coefficient1=2**(d+1)-3**d
        coefficient2=2**(d+2)-3**(d+1)
        determinant=input1*coefficient2-input2*coefficient1
        candidates=[]
        for k in range(d+1):
            for ell in range(d+2):
                first,second=deposit(d,k),deposit(d+1,ell)
                alpha=Fraction(first*coefficient2-second*coefficient1,determinant)
                beta=Fraction(input1*second-input2*first,determinant)
                need(alpha*input1+beta*coefficient1==first and
                     alpha*input2+beta*coefficient2==second,'exact two-profile affine identity')
                if alpha>0:
                    candidates.append((alpha,beta,k,ell))
        smallest=min(candidates)
        expected=Fraction(1) if d==1 else Fraction(17,36) if d==2 else 2*Fraction(2,3)**d
        need(smallest[0]==expected,'adjacent-depth positive slope minimum')
        prefix_cost=smallest[0]*Fraction(3**(d+1),2**(d+2))
        if d>=3:
            need(prefix_cost==Fraction(3,2),'larger adjacent depths do not pay worst first block')
        adjacent.append(dict(depths=[d,d+1],minimum_alpha=str(smallest[0]),
                             beta=str(smallest[1]),even_positions=smallest[2:],
                             worst_first_clock=str(prefix_cost)))
    # Realize the same finite parity pattern for the quinary map, without
    # assuming any infinite quinary orbit or its convergence/divergence.
    depths=[2,3,2,3]
    bits=[b for d in depths for b in [1]*d+[0]]
    c=0
    for i,b in enumerate(bits):
        c=5*c+2**i if b else c
    modulus=2**len(bits)
    seed=-c*pow(5**sum(bits),-1,modulus)%modulus or modulus
    x=seed
    for b in bits[:3]:
        need(x%2==b,'quinary finite prefix')
        x=(5*x+1)//2 if b else x//2
    proposed=Fraction(17*x-95,36)
    need(proposed.denominator!=1,'ternary source congruence fails in the quinary control')
    signed=Fraction(17*5-95,36)
    need(signed.denominator!=1,'same formula does not send the signed5-cycle to integers')
    result=dict(adjacent_depths=adjacent,quinary=dict(source=seed,first_anchor=x,
                proposed_output=str(proposed)),signed_cycle_proposed=str(signed))
    (HERE/'profile_transfer_controls.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
