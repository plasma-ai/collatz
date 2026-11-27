"""Exact finite continuation covers at the unchanged prescribed original.

The native input is reconstructed by lift_core, not substituted by a small
integer. Lexicographic affine ordering is justified by a uniform bound.
"""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)

from lift_core import N, A0, B0, K0, THETA, ymod, price, state_mod, need

LIMIT=36
PREC=LIMIT+40
POW3=[3**i for i in range(K0+PREC+LIMIT+2)]
BM=(1<<LIMIT)*abs(B0)+POW3[K0]*(POW3[LIMIT]-(1<<LIMIT))
need(N>(2*BM*POW3[K0+LIMIT]).bit_length(), 'all lexicographic comparisons exact')


def key(row):
    A,B,k,_,_,_=row
    return Fraction(A,POW3[k]),Fraction(B,POW3[k])


def expand(layer):
    nxt={}
    for A,B,k,r,prec,word in layer.values():
        z=(2*A,2*B,k,(2*r)%POW3[prec],prec,word+'E')
        nxt[(z[0],z[1],z[2])]=z
        if r%3==2:
            need(prec>1, 'precision not exhausted')
            z=(2*A,2*B-POW3[k],k+1,((2*r-1)//3)%POW3[prec-1],prec-1,word+'O')
            nxt[(z[0],z[1],z[2])]=z
    return nxt


def prune(layer, digits, width=1):
    buckets={}
    for row in sorted(layer.values(),key=key):
        need(row[4]>=digits, 'enough residue precision')
        bucket=buckets.setdefault(row[3]%POW3[digits],[])
        if len(bucket)<width:
            bucket.append(row)
    kept={row[:3]:row for bucket in buckets.values() for row in bucket}
    return kept


def report(row):
    A,B,k,r,prec,word=row
    need(state_mod((A,B,k),4)==r%81, 'independent full affine guard')
    return {'A':str(A),'B':str(B),'k':k,'word':word,
            'leading_ratio':str(Fraction(A,POW3[k])/THETA),
            'original_price_comparison':price((A,B,k))}


def minimum(layer,depth):
    best=min(layer.values(),key=key)
    best_key=key(best)
    sizes=[len(layer)]
    profile=[best]
    for _ in range(depth):
        layer=expand(layer)
        sizes.append(len(layer))
        here=min(layer.values(),key=key)
        profile.append(here)
        if key(here)<best_key:
            best,best_key=here,key(here)
    return best,sizes,profile


def main():
    started=time.monotonic()
    row=(A0,B0,K0,ymod(PREC),PREC,'')
    layer={row[:3]:row}
    panels=[]
    for cut in range(21):
        if cut in [8,12,16,20]:
            remaining=16
            full,sizes,profile=minimum(layer,remaining)
            tests=[]
            for digits,width in [(1,1),(1,3),(2,1),(3,1),(remaining,1)]:
                kept=prune(layer,digits,width)
                reduced,reduced_sizes,reduced_profile=minimum(kept,remaining)
                first_failure=next((h for h in range(remaining+1)
                    if key(reduced_profile[h])!=key(profile[h])),None)
                tests.append({'digits':digits,'width':width,'kept':len(kept),
                              'minimum':report(reduced),'preserves_exact_minimum':key(reduced)==key(full),
                              'first_exact_depth_failure':first_failure,
                              'failure_full':report(profile[first_failure]) if first_failure is not None else None,
                              'failure_pruned':report(reduced_profile[first_failure]) if first_failure is not None else None,
                              'last_layer_count':reduced_sizes[-1]})
                if digits>=remaining:
                    need(key(reduced)==key(full),'proved bounded-depth cover')
                    need(first_failure is None,'proved every-depth cover')
            out={'cut':cut,'remaining':remaining,'frontier_count':len(layer),
                 'full_minimum':report(full),'layer_counts':sizes,'tests':tests}
            panels.append(out)
            print(json.dumps(out),flush=True)
        layer=expand(layer)
    out={'maximum_total_clock':LIMIT,'source':'prescribed ordinary original; y entry',
         'source_N_bits':N.bit_length(),'affine_order_guard_bits':(2*BM*POW3[K0+LIMIT]).bit_length(),
         'panels':panels,'seconds':time.monotonic()-started,
         'scope':'complete specified finite horizons only; no infinite cover'}
    (OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
