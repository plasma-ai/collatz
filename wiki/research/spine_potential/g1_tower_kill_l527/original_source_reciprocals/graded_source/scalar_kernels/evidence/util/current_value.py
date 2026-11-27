"""Exact root-border probes. Formal schedules are not infinite integer orbits."""
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
import json
from flint import fmpz_mat

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
checks = 0

def need(ok, why):
    global checks
    checks += 1
    if not ok:
        raise ArithmeticError(why)

def v2(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else None

def border(cs, n, p=3, eta=1, X=0):
    return fmpz_mat([[X+eta*cs[0] if i==j==0 else
                     eta*cs[j] if i==0 else
                     2*eta*cs[i] if j==0 else
                     eta*(2*cs[i+j]-p*cs[i+j-1])
                     for j in range(n)] for i in range(n)])

def poly(cs, n, p=3, eta=1):
    b = int(border(cs,n,p,eta,0).det())
    a = int(border(cs,n,p,eta,1).det())-b
    return a,b

def actual(start, N, p=3, eta=1):
    cs=[0]*N
    x=start; E=O=0
    while O<N:
        if x%2:
            x=(p*x+eta)//2; O+=1
        else:
            cs[O]+=1<<E; E+=1; x//=2
    return cs

def schedule(blocks, N):
    cs=[0]*N; E=O=0
    for r,d in blocks:
        if O>=N: break
        cs[O]=(1<<E)*((1<<r)-1)
        E+=r; O+=d
    return cs

def weights(blocks,N):
    out=[]; E=0
    for r,d in blocks:
        E+=r
        out.extend(E+d-j-1 for j in range(d))
        if len(out)>=N: return out[:N]
    raise ArithmeticError('insufficient complete blocks')

def source_residue(blocks,bits,p=3):
    mod=1<<bits; ratio=2*pow(p,-1,mod)%mod
    E=O=0; total=0
    for r,d in blocks:
        if E+O>=bits: break
        total += ((1<<E)*((1<<r)-1))*pow(ratio,O,mod)
        E+=r; O+=d
    need(E+O>=bits,'complete prefix pays requested evaluated precision')
    return -total%mod

def assignment(cost):
    # Exact O(n^3) Hungarian algorithm, including integer dual potentials.
    n=len(cost); u=[0]*(n+1); v=[0]*(n+1); p=[0]*(n+1); way=[0]*(n+1)
    for i in range(1,n+1):
        p[0]=i; j0=0; used=[False]*(n+1); mins=[10**30]*(n+1)
        while True:
            used[j0]=True; i0=p[j0]; delta=10**30; j1=0
            for j in range(1,n+1):
                if not used[j]:
                    cur=cost[i0-1][j-1]-u[i0]-v[j]
                    if cur<mins[j]: mins[j]=cur; way[j]=j0
                    if mins[j]<delta: delta=mins[j]; j1=j
            for j in range(n+1):
                if used[j]: u[p[j]]+=delta; v[j]-=delta
                else: mins[j]-=delta
            j0=j1
            if p[j0]==0: break
        while True:
            j1=way[j0]; p[j0]=p[j1]; j0=j1
            if j0==0: break
    mu=-v[0]
    need(mu==sum(cost[p[j]-1][j-1] for j in range(1,n+1)),'assignment primal cost')
    need(mu==sum(u[1:])+sum(v[1:]),'assignment dual total')
    need(all(cost[i][j]>=u[i+1]+v[j+1] for i in range(n) for j in range(n)), 'assignment dual feasibility')
    rows=[sum((int(cost[i][j]==u[i+1]+v[j+1])<<j) for j in range(n)) for i in range(n)]
    rank=0
    for j in range(n):
        pivot=next((i for i in range(rank,n) if rows[i]>>j&1),None)
        if pivot is None: continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        for i in range(rank+1,n):
            if rows[i]>>j&1: rows[i]^=rows[rank]
        rank+=1
    return mu,rank==n

def a_sequence(cs,C,p=3,eta=1):
    out=[]; a=0
    for k,c in enumerate(cs):
        numerator=p*a+eta*c+(C if k==0 else 0)
        need(numerator%2==0,'same-source quotient is integral')
        a=numerator//2; out.append(a)
    return out

def main():
    actual_rows=[]
    for p,eta,start in [(3,1,7),(3,1,27),(3,1,871),(3,1,2**20-1),
                         (3,-1,10),(5,1,8)]:
        C=(p-2)*start+eta
        cs=actual(start,81,p,eta)
        seq=a_sequence(cs,C,p,eta)
        for n in [1,2,3,4,5,7,10,15,20,30,40]:
            a,b=poly(cs,n,p,eta)
            value=a*C+b
            hd=int(fmpz_mat([[seq[i+j] for j in range(n)] for i in range(n)]).det())
            need(value==(1<<(2*n-1))*hd,'complete root-border determinant identity')
            need(int(border(cs,n,p,eta,11).det())==11*a+b,'whole polynomial is affine')
            g=gcd(a,b)
            precision=2*n-1-v2(g) if g else None
            if value and g and precision>0:
                need((value//g)%(1<<precision)==0,'binary primitive-content debit')
            actual_rows.append(dict(p=p,eta=eta,start=start,C=C,n=n,
                coeff=[str(b),str(a)],content=str(g),root=(value==0),
                primitive_precision=precision))

    # A single literal unit-even reset between two arbitrarily long odd runs.
    one_reset=[]
    for s in range(1,25):
        n=s+1
        m=(-pow(3**s,-1,1<<(2*s+2)))%(1<<(2*s+2))
        C=(1<<s)*m
        cs=actual(C-1,2*s+1)
        need(cs==[int(k==s) for k in range(2*s+1)],'finite positive orbit has the exact one-reset source')
        a,b=poly(cs,n)
        sign=(-1)**(n*(n-1)//2)
        need((a,b)==(sign*3**s,sign*2**s),'one-reset primitive polynomial collapses to paid bank')
        seq=a_sequence(cs,C)
        det=int(fmpz_mat([[seq[i+j] for j in range(n)] for i in range(n)]).det())
        need(det==sign*((3**s*m+1)//(1<<(s+1))),'exact single-reset determinant')
        # Check explicit congruence to the antidiagonal form without numerical eigenvalues.
        # U=J V, V upper triangular with all entries 1 on/above the diagonal.
        # V^(1/2) is the finite binomial series in the strictly upper triangular V-I.
        J=[[Fraction(int(i+j==s)) for j in range(n)] for i in range(n)]
        V=[[Fraction(int(i<=j)) for j in range(n)] for i in range(n)]
        U=[[Fraction(int(i+j>=s)) for j in range(n)] for i in range(n)]
        def mm(A,B):
            return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        I=[[Fraction(int(i==j)) for j in range(n)] for i in range(n)]
        Z=[[V[i][j]-I[i][j] for j in range(n)] for i in range(n)]
        W=[row[:] for row in I]; power=[row[:] for row in I]; binom=Fraction(1)
        for k in range(1,n):
            power=mm(power,Z); binom*=Fraction(3-2*k,2*k)
            W=[[W[i][j]+binom*power[i][j] for j in range(n)] for i in range(n)]
        need(mm(W,W)==V,'exact rational triangular square root')
        need(mm(list(map(list,zip(*W))),mm(J,W))==U,'antidiagonal congruence and half-negative inertia')
        one_reset.append(dict(s=s,C=str(C),m=str(m),negative_index=n//2,
                              actual_det=str(det),primitive_coeff=[str(b),str(a)]))

    profiles=[]
    N=161
    families={
       'ramp':[(1,i+2) for i in range(180)],
       'three_ramp':[(1,3*i+3) for i in range(180)],
       'binary_ramp':[(1,i+2+i.bit_count()) for i in range(180)],
       'mixed_ramp':[(1+i%3,i+2) for i in range(180)],
       'periodic_control':[(1,3) for i in range(1100)]}
    for name,blocks in families.items():
        cs=schedule(blocks,N)
        ww=weights(blocks,N)
        bits=4096; rho=source_residue(blocks,bits)
        for n in range(2,81):
            a,b=poly(cs,n); g=gcd(a,b)
            if not g: continue
            ap,bp=a//g,b//g
            precision=2*n-1-v2(g)
            # The claimed original source is a multiple of three only for the guard below.
            guard=(bp%3!=0)
            gain=precision-log2(abs(ap)+abs(bp))
            mu,initial_unit=assignment([[ww[i+j] for j in range(n)] for i in range(n)])
            literal_precision=precision+mu
            if initial_unit: literal_precision_exact=True
            else: literal_precision_exact=False
            vv=(ap*rho+bp)%(1<<bits)
            evaluated=v2(vv) if vv else bits
            need(evaluated>=literal_precision,'literal assignment respects primitive precision')
            if initial_unit: need(evaluated==literal_precision,'unit initial determinant gives exact evaluated valuation')
            integer_root=abs(ap)==1 and ap*bp<0
            if integer_root: need(ap*(-bp//ap)+bp==0,'exact positive integer root test')
            need(gcd(ap,bp)==1,'whole linear content removed')
            positive_margin=(literal_precision>=0 and abs(ap)+abs(bp)<1<<literal_precision)
            profiles.append(dict(family=name,n=n,a=str(ap),b=str(bp),content=str(g),content_bits=log2(g),
                                 binary_content=v2(g),precision=precision,gain=gain,
                                 assignment=mu,literal_precision=literal_precision,
                                 initial_unit=initial_unit,literal_gain=literal_precision-log2(abs(ap)+abs(bp)),
                                 evaluated_precision=evaluated,evaluated_gain=evaluated-log2(abs(ap)+abs(bp)),
                                 evaluated_is_lower_bound=(vv==0),positive_integer_root=integer_root,
                                 literal_positive_margin=positive_margin,
                                 guard_for_3divisible_source=guard,
                                 common_nonnegative_root=(ap*bp<=0 and ap!=0)))
    # Explicit sparse reset sets whose twofold sum contains a full interval.
    fills=[]
    for a in [4,8,16,32]:
        L=10*a*a; U=20*a*a
        A=[L+a*i for i in range(2*a+1)]
        B=[U+(a+1)*j for j in range(a)]
        support=sorted(A+B)
        sums={i+j for i in A for j in B}
        lo=L+U+a*(a-1); hi=L+U+2*a*a-1
        need(min(y-x for x,y in zip(support,support[1:]))>=a,'all individual reset gaps are long')
        need(all(t in sums for t in range(lo,hi+1)),'full convolution interval survives positive coefficients')
        fills.append(dict(a=a,min_gap=a,interval=[lo,hi],length=hi-lo+1))
    result=dict(checks=checks,actual=actual_rows,one_reset=one_reset,profiles=profiles,
                convolution_fills=fills)
    (HERE/'current_value.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(checks=checks,actual=len(actual_rows),one_reset=len(one_reset),profiles=len(profiles))))
    for name in families:
        rows=[r for r in profiles if r['family']==name]
        for r in rows[-5:]: print(json.dumps(r))

if __name__=='__main__': main()
