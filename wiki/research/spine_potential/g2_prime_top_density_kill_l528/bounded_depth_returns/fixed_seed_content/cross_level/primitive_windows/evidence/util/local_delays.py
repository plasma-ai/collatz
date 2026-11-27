"""Exact dyadic obstruction to odd genuine delay in bit-length windows.

The determinant-divisor computation is modular at a rigorously excessive
precision and checked against complete integer kernels on small cases.
Finite global-pd status is certified by the actual 2,3 tail, or by a separate
all-future growth bound for the displayed two-block family.
"""
from pathlib import Path
from evidence_paths import output_path
from math import factorial
import json
import prefix_module as pm
al,ad,ker,ar=pm.al,pm.ad,pm.ker,pm.ar


def dyadic_divisor(C,P):
    A=[[x%(1<<P) for x in row] for row in C];n=len(A);m=len(A[0]);mod=1<<P
    k=0;value=0
    while k<min(n,m):
        best=None
        for i in range(k,n):
            for j in range(k,m):
                x=A[i][j]
                if x:
                    v=ar.v2(x)
                    if best is None or v<best[0]:
                        best=v,i,j
        if best is None:
            break
        v,i,j=best;A[k],A[i]=A[i],A[k]
        for row in A:
            row[k],row[j]=row[j],row[k]
        inverse=pow(A[k][k]>>v,-1,1<<(P-v))
        for i in range(k+1,n):
            t=((A[i][k]>>v)*inverse)%(1<<(P-v))
            for j in range(k,m):
                A[i][j]=(A[i][j]-t*A[k][j])%mod
            al.need(A[i][k]==0,'exact modular elimination')
        value+=v;k+=1
    al.need(value<P,'determinant bound exceeds every nonzero minor valuation')
    return k,value


def odd_kernel(C):
    n=len(C)+1;m=len(C[0]);bits=max(abs(x).bit_length() for row in C for x in row)
    # Every determinant has absolute value below n! * 2^(n*bits).
    P=n*max(bits,1)+factorial(n).bit_length()+2
    r,v=dyadic_divisor(C,P)
    rr,vv=dyadic_divisor(C+[[1]*m],P)
    return rr>r and vv==v,dict(rank=r,augmented_rank=rr,valuation=v,
                             augmented_valuation=vv,precision=P)


def data(y,R):
    h=y.bit_length();H=ker.generalized_history(y,h+R+3,3,1,False)
    C=[[2**t*H[j+t][0] for t in range(h+1)] for j in range(R+1)]
    odd,rec=odd_kernel(C)
    rec.update(y=y,e=ar.v2(y),h=h,R=R,odd_genuine=odd,
               window_minimum=min(row[0] for row in H[:h+R+1]))
    return rec,C,H


def verify():
    count=0
    for y in range(2,160,2):
        for R in range(5):
            rec,C,H=data(y,R)
            K=ad.saturated(C,len(C[0]))
            al.need(rec['odd_genuine']==any(sum(w)%2 for w in K),'independent saturated-kernel parity test')
            count+=1
    return count


def pd_score(y,cache):
    path=[];seen=set();v=y
    while v not in cache:
        al.need(v not in seen,'no unclassified cycle in finite calibration')
        seen.add(v);path.append(v);v=3*v//2 if v%2==0 else (v+1)//2
    for v in reversed(path):
        nxt=3*v//2 if v%2==0 else (v+1)//2
        cache[v]=max(3*ar.v2(v),cache[nxt]-2)
    return cache[y]


def survey(limit=8192):
    cache={2:3,3:1};out={R:dict(pd_count=0,empty=0,max_empty_minimum=0,examples=[]) for R in range(1,7)}
    for y in range(2,limit,2):
        e=ar.v2(y)
        if e>3 or pd_score(y,cache)!=3*e:
            continue
        for R,r in out.items():
            rec,C,H=data(y,R);r['pd_count']+=1
            if not rec['odd_genuine']:
                r['empty']+=1
                mm=rec['window_minimum']
                if mm>r['max_empty_minimum']:
                    r['max_empty_minimum']=mm;r['examples'].append(rec)
    return out


def long_runs():
    out=[]
    for e in (1,2,3):
        for k in (9,21,45,81):
            if (2**k+1)%3**e:
                continue
            y=2**e*((2**k+1)//3**e)
            for R in (e,e+1,e+2,6):
                rec,C,H=data(y,R)
                rec['contracting_length']=k
                out.append(rec)
    return out


def two_blocks():
    out=[]
    for e in (1,2,3):
        for k in (12,24,48,96):
            h=2*k//3
            u=next(u for u in range(1,2*3**e+1,2) if (2**k*(2**h*u-1)+1)%3**e==0)
            y=2**e*((2**k*(2**h*u-1)+1)//3**e)
            al.need(3*h<=5*e+2*k,'pd inequality at second expanding run')
            al.need(3**(3*h)*u**3<=2**(5*e+2*k+2*h),'all-future pd via strict ternary growth slope')
            H=ker.generalized_history(y,e+k+h+3,3,1,False)
            al.need(H[e][0]==2**k*(2**h*u-1)+1 and H[e+k][0]==2**h*u
                    and H[e+k+h][0]==3**h*u,'entire ordinary two-block prefix')
            for R in (1,2,4,6,8):
                rec,C,HH=data(y,R);rec.update(first_E=e,first_C=k,second_E=h,u=u)
                out.append(rec)
    return out


def certify_pd(y):
    e=ar.v2(y);v=y;peak=3*e
    for t in range(16*y.bit_length()+50):
        peak=max(peak,3*ar.v2(v)-2*t)
        if v**3<=2**(2*t+3*e):
            return dict(pd=peak==3*e,certification_time=t,peak=peak,final_value=v)
        v=3*v//2 if v%2==0 else (v+1)//2
    raise AssertionError('strict ternary global-pd horizon bound')


def periodic_controls():
    out=[]
    for m in (2,4,8,16,32,64):
        y=8**m-4;cert=certify_pd(y)
        for R in (2,3,4,5,6,8,10):
            rec,C,H=data(y,R);rec.update(repetitions=m,pd_certificate=cert)
            out.append(rec)
    return out


if __name__=='__main__':
    verified=verify();print('independent parity checks',verified,flush=True)
    found=survey();print(json.dumps(found),flush=True)
    result=dict(independent_parity_checks=verified,survey=found,long_runs=long_runs(),
                two_blocks=two_blocks(),periodic_controls=periodic_controls())
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(result,indent=2)+'\n')
    for name in ('long_runs','two_blocks','periodic_controls'):
        print(name,json.dumps(result[name]),flush=True)
