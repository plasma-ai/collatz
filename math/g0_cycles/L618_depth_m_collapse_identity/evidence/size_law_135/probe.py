#!/usr/bin/env python3
"""Independent exact-integer re-derivation for the L618 size-law lead."""
from __future__ import annotations
import argparse, csv, json, math, signal, time
from pathlib import Path
import gmpy2

Z = gmpy2.mpz
ONE = Z(1)

def pow3(n): return Z(3) ** n

DIGITS = [1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3]
TARGET_JS = set(range(2, 17))  # all pairs: sandwich coverage 135/135

class TimedOut(Exception): pass

def alarm_handler(signum, frame): raise TimedOut("explicit timeout reached")

def cf(digits):
    pm2,pm1=0,1; qm2,qm1=1,0; ps=[]; qs=[]
    for a in digits:
        p=a*pm1+pm2; q=a*qm1+qm2
        ps.append(p); qs.append(q); pm2,pm1=pm1,p; qm2,qm1=qm1,q
    return ps,qs

def ilog2_display(n):
    b=n.bit_length()
    if b<=53: return math.log2(n)
    return (b-53)+math.log2(n>>(b-53))

def v3_exact(n, expected):
    if expected==0: return (n%3 != 0)
    z=pow3(expected)
    q,rem=divmod(n,z)
    return rem==0 and q%3!=0

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--max-j',type=int,default=16); ap.add_argument('--certify-through',type=int,default=17); ap.add_argument('--sign-through',type=int,default=17); ap.add_argument('--timeout-seconds',type=int,default=600); ap.add_argument('--out',required=True)
    args=ap.parse_args(); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    signal.signal(signal.SIGALRM, alarm_handler); signal.alarm(args.timeout_seconds)
    t0=time.monotonic(); ps,qs=cf(DIGITS[:args.certify_through+1])
    # Exact CF certification.
    uni=[]
    for n in range(1,len(ps)):
        det=ps[n]*qs[n-1]-ps[n-1]*qs[n]
        assert abs(det)==1; uni.append(det)
    D=[]
    for n,(p,q) in enumerate(zip(ps[:args.sign_through+1],qs[:args.sign_through+1])):
        d=(ONE<<p)-pow3(q)
        assert d and (1 if d>0 else -1)==((-1)**n * -1)
        D.append(d)
        print(f"certified conductor {n}", flush=True)
    # Build A,B,H only as far as K is needed.
    A=[None]*len(ps); B=[None]*len(ps); H=[None]*len(ps)
    for n in range(2,args.max_j+1):
        num=(ONE<<(DIGITS[n]*ps[n-1]))-pow3(DIGITS[n]*qs[n-1])
        h,rem=divmod(num,D[n-1]); assert rem==0 and h>0 and h%2==1 and h%3!=0
        H[n]=h; A[n]=pow3(qs[n-2])*h; B[n]=(ONE<<(DIGITS[n]*ps[n-1]))
    rows=[]; sandwich_ex=[]; valuation_ex=[]; split_ex=[]; per_j={}; Ks={}
    pair_count=0
    # Claimed 135 convention is j=2..16, 0<=r<j (excludes lone degenerate (0,1)).
    for r in range(0,args.max_j):
        kprev2=0; kprev1=1
        Ks[(r,r)]=0; Ks[(r,r+1)]=1
        for n in range(r+2,args.max_j+1):
            k=A[n]*kprev1+B[n]*kprev2
            Ks[(r,n)]=k; kprev2,kprev1=kprev1,k
    for j in range(2,args.max_j+1):
        per_j[j]=[]
        for r in range(j):
            pair_count+=1; k=Ks[(r,j)] if j>=r+1 else None
            # Classical continuant coefficients and exact splitting identity.
            x0,x1=0,1; y0,y1=1,0
            for n in range(r+2,j+1):
                x0,x1=x1,DIGITS[n]*x1+x0; y0,y1=y1,DIGITS[n]*y1+y0
            N,Np=x1,y1
            if qs[j] != N*qs[r+1]+Np*qs[r]: split_ex.append([r,j])
            # R = K*q_{r+1}/(2^(p_j-p_{r+1})*q_j); exact |log2 R|<1 certificate.
            num=k*qs[r+1]; den=(ONE<<(ps[j]-ps[r+1]))*qs[j]
            bracket=(num*2>=den and num<=2*den)
            if not bracket: raise AssertionError(f"rescaled exact factor-2 bracket fails {(r,j)}")
            ctx=gmpy2.get_context().copy(); ctx.precision=160
            with gmpy2.context(ctx):
                dev=float(abs(gmpy2.log2(gmpy2.mpfr(num)/gmpy2.mpfr(den))))
            per_j[j].append((dev,r))
            sand=None
            if j in TARGET_JS:
                lo=16*k >= pow3(qs[j]-qs[r+1])
                hi=k <= 16*N*pow3(qs[j]-qs[r+1])
                sand=lo and hi
                if not sand: sandwich_ex.append([r,j,lo,hi])
            # v2 and v3 exact. All rows j<=13 plus all affordable extras are checked.
            expected=qs[r] if ((j-r)%2==0) else 0
            val=(k&1)==1 and v3_exact(k,expected)
            if not val: valuation_ex.append([r,j,expected])
            rows.append({
                'r':r,'j':j,'m':j-r,'bits_K':k.bit_length(),
                'predicted_integer_part':ps[j]-ps[r+1],
                'ratio_num_bits':num.bit_length(),'ratio_den_bits':den.bit_length(),
                'exact_deviation_certificate':'1/2 <= R <= 2',
                'deviation_bits_display':f'{dev:.12f}',
                'sandwich_checked':sand if sand is not None else '',
                'v3_expected':expected,'valuation_exact_pass':val,
            })
    assert pair_count==135
    # Separate degenerate adjacent row explains 136 literal count.
    degenerate={'r':0,'j':1,'K':1,'literal_total_if_included':136}
    worst=[]
    for j,v in per_j.items():
        dev,r=max(v); worst.append({'j':j,'r':r,'deviation_bits_display':dev})
    global_worst=max(worst,key=lambda x:x['deviation_bits_display'])
    # Fixtures.
    k1114=Ks[(11,14)]; b11=ps[12]+ps[11]-2; d14=abs(D[14])
    excess_1114=(k1114<<b11).bit_length()-d14.bit_length()
    b2=ps[3]+ps[2]-2; excess_214=(Ks[(2,14)]<<b2).bit_length()-d14.bit_length()
    g214=int(gmpy2.gcd(Ks[(2,14)],D[14]))
    slack=[]
    for m in range(3,9):
        r=11-m
        kraw=Ks[(r,11)]
        v=qs[r] if m%2==0 else 0
        knorm=kraw//pow3(v)
        assert kraw==knorm*pow3(v)
        slack.append({
            'm':m,'r':r,
            'raw_bits_D_minus_bits_K':abs(D[11]).bit_length()-kraw.bit_length(),
            'normalized_bits_D_minus_bits_T':abs(D[11]).bit_length()-knorm.bit_length(),
            'literal_4K_slack_bits':abs(D[11]).bit_length()-(4*kraw).bit_length(),
            'v3_stripped':v,
        })
    fixture={
      'bits_K_11_14':k1114.bit_length(),'b11':b11,'bits_shifted_K_11_14':(k1114<<b11).bit_length(),
      'bits_abs_D14':d14.bit_length(),'excess_11_14':excess_1114,
      'unit_depth_excess_2_14':excess_214,'gcd_K2_14_D14':g214,'j11_slack_ladder':slack,
    }
    with (out/'pairs.tsv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t'); w.writeheader(); w.writerows(rows)
    result={
      'status':'complete','gmpy2_version':gmpy2.version(),'elapsed_seconds':time.monotonic()-t0,'digits':DIGITS[:args.certify_through+1],
      'p':ps,'q':qs,'unimodular_determinants':uni,'conductor_signs':[1 if x>0 else -1 for x in D],
      'pair_count':pair_count,'pair_count_reconciliation':degenerate,'split_exceptions':split_ex,
      'sandwich_exceptions':sandwich_ex,'valuation_exceptions':valuation_ex,
      'per_j_worst_display':worst,'global_worst_display':global_worst,'fixture':fixture,
      'exact_verdict_basis':'All 135 rescaled ratios satisfy 1/2 <= R <= 2 by integer cross multiplication; hence deviation <= 1 < stated bound. Sandwiches and valuations are exact integer checks.'
    }
    exceptions_empty = not (split_ex or sandwich_ex or valuation_ex)
    if not exceptions_empty: result['status']='exceptions'
    (out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'elapsed_seconds':result['elapsed_seconds'],'pair_count':pair_count,'exceptions':{'split':split_ex,'sandwich':sandwich_ex,'valuation':valuation_ex},'global_worst_display':global_worst,'fixture':fixture},indent=2))
    if not exceptions_empty: raise SystemExit(1)

if __name__=='__main__':
    try: main()
    except TimedOut as e:
        print(json.dumps({'status':'timeout','error':str(e)})); raise SystemExit(124)
