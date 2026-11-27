"""Re-derive three nonuniform cubic certificates from their local rows.

No cached success or full-period nonintegrality is a premise.  Context
residues, fixed divisors, determinant identities, positive nonvanishing,
height ceilings, and literal forcing clearings are checked separately.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from common import cycle_of, rotate_to_min, req
from common import fixtures, norm

HERE=Path(__file__).resolve().parent
CASES={
    "306": {
        "past":[2,1,5,2],
        "future":[1,1,1,1,1,2,1,1,1,1,2,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,2,3],
        "matrix":[[(6,9),(5,3),(-1,2)],[(9,1),(7,1),(0,1)],[(17,1),(15,1),(8,1)]],
        "a":16133587,"b":18047123,"den":524288,"factor":-5,
        "v2":14,"v3":4,"green_row_col_factor3":1507,
    },
    "modified306": {
        "past":[3,1,1,2,2,2,4,4,1,2,4,2],
        "future":[1,1,1,1,1,2,1,1,1,1,2],
        "matrix":[[(1,1),(0,1),(-3,1)],[(5,1),(4,1),(-1,36)],[(9,1),(8,1),(1,81)]],
        "a":366439,"b":448295,"den":3072,"factor":1,
        "v2":3,"v3":11,"green_row_col_factor3":908,
    },
    "third306": {
        "past":[1,1,2,2,3,2],
        "future":[1,1,2,1,2,1,1,1,2,2,1,1,2,1,2,1],
        "matrix":[[(10,2),(8,1),(3,1)],[(12,1),(10,2),(5,1)],[(13,2),(10,3),(6,1)]],
        "a":2005,"b":7181,"den":131072,"factor":27,
        "v2":6,"v3":6,"green_row_col_factor3":1810,
    },
}


def translate(word):
    s=e=0
    for z in word:s=3*s+(1<<e);e+=z
    return e,s


def context(past,future):
    ef,sf=translate(future);ep,sp=translate(past)
    m2,m3=2**(ef+1),3**len(past)
    r2=((2**ef-sf)*pow(3**len(future),-1,m2))%m2
    r3=(sp*pow(2**ep,-1,m3))%m3
    r=r2+m2*((r3-r2)*pow(m2,-1,m3)%m3)
    return r,m2*m3,ef,ep


def local_labels(m,c,past,future):
    x={0:m}
    for i,e in enumerate(future):x[i+1]=(3*x[i]+c)/2**e
    for j,e in enumerate(reversed(past),1):x[-j]=(2**e*x[-j+1]-c)/3
    return x


def determinant(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
            -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))


def test_case(name,word):
    import sympy as sp
    z=CASES[name];word,m=rotate_to_min(list(word))
    past,future=z["past"],z["future"]
    req(word[-len(past):]==past and word[:len(future)]==future,"declared cyclic contexts")
    a,b,den,factor=z["a"],z["b"],z["den"],z["factor"]
    mm,cc=sp.symbols("m c")
    sx=local_labels(mm,cc,past,future)
    matrix=sp.Matrix([[s*sx[i]for i,s in row]for row in z["matrix"]])
    leading=matrix.applyfunc(lambda entry: sp.expand(entry).coeff(mm))
    req(leading.rank()==1,"rank-one source coefficient matrix")
    raw=sp.factor(matrix.det())
    req(sp.expand(raw-factor*cc**2*(a*mm+b*cc)/den)==0,"literal homogeneous cubic identity")
    # The omitted factor 5 in the first case is paid by its exact global content.
    r,delta,ef,ep=context(past,future)
    value_at_r=F(a*r+b,den);step=F(a*delta,den)
    req(value_at_r.denominator==step.denominator==1,"integer affine polynomial on context")
    full_divisor=gcd(value_at_r.numerator,step.numerator)
    wanted=2**z["v2"]*3**z["v3"]
    req(full_divisor==wanted,"full fixed divisor, not just sampled values")
    cap=F(den*wanted-b,a)
    req(a>0 and b>0 and cap>m>0,"positive nonzero and strict height ceiling")
    val=F(a*m+b,den)
    req(0<norm(val)<=abs(val)/wanted<1,"strict source-conditioned certificate")
    # Check ordinary open representatives, including native changed forcings.
    for c in (1,-1,5,7,19):
        for t in (0,1):
            start=F((c*r)%delta+(t+2)*delta)
            x=local_labels(start,F(c),past,future)
            req(all(v.denominator==1 and v.numerator%2 for v in x.values()),"ordinary odd local realization")
            det=determinant([[s*x[i]for i,s in row]for row in z["matrix"]])
            req(det==factor*c*c*F(a*start+b*c,den),"native local cubic forcing")
            req(det.denominator==1 and (det==0 or norm(det)>=1),"ordinary local floor")
    # One actual closed unit rational source, literally cleared by its q.
    q=m.denominator
    source=local_labels(m,F(1),past,future)
    raw_value=determinant([[s*source[i]for i,s in row]for row in z["matrix"]])
    cleared=local_labels(q*m,F(q),past,future)
    raw_clear=determinant([[s*cleared[i]for i,s in row]for row in z["matrix"]])
    req(all(v.denominator==1 for v in cleared.values()),"all cleared source labels integral")
    req(raw_clear==q**3*raw_value and raw_clear.denominator==1,"raw degree-three clearing")
    req(norm(raw_clear)==q**3*norm(raw_value)>=1,"raw clearing norm charge")
    # Bound every cubic coefficient without suppressing the row/column index.
    monomial_l1=sum(abs(z["matrix"][0][p[0]][1]*z["matrix"][1][p[1]][1]*z["matrix"][2][p[2]][1])
                    for p in __import__('itertools').permutations(range(3)))
    return z|{"root":m,"r":r,"Delta":delta,"future_weight":ef,"past_weight":ep,
              "value_at_r":value_at_r,"step":step,"full_fixed_divisor":full_divisor,
              "height_cap":cap,"height_cap_decimal":float(cap),"norm":norm(val),
              "raw_norm":norm(raw_value),"raw_degree":3,"coefficient_l1_bound":monomial_l1,
              "q":q,"cleared_norm":norm(raw_clear)}


def reversal_sum_counterexample():
    word=[1,1,2,4,3]
    d,s,x=cycle_of(word)
    dr,sr,y=cycle_of(word[::-1])
    req(sum(x)==sum(y)==5,"integral reversal-invariant sum")
    req(x[0].denominator==19 and y[0].denominator==95,"sum does not imply integral root")
    return {"word":word,"D":d,"S":s,"labels":x,"reversed_S":sr,"reversed_labels":y,"sum":5}
