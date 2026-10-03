"""Grader spot-checks for L289 as of 2026-09-18. Third route: cylinder
coefficients from the integer recurrence (*) seeded by direct
evaluation of the first M values, compared with direct finite
differences; plus the two finding witnesses (F1, F2)."""
from math import comb
from fractions import Fraction
import sys
FAIL=[]
def chk(n,ok):
    print(('  ok   ' if ok else '  FAIL ')+n)
    if not ok: FAIL.append(n)
def v2(n):
    n=abs(n); assert n; return (n&-n).bit_length()-1
def C(n): return 3*n+1 if n%2 else n//2
def fd(f,K): return [sum((-1)**(k-j)*comb(k,j)*f(j) for j in range(k+1)) for k in range(K+1)]
def cd(a,b): return -((-a)//b)
# (A) recurrence (*) route vs direct finite differences; bound; m<=5, k<=300
for m in range(1,6):
    M=2**m; K=300
    okrec=okb=True
    for r in range(M):
        f=lambda j,rr=r: 1 if j%M==rr else 0
        direct=fd(f,K)
        c=direct[:M]  # seed with c_0..c_{M-1}
        for k in range(M,K+1):
            c.append(-sum(comb(M,i)*c[k-i] for i in range(1,M)))
        okrec = okrec and c==direct
        okb = okb and all(v2(x)>=cd(k-M+1,2**(m-1)) for k,x in enumerate(direct) if x)
    chk(f'm={m}: recurrence (*) seeded by c_0..c_(M-1) reproduces finite differences, all r, k<=300', okrec)
    chk(f'm={m}: bound v_2(c_k) >= ceil((k-2^m+1)/2^(m-1)) all r, k<=300', okb)
# (A') generating function numerator/denominator check at m=3, r=5 by series multiplication
m,r=3,5; M=8; K=120
c=fd(lambda j: 1 if j%M==r else 0, K)
D=[comb(M,i) for i in range(M)]
N=[0]*r+[comb(M-r-1,i) for i in range(M-r)]
prod=[sum(c[i]*D[k-i] for i in range(max(0,k-M+1),k+1)) for k in range(K+1)]
chk('GF: series*D == T^r(1+T)^(M-r-1) at m=3,r=5, k<=120', prod==N+[0]*(K+1-len(N)))
# induction-step inequality exhaustive m<=16
chk('induction step m - v_2(i) >= ceil(i/2^(m-1)) for 0<i<2^m, m<=16',
    all(m-v2(i)>=cd(i,2**(m-1)) for m in range(1,17) for i in range(1,2**m)))
chk('Kummer v_2(binom(2^m,i)) = m - v_2(i), m<=12', all(v2(comb(2**m,i))==m-v2(i) for m in range(1,13) for i in range(1,2**m)))
# (B) C-step closed form and hand values
cs=fd(C,80)
chk('c_2(C)=-7, c_3(C)=19', cs[2]==-7 and cs[3]==19)
chk('c_k(C) closed form k<=80', cs[0]==0 and cs[1]==4 and all(Fraction(cs[k])==Fraction((-1)**(k-1)*(5*k+4)*2**k,8) for k in range(2,81)))
chk('v_2(c_k(C)) = k-3 at odd k, 3<=k<=79', all(v2(cs[k])==k-3 for k in range(3,80,2)))
chk('parity c_k = (-1)^(k-1)2^(k-1), k<=80', fd(lambda j:j%2,80)==[0]+[(-1)**(k-1)*2**(k-1) for k in range(1,81)])
# (C) band and U_{0,m}
def U(k,m): return sum((-1)**(k-j)*comb(k,j)*comb(C(j),m) for j in range(k+1))
chk('band U_{k,m}=0 for 3k+1<m<=3k+30, k<=40', all(U(k,m)==0 for k in range(41) for m in range(3*k+2,3*k+31)))
chk('F2 witness: U_{0,m} = [m=0] for m<=40 (window {c_0} is U-stable)', all(U(0,m)==(1 if m==0 else 0) for m in range(41)))
chk('F2 K>=1: some U_{k,m}!=0 with k<=K<m for 1<=K<=40', all(any(U(k,m) for k in range(K+1) for m in range(K+1,3*K+2)) for K in range(1,41)))
# (D) F1 witness: prefix (0,1,-1) realized at level 2, impossible at level 1
g=[0,1,1,0]
chk('F1 witness: level-2 f=(0,1,1,0) has (c_0,c_1,c_2)=(0,1,-1)', fd(lambda j:g[j%4],2)==[0,1,-1])
chk('F1: every level-1 f=a+b*pi_1 has c_2 = -2 c_1 (so (0,1,-1) is impossible)',
    all(fd(lambda j,a=a,b=b: a+b*(j%2),2)[2]==-2*fd(lambda j,a=a,b=b: a+b*(j%2),2)[1] for a in range(-3,4) for b in range(-3,4)))
# (E) transforms at rational points
def gb(y,m):
    y=Fraction(y); o=Fraction(1)
    for i in range(m): o*=(y-i)/(i+1)
    return o
def t(j,n):
    p=[1]
    for _ in range(j):
        q=[0]*(len(p)+2)
        for i,a in enumerate(p): q[i]+=3*a; q[i+1]+=3*a; q[i+2]+=a
        p=q
    return p[n] if 0<=n<len(p) else 0
pts=[Fraction(a,b) for a in range(-5,6) for b in (1,2,3)]
chk('binom(2y,m) transform at rational y, m<=15', all(gb(2*y,m)==sum(comb(j,m-j)*2**(2*j-m)*gb(y,j) for j in range(cd(m,2),m+1)) for y in pts for m in range(16)))
chk('binom(3y+1,m) transform at rational y, m<=15', all(gb(3*y+1,m)==sum(gb(y,j)*(t(j,m-j)+t(j,m-1-j)) for j in range(m+1)) for y in pts for m in range(16)))
# (F) attainment counts under the evidence convention
for m in range(1,5):
    M=2**m; c=fd(lambda j: 1 if j%M==0 else 0, 200)
    n=sum(1 for k in range(M,201) if c[k] and v2(c[k])==cd(k-M+1,2**(m-1)))
    print(f'  attainment m={m}: {n}')
print('GRADER CHECKS:', 'ALL PASS' if not FAIL else FAIL)
sys.exit(1 if FAIL else 0)
