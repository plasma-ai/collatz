"""Exact finite reductions after the published Yu/Matveev initial bound.

The initial m<2^48 bound is proved in the argument, not by this script.
All logarithmic interval endpoints and later cutoffs are rational/exact.
"""
from fractions import Fraction as F
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
COUNT=0
def ck(b,s):
    global COUNT
    COUNT+=1
    if not b:raise ArithmeticError(s)
def vp(n):
    if n<=0:raise ArithmeticError('valuation domain')
    return (n&-n).bit_length()-1
def T(n):return (3*n+1)//2 if n%2 else n//2
def logs(z,N=180):
    lo=2*sum((z**(2*j+1)/F(2*j+1) for j in range(N)),F(0))
    err=2*z**(2*N+1)/(F(2*N+1)*(1-z*z))
    return lo,lo+err

def main():
    witness=json.loads((Path(__file__).resolve().parents[1]/'assets/three_odd_reduction.json').read_text())
    # Coarse initial-bound constants, checked without floating point.
    CY_upper=29*9*32768*9*6*F(27,8)
    ck(CY_upper<2**31,'Yu constant rounded up')
    ck(49**2<2**12,'initial m<2^48 comparison')
    M=2**48;JMAX=M+1;L=64
    roots=[]
    for a in range(1,49):
        ca=2**(a+2)-3;j=1
        for h in range(3,L):
            if (pow(3,j,2**(h+1))+ca)%2**(h+1):j+=2**(h-2)
        ck(j%2==1 and 0<j<2**62,'unique odd exponent representative')
        ck((pow(3,j,2**64)+ca)%2**64==0,'full64bit root')
        ck(j>JMAX,'no m<2^48 can have valuation64')
        roots.append(dict(a=a,c_a=ca,j=j))
    ck(roots==witness['roots'],'complete retained48 root table')
    # Therefore a+b+3<=63 and C<2^(a+b+5)<=2^65.
    l2,u2=logs(F(1,3));l3,u3=logs(F(1,2))
    ck(F(2,3)<l2 and u2<1 and 1<l3 and u3<2,'elementary log bounds')
    alpha0,alpha1=l3/u2,u3/l2
    lo,hi=alpha0,alpha1
    pm2,pm1,qm2,qm1=0,1,1,0
    cfs=[]
    # K=m+3<2^48+3; this upper bound is intentionally loose.
    B=M+3
    while True:
        aa=lo.numerator//lo.denominator
        ck(aa==hi.numerator//hi.denominator,'certified common CF digit')
        p,q=aa*pm1+pm2,aa*qm1+qm2
        cfs.append(dict(a=aa,p=p,q=q))
        if q>B:break
        pm2,pm1,qm2,qm1=pm1,p,qm1,q
        lo,hi=1/(hi-aa),1/(lo-aa)
    p0,q0=pm1,qm1;p1,q1=p,q
    ck(q0<=B<q1 and abs(p0*q1-p1*q0)==1,'unimodular adjacent fraction bracket')
    e0=(q0*alpha0-p0,q0*alpha1-p0)
    e1=(q1*alpha0-p1,q1*alpha1-p1)
    s0=1 if e0[0]>0 else -1 if e0[1]<0 else 0
    s1=1 if e1[0]>0 else -1 if e1[1]<0 else 0
    ck(s0==1 and s1==-1,'specified certified error signs')
    ck([dict(p=p0,q=q0),dict(p=p1,q=q1)]==witness['convergents'],'retained unimodular bracket')
    eps=min(abs(e0[0]),abs(e0[1]))
    ck(eps>F(1,2**60),'uniform coefficient-bound separation')
    # The elementary unimodular argument supplies |n-K alpha|>=eps
    # for every integer n and 0<K<q1. Thus Lambda>2^-61.
    ck(3**80>2**126,'terminal K<80 from C<2^65 and Lambda>2^-61')
    rows=[]
    for m in range(5,77,2):
        a=vp(m+1);ca=2**(a+2)-3
        y=(3**(m+2)+ca)//2**(a+3)
        b=vp(y);h=y//2**b
        ck(h>1 and h%2==1,'second odd endpoint remains preterminal')
        C=2**(a+2)*(3+2**(b+1))-9
        y3=(3*h+1)//2
        ck(y3*2**(a+b+4)==3**(m+3)+C,'native third odd identity')
        c=vp(y3);odd=y3//2**c
        ck(odd>1,'finite reduced third-odd terminal excluded')
        rows.append(dict(m=m,a=a,b=b,c=c,C=C,third_odd_part=odd))
    ck(rows==witness['finite_rows'],'all36 retained native cases')
    out=dict(checks=COUNT,Yu_constant_rational_upper=str(CY_upper),initial_bound=2**48,
             valuation_precision=64,roots=roots,coefficient_bound=B,
             convergents=[dict(p=p0,q=q0),dict(p=p1,q=q1)],
             epsilon_lower=str(eps),log_terms=180,separation_power=60,
             carry_power_bound=65,terminal_K_bound=80,finite_rows=rows,
             scope='Conditional on the written published-theorem substitution, these exact reductions exclude every odd m>=5 terminal with exactly three odd steps. No arbitrary-odd-count or whole-C claim.')
    (OUT/'three_odd_reduction.json').write_text(json.dumps(out,indent=2)+'\n')
    print('checks',COUNT,'Yu upper',CY_upper,'min64bit root',min(r['j'] for r in roots),'source bound',JMAX)
    print('bracketing fractions',(p0,q0),(p1,q1),'error signs',s0,s1)
    print('K<80, checked odd m=5..75:',len(rows),'none terminal')
if __name__=='__main__':main()
