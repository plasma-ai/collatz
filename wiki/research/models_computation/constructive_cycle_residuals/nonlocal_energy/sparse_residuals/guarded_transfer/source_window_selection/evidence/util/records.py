"""Record span and full-zero-subtracted pair counts."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import need, source_seed, stream


def records(w, p=3):
    K=len(w); A=sum(w)
    need((mpz(1)<<A)>mpz(p)**K, 'records need positive conductor')
    # Prefix minima of S_i = i log p - E_i log 2, 0 <= i < K.
    lows=[(0,0)]; E=0; pp=mpz(1); tt=mpz(1)
    for i,e in enumerate(w[:-1],1):
        E+=e; pp*=p; tt<<=e
        if pp<tt:
            lows.append((i,E)); pp=mpz(1); tt=mpz(1)
    j,H=lows[-1]; ans=[]
    # A prefix minimum is a full backward record iff within the period
    # drift of the last minimum. Test in reverse so the first failure stops.
    for i,E in reversed(lows):
        if mpz(p)**(K+i-j) < (mpz(1)<<(A+E-H)):
            ans.append(i)
        else: break
    return list(reversed(ans))


def pair_counts(vals, D):
    ordered=sorted((n,i) for i,n in vals.items())
    left=0; B=Z=0; run=0; previous=None; best=None
    for j,(n,i) in enumerate(ordered):
        while n-ordered[left][0]>=2*D: left+=1
        B+=j-left
        if n==previous: Z+=run; run+=1
        else:
            run=1
            if j:
                old,oi=ordered[j-1]
                if best is None or n-old<best[0]: best=(n-old,oi,i)
        previous=n
    return B,Z,best


def analyse(name,w,p=3,c=1):
    tick=time.monotonic(); K=len(w); A=sum(w)
    signed_D,N=source_seed(w,p,c); D=signed_D
    if D<0: D,N=-D,-N
    rr=records(w,p) if signed_D>0 else []
    keep=set(rr); vals={}; minN=None
    for i,n in stream(w,D,N,p,c):
        if i in keep: vals[i]=n
        if minN is None or n<minN: minN=n
    B,Z,best=pair_counts(vals,D)
    width=max(vals.values())-min(vals.values()) if vals else mpz(0)
    if c==1 and rr:
        need(p*width<K*D, 'record span failed')
        need(minN==min(vals.values()), 'minimum absent from records')
        # Test the underlying record-to-record first-crossing structure and
        # offset bound p*C < length*2^weight, including the final wrap.
        for q,i in enumerate(rr):
            j=rr[(q+1)%len(rr)]; length=(j-i)%K or K
            pp=mpz(1); tt=mpz(1); C=mpz(0)
            for k in range(length):
                C=p*C+tt; pp*=p; tt<<=w[(i+k)%K]
                if k+1<length: need(pp>tt, 'record block contracted early')
            need(pp<tt, 'record block did not contract')
            need(p*C<length*tt, 'record offset bound failed')
            need(tt*vals[j]==pp*vals[i]+C*D, 'record edge source mismatch')
    distinct=len(set(vals.values()))
    if c==1 and rr:
        need(B-Z>=max(0,distinct-(K+2*p-1)//(2*p)), 'zero-subtracted band lower bound failed')
    packing=bool(rr and c==1 and 2*p*(distinct-1)>=K)
    if packing: need(B>Z, 'recurrence-dependent packing conclusion failed')
    cert=None
    if best and best[0]<2*D:
        delta,i,j=best
        need(0<delta<2*D, 'strict pair')
        cert=dict(coefficients={str(i):-1,str(j):1}, mass=2, height=1, support=2,
                  numerator=str(delta), conductor=str(D), value=float(mpq(delta,D)))
    row=dict(name=name,p=p,c=c,K=K,A=A,records=rr,record_count=len(rr),distinct_records=distinct,
             minimum=float(mpq(minN,D)),record_width=float(mpq(width,D)),
             band_pairs=B,zero_pairs=Z,strict_pairs=B-Z,packing_fires=packing,
             certificate=cert,seconds=round(time.monotonic()-tick,3))
    # Avoid huge conductor/numerator output on stdout; the JSON retains them.
    print(json.dumps({k:v for k,v in row.items() if k!='certificate'}),flush=True)
    return row
