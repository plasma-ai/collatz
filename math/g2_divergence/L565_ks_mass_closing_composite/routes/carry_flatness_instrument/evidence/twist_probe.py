#!/usr/bin/env python3
"""Exact gauge test for the pre-registered valuation-parity twist."""
import argparse, json, pathlib, time

def mat(W,jump,twisted=False):
    n=W+1
    A=[[0]*n for _ in range(n)]
    for s in range(n):
        for sp in range(n):
            v=sp-s+jump
            if v>=1: A[s][sp]=(-1 if (twisted and v&1) else 1)
    return A

def mul(A,B):
    n=len(A); C=[[0]*n for _ in range(n)]
    # Sparse-aware pure-integer multiplication.
    for i,row in enumerate(A):
        out=C[i]
        for k,a in enumerate(row):
            if a:
                for j,b in enumerate(B[k]):
                    if b: out[j]+=a*b
    return C

def product(W,jumps,twisted):
    n=W+1; P=[[int(i==j) for j in range(n)] for i in range(n)]
    for jump in jumps: P=mul(mat(W,jump,twisted),P)
    return P

def conjD(P,sign=1):
    return [[sign*((-1 if (i+j)&1 else 1)*x) for j,x in enumerate(row)]
            for i,row in enumerate(P)]

def ceil_log2_pow3(t):
    return 0 if t==0 else (3**t).bit_length()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-W',type=int,default=24)
    ap.add_argument('--horizon',type=int,default=128)
    ap.add_argument('--max-seconds',type=float,default=180)
    a=ap.parse_args(); assert a.max_W==24 and a.horizon==128
    start=time.monotonic(); results=[]
    beatty=[ceil_log2_pow3(t+1)-ceil_log2_pow3(t) for t in range(a.horizon)]
    patterns={'all1':[1]*a.horizon,'all2':[2]*a.horizon,
              'alternating':([1,2]*(a.horizon//2)), 'beatty':beatty}
    for W in (2,4,8,12,16,24):
        # One-step identity, entry by entry.
        one=[]
        for jump in (1,2):
            A=mat(W,jump,False); T=mat(W,jump,True)
            expected=conjD(A,-1 if jump&1 else 1)
            one.append({'jump':jump,'gauge_identity':T==expected})
            assert T==expected
        pats=[]
        for name,jumps in patterns.items():
            P=product(W,jumps,False); Q=product(W,jumps,True)
            sign=-1 if sum(jumps)&1 else 1
            expected=conjD(P,sign)
            assert Q==expected
            fn=sum(x*x for row in P for x in row)
            ft=sum(x*x for row in Q for x in row)
            assert fn==ft
            pats.append({'name':name,'length':len(jumps),'sum_jumps':sum(jumps),
                         'product_gauge_identity':True,
                         'frobenius_squared_equal':True,'gap_ratio_exact':'1'})
        results.append({'W':W,'one_step':one,'patterns':pats})
        if time.monotonic()-start>a.max_seconds: raise TimeoutError('internal bound reached')
    out={'item':'C','driver_assertions':'PASS','outcome':'falsified-as-probed',
         'twist':'(-1)^v on each allowed valuation edge',
         'exact_obstruction':'T_jump=(-1)^jump D A_jump D, so every product is signed D-conjugate to the untwisted product',
         'gap_ratio_exact':'1','results':results,'elapsed_seconds':time.monotonic()-start,
         'scope':'The phase-aware carry twist on an enlarged residue state was not tested.'}
    here=pathlib.Path(__file__).resolve().parent
    (here/'verdict.json').write_text(json.dumps(out,indent=2)+'\n')
    with (here/'gap_table.txt').open('w') as f:
        f.write('W pattern horizon gap_ratio gauge\n')
        for r in results:
            for p in r['patterns']:
                f.write(f"{r['W']} {p['name']} {p['length']} 1 exact\n")
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
