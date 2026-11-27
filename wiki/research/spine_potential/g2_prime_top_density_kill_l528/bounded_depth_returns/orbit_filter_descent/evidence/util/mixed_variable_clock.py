"""Current-depth affine maps on {2,3,4}, variable clocks, two-return integrality.

The two-state restriction is used only to cut the exact search. Cross-cycle
length/weight sums follow from prime factorization of the multiplier law.
"""
from fractions import Fraction as F
from itertools import product
from .variable_clock import carries, run
from .future_context import source_residue



def edge(d,e,ld,le,bd,be):
    Ltotal=d+e+2
    Atotal=d+e
    found=[]
    for k in range(1,Ltotal):
        for a in range(k+1):
            if not 0<=Atotal-a<=Ltotal-k:
                continue
            if le/ld*F(3**d,1 << (d+1)) != F(3**a,1 << k):
                continue
            C=(1 << k)*(le*F(3**d-2**d,1 << (d+1))+be)-3**a*bd
            words=carries(k,a)
            if C in words:
                found.append(words[C])
    return found


def main():
    rec23=run()['records']
    cand4=[]
    for t in range(1,256):
        lam=F(t,256)
        for c in carries(5,4):
            beta=(lam*65-c)/49
            if all((lam*source_residue((4,e))+beta).denominator==1 for e in (2,3,4)):
                cand4.append((lam,beta,c))
    records=[]
    for rec,(l4,b4,c4) in product(rec23,cand4):
        ls={2:F(rec['slopes'][0]),3:F(rec['slopes'][1]),4:l4}
        bs={2:F(rec['betas'][0]),3:F(rec['betas'][1]),4:b4}
        if any((ls[d]*source_residue((d,4))+bs[d]).denominator!=1 for d in (2,3)):
            continue
        opts={(d,e):edge(d,e,ls[d],ls[e],bs[d],bs[e])
              for d,e in ((2,4),(4,2),(3,4),(4,3))}
        if all(opts.values()):
            records.append(dict(slopes={str(k):str(v) for k,v in ls.items()},
                                betas={str(k):str(v) for k,v in bs.items()},
                                words={str(k):v for k,v in opts.items()}))
    out=dict(depth4_candidates=len(cand4),records=records)
    return out
