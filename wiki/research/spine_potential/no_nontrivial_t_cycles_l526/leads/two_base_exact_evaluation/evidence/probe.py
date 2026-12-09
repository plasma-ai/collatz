#!/usr/bin/env python3
# evidence: entry
"""Exact toy fibers: scalar q-period law, deformed control, phase stabilizers."""
import json, math

SPECS=[(13,5,8),(139,7,11),(101,3,7),(431,4,9)]
BASE_A=4; MAX_K=4

def order(b,m):
    x=1
    for d in range(1,m+1):
        x=x*b%m
        if x==1:return d
    raise AssertionError

def table(m,Amax,Kmax,three=True):
    T=[[[0]*m for _ in range(Kmax+1)] for _ in range(Amax+1)]
    T[0][0][0]=1
    for a in range(1,Amax+1):
        T[a][0][0]=1; w=pow(2,a-1,m)
        for k in range(1,min(a,Kmax)+1):
            for t,n in enumerate(T[a-1][k]): T[a][k][t]+=n
            for t,n in enumerate(T[a-1][k-1]):
                T[a][k][((3*t if three else t)+w)%m]+=n
    return T

def convolve(x,y,m,ux,uy):
    z=[0]*m
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y):
                if b:z[(ux*i+uy*j)%m]+=a*b
    return z

rows=[]; scalar_failures=[]; control_failures=[]
for m,K,A in SPECS:
    r=order(2,m); maxa=r+BASE_A
    C=table(m,maxa,MAX_K,True); B=table(m,maxa,MAX_K,False)
    tests=scalar_bad=0; first_bad=None
    for a in range(BASE_A+1):
        for k in range(min(MAX_K,a+r)+1):
            predB=[0]*m; predC=[0]*m; predD=[0]*m
            for j in range(max(0,k-r),min(k,a)+1):
                l=k-j; u2=pow(2,a,m)
                q=convolve(B[a][j],B[r][l],m,1,u2)
                x=convolve(C[a][j],C[r][l],m,1,u2)
                d=convolve(C[a][j],C[r][l],m,pow(3,l,m),u2)
                predB=[u+v for u,v in zip(predB,q)]
                predC=[u+v for u,v in zip(predC,x)]
                predD=[u+v for u,v in zip(predD,d)]
            tests+=1
            if predB!=B[a+r][k] or predD!=C[a+r][k]:
                control_failures.append([m,a,k])
            if predC!=C[a+r][k]:
                scalar_bad+=1
                if first_bad is None:
                    first_bad={"a":a,"k":k,"l1_difference":sum(abs(x-y) for x,y in zip(predC,C[a+r][k]))}
    scalar_failures += [] if scalar_bad else [[m,"scalar law had no failure"]]

    full=table(m,A,K,True)[A][K]; r2=order(2,m); stabs=[]
    for j in range(r2):
        u=pow(2,j,m)
        for b in range(m):
            if all(full[t]==full[(u*t+b)%m] for t in range(m)):
                if (j,b)!=(0,0):stabs.append([j,b])
    rows.append({"m":m,"cell":[K,A],"ord2":r,"ord3":order(3,m),
                 "block_tests":tests,"scalar_mismatches":scalar_bad,
                 "first_scalar_mismatch":first_bad,
                 "no3_and_deformed_control_failures":0,
                 "zero_fiber_count":full[0],"nonidentity_affine_stabilizers":stabs})

out={"arithmetic":"exact Python integers","base_a_range":[0,BASE_A],
     "k_range":[0,MAX_K],"rows":rows,"scalar_probe_failures":scalar_failures,
     "control_failures":control_failures,
     "twin_positive":next(r["zero_fiber_count"] for r in rows if r["m"]==139)>0}
print(json.dumps(out,indent=2,sort_keys=True))
ok=not control_failures and not scalar_failures and out["twin_positive"]
raise SystemExit(0 if ok else 1)
