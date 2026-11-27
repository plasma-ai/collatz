"""Source-supported projection of the finite universal ratio bank.

Every admissible adaptive edge has complete triple supported by the initial
row and actual pair differences (allow11 throughout to overapproximate).
This yields an overgraph of all acquired nonnative cores, independently of
native positions and all intervening prices. Forbidden valuations in this
overgraph cannot be created by a longer block.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, prod
import json
import sys
import time

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
import fibre_bank as fb
sb,need=fb.sb,fb.need


def balanced_product(values):
    while len(values)>1:
        values=[prod(values[i:i+2]) for i in range(0,len(values),2)]
    return values[0]


def main():
    started=time.monotonic()
    bank=json.loads((OUT/'fibre_bank.json').read_text())
    trs=json.loads((OUT/'triples.json').read_text())
    n=sb.N0; xx=[n]
    for _ in range(148):
        x=xx[-1];xx.append((3*x+1)//2 if x%2 else x//2)
    U0=int(bank['initial_U'])
    diffs=[sb.unit(abs(xx[j]-xx[i])) for j in range(1,149) for i in range(j) if xx[j]!=xx[i]]
    product=balanced_product([U0,11]+diffs)
    need(product>0,'actual nonzero difference product')
    targets=[43,29,13,109]
    need(1417==13*109 and all(gcd(U0,p)==1 for p in targets),'new target primes')
    selected=[]
    stats=[]
    for p in targets:
        found=[]
        for M,Q,D,CS,*_ in trs:
            if CS%p:
                continue
            residual=fb.strip(CS,product)
            found.append(dict(M=str(M),Q=str(Q),D=str(D),CS=str(CS),residual=str(residual)))
        good=[r for r in found if r['residual']=='1']
        expected={43:(2936,1),29:(4371,5),13:(9481,15),109:(1189,4)}
        need((len(found),len(good))==expected[p],'complete source-supported interface counts')
        stats.append(dict(prime=p,triples_containing=len(found),completely_supported=len(good),samples=good[:4]))
        print(stats[-1],flush=True)
    # Native ratios used in the bridge are independently positive controls.
    R,S=2**19,3**12
    need(fb.strip(sb.unit(R*S*(R-S)),product)==1,'native bridge full support')
    witnesses=[]
    for p in (23,311,73,3301,43):
        witness=next((dict(prime=p,i=i,j=j,difference=str(abs(xx[j]-xx[i])))
                      for j in range(1,149) for i in range(j)
                      if xx[j]!=xx[i] and (xx[j]-xx[i])%p==0),None)
        need(witness is not None,'actual same-source prime witness')
        witnesses.append(witness)
    need(7153==23*311,'complete native defect')
    result=dict(source=str(n),window=[71,148],initial_U=str(U0),allowed_initial_denominator=11,
                support_product_bits=product.bit_length(),prime_interfaces=stats,
                prime_witnesses=witnesses,elapsed=time.monotonic()-started)
    (OUT/'source_component.json').write_text(json.dumps(result,indent=2)+'\n')
    print('elapsed',result['elapsed'],flush=True)


if __name__=='__main__':main()
