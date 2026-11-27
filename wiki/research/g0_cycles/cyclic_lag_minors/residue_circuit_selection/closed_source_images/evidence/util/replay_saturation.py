"""Search-independent author replay of raw shifted-span witnesses, without either search.

This checks actual rows, the complete class, gcd-of-minors index, native
localization lifts, two independent strict forms and changed-forcing floors.
It is author replay, not an independent verification tier.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
ROOT=HERE
while not (ROOT/"pyproject.toml").exists():ROOT=ROOT.parent
data=json.loads((ROOT/"wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/assets/sources.json").read_text())
words={name:w for name,w,mu,c in data["sources"]}
words.update({"long trial "+str(r["trial"]):r["word"] for r in data["long"]})
seed={r["name"]:r for r in json.loads((ASSETS / "shift_templates.json").read_text())["sources"]}

def native(n):
    n=abs(n)
    require((n), 'exact obligation at line 24')
    answer=1
    for p in (2,3):
        while n%p==0:n//=p;answer*=p
    return answer

def det(u,v):return u[0]*v[1]-u[1]*v[0]

count=0
for rec in json.loads((ASSETS / "shift_saturation.json").read_text())["sources"]:
    w=words[rec["name"]];cut=rec["source_rotation"]
    w=w[cut:]+w[:cut]
    bits=[]
    for exponent in w:bits.extend([1]+[0]*(exponent-1))
    S=B=0
    for exponent in w:S=3*S+2**B;B+=exponent
    source=F(S,2**B-3**len(w));q=source.denominator
    require((math.gcd(q,6)==1), 'exact obligation at line 41')
    L,R=rec["full_window"]
    # Reconstruct two independent root congruences directly from the bits.
    a,b=1,0
    for j in range(R):
        if bits[j%len(bits)]:a,b=3*a,3*b+2**j
    q2=2**R;r2=(-b*pow(a,-1,q2))%q2
    a,b=1,0
    for j in range(-L):
        if bits[(L+j)%len(bits)]:a,b=3*a,3*b+2**j
    q3=a;r3=(b*pow(2**(-L),-1,q3))%q3
    Q=q2*q3
    r=(r2+q2*((r3-r2)*pow(q2,-1,q3)%q3))%Q
    require(([str(r),str(Q)]==rec["class"]), 'exact obligation at line 54')
    require(((source.numerator-r*source.denominator)%Q==0), 'exact obligation at line 55')
    rows={0:(F(1),F(0))}
    for i in range(R):
        a,b=rows[i];p=bits[i%len(bits)]
        rows[i+1]=((1+2*p)*a/2,((1+2*p)*b+p)/2)
    for i in range(-1,L-1,-1):
        a,b=rows[i+1];p=bits[i%len(bits)]
        rows[i]=(2*a/(1+2*p),(2*b-p)/(1+2*p))
    lo,hi=map(F,rec["paid_interval"])
    require((lo<source<hi), 'exact obligation at line 64')
    m=r+Q*math.floor((lo-r)/Q)
    base_coeff={i:c for i,c in seed[rec["name"]]["support"]}
    vectors=[]
    for s in range(9):
        a=sum(c*rows[i+s][0] for i,c in base_coeff.items())
        b=sum(c*rows[i+s][1] for i,c in base_coeff.items())
        vv=(a*m+b,a*(m+Q)+b)
        require((all(v.denominator==1 for v in vv)), 'exact obligation at line 72')
        vectors.append(tuple(int(v) for v in vv))
    I=math.gcd(*(det(a,b) for j,a in enumerate(vectors) for b in vectors[j+1:]))
    J=I//native(I)
    require((str(I)==rec["original_index"] and str(J)==rec["nonnative_index"]), 'exact obligation at line 76')
    basis=[]
    for bv,coeff in rec["basis"]:
        bv=tuple(map(int,bv));coeff=list(map(F,coeff))
        require((all(c.denominator==native(c.denominator) for c in coeff)), 'exact obligation at line 80')
        require((all(sum(c*vectors[j][i] for j,c in enumerate(coeff))==bv[i] for i in (0,1))), 'exact obligation at line 81')
        basis.append(bv)
    require((abs(det(*basis))==J), 'exact obligation at line 83')
    polys=[]
    for key in ("F_witness","G_witness"):
        witness=rec[key]
        expanded={}
        for s,c in enumerate(map(int,witness["shift_coefficients"])):
            for i,b in base_coeff.items():expanded[i+s]=expanded.get(i+s,0)+c*b
        expanded={i:c for i,c in expanded.items() if c}
        require((sorted(expanded.items())==[(i,int(c)) for i,c in witness["label_coefficients"]]), 'exact obligation at line 91')
        require((sum(expanded.values())==0), 'exact obligation at line 92')
        a=sum(c*rows[i][0] for i,c in expanded.items())
        b=sum(c*rows[i][1] for i,c in expanded.items())
        require(([str(a),str(b)]==witness["affine_row"]), 'exact obligation at line 95')
        image=(a*r+b,a*Q)
        require((all(x.denominator==1 for x in image)), 'exact obligation at line 97')
        M=native(math.gcd(*(int(x) for x in image)))
        H=max(abs(a*lo+b),abs(a*hi+b))
        require((str(M)==witness["divisor"] and H<M and str(H/M)==witness["bound"]), 'exact obligation at line 100')
        val=a*source+b
        require((str(val)==witness["source_value"]), 'exact obligation at line 102')
        denominator=int(witness["native_lift"])
        require((native(denominator)==denominator), 'exact obligation at line 104')
        require((((a*m+b)/denominator).denominator==1), 'exact obligation at line 105')
        require((((a*(m+Q)+b)/denominator).denominator==1), 'exact obligation at line 106')
        rq=q*r%Q
        cimage=(a*rq+q*b,a*Q)
        require((all(x.denominator==1 for x in cimage)), 'exact obligation at line 109')
        require((native(math.gcd(*(int(x) for x in cimage)))==M), 'exact obligation at line 110')
        require((q*H>=M and (q*val).denominator==1), 'exact obligation at line 111')
        if val:require((abs(q*val)>=native(int(q*val))), 'exact obligation at line 112')
        polys.append((a,b))
    require((det(*polys) and str(det(*polys))==rec["joint_affine_determinant"]), 'exact obligation at line 114')
    count+=1
require((count==5), 'exact obligation at line 116')
print("PASS search-independent author raw-witness replay on all five sources, including every native index and clearing charge")
