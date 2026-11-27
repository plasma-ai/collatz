"""Explicit two-deletion Paley family for the universal lattice ceiling.

Prime ell=3 mod4. A is the circulant indicator of nonzero quadratic
residues. Delete shifts 1 and 4: B=A-S-S^4 is binary. Its cokernel has
at most 9 generators because (S^8+2S^5+S^4+S^2+S+c)G=cJ G,
c=(ell+1)/4. This controls the primitive denominator, not just det B.
Finite checks support the written asymptotic argument; no fixed positive
ordinary infinite source is constructed.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,log2,isqrt
import json
from flint import fmpz_mat,fmpq_mat
from ceiling_periodic import rank2,analyze,native_completion

from common import OUT,check
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def case(ell,complete=False):
    check(prime(ell) and ell%4==3,'prime 3 modulo4')
    qr={j*j%ell for j in range(1,ell)}
    a=[int(j in qr) for j in range(ell)]
    b=a[:];b[1]-=1;b[4]-=1
    check(set(b)<={0,1},'two distinct residue deletions give binary word')
    c=(ell+1)//4;r=(ell-5)//2
    # Exact cyclic polynomial identities, O(ell^2) with 0/1 inputs.
    conv=[sum(a[j]*a[(i-j)%ell] for j in range(ell)) for i in range(ell)]
    check([conv[i]+a[i] for i in range(ell)]==[c*int(i!=0) for i in range(ell)],
          'A squared plus A equals c times J minus I')
    # B(A+S+S^4+I) = cJ -(S^8+2S^5+S^4+S^2+S+cI).
    g=[0]*ell
    for j in (0,1,4):g[j]+=1
    right_factor=[a[i]+g[i] for i in range(ell)]
    product=[sum(b[j]*right_factor[(i-j)%ell] for j in range(ell)) for i in range(ell)]
    expected=[c]*ell;expected[0]-=c
    for j,m in ((1,1),(2,1),(4,1),(5,2),(8,1)):expected[j%ell]-=m
    check(product==expected,'full monic degree-eight cokernel relation')
    C=[[b[(i+j)%ell] for j in range(ell)] for i in range(ell)]
    det=abs(int(fmpz_mat(C).det()))
    check(det>0,'nonzero cyclic determinant')
    inverse=fmpq_mat(C).inv()
    column=[F(str(inverse[i,ell-1])) for i in range(ell)]
    D=lcm(*(t.denominator for t in column))
    m=[int(D*t) for t in column]
    check(gcd(*m)==1,'primitive cofactor denominator')
    check(all(sum(C[i][j]*m[i] for i in range(ell))==D*int(j==ell-1) for j in range(ell)),
          'complete exact integer image of cofactor vector')
    # Every column of the inverse is a permutation of this column.
    sorted_column=sorted(column)
    check(all(sorted(F(str(inverse[i,j])) for i in range(ell))==sorted_column for j in range(ell)),
          'one column denominator is full cokernel exponent')
    check(D**9>=det,'at most nine generators give exponent lower bound')
    norm2=sum(t*t for t in m)
    check(norm2*r*r>=D*D,'primitive cofactor norm lower bound')
    if ell>=67:
        # Square the spectral lower bound det >= r*(sqrt(ell)/4)^(ell-1).
        check(det*det*16**(ell-1)>=r*r*ell**(ell-1),'exact spectral determinant lower bound')
    oddrank=rank2(C)
    if ell>255:check(oddrank==ell,'odd determinant predicted by degree-eight relation')
    k=ell-1;N=(6*k+4)//5+1
    rec=analyze(b,m,N)
    rec.update(dict(ell=ell,weight=r,c=c,determinant=det,exponent=D,
                    mod2rank=oddrank,log2_det=log2(det),log2_exponent=log2(D),
                    primitive_l2_squared=norm2,provable_generator_count=9))
    if complete:
        rec['native_completion']=native_completion(b,N)
    print('ell',ell,'k',k,'N',N,'log2 det',round(log2(det),3),
          'log2 exponent',round(log2(D),3),'log2 cofactor',round(.5*log2(norm2),3),
          'margin over 2^k',round(rec['log2_required_polynomial_factor'],3),
          'odd',oddrank==ell,flush=True)
    return rec

def main():
    out=[]
    for ell in (19,43,67,103,263,503):
        out.append(case(ell,complete=ell==263))
        (OUT/'paley_ceiling.json').write_text(json.dumps(out,default=str,indent=2)+'\n')
if __name__=='__main__':main()
