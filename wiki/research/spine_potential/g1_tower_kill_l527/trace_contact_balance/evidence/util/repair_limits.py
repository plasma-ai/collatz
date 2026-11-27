"""Exact limits of polynomial-ratio repair and a finite CF supplier test."""
import sys,json
from pathlib import Path
from root_line_repair import *

def small_cf_check():
    for N in range(2,80):
        for mu in range(1,N):
            if gcd(mu,N)>1:continue
            aa,bb=N,mu;qs=[]
            while bb:
                q,rem=divmod(aa,bb);qs.append(q);aa,bb=bb,rem
            mx=max(qs)
            for q in range(1,N):
                residue=min(q*mu%N,(-q*mu)%N)
                require((mx+2)*q*residue>=N, 'repair_limits: (mx + 2) * q * residue >= N')

def central_flip_control():
    for B in (3,5):
        A=2
        for c in (1,2,3):
            T=2*c+1;N=B**T
            NG0=(B**T-A**T)//(B-A);NG1=NG0-2*A**c*B**c
            require((B-A)*NG0==-A**T+B**T, 'repair_limits: (B - A) * NG0 == -A ** T + B ** T')
            limit=(B**c-1)//2
            for x in range(-limit,limit+1):
                for y in range(-(limit//B),limit//B+1):
                    z,rem=divmod(x*NG1-A**T*y,N)
                    if rem==0 and B*abs(z)<=limit:
                        require(x==y==z==0, 'repair_limits: x == y == z == 0')

def run(k,a):
    T,r,c,b,h=params(k);n=c+1;A=2**(2*k+25);B=a**(2*k+18)
    w=fmpq(A,B);D=fmpz_poly([-A,B]);X=fmpz_poly([0,1])
    # Sparse non-trace countermodel, exact root and reduced ratio.
    G=D*(1-X**n);U=(1+X**n,D);V=(X**(n-1),D*X**(n-1))
    for P in (U,V):M.contact(tuple(map(fmpq_poly,P)),fmpq_poly(G),T,h)
    require(U[0]*V[1]-V[0]*U[1]==D*X**T, 'repair_limits: U[0] * V[1] - V[0] * U[1] == D * X ** T')
    alpha=B**n+A**n;beta=A**(n-1)*B
    require(gcd(alpha,beta)==1, 'repair_limits: gcd(alpha, beta) == 1')
    require(fmpq_poly(V[0])(w)/fmpq_poly(U[0])(w)==fmpq(beta,alpha), 'repair_limits: fmpq_poly(V[0])(w) / fmpq_poly(U[0])(w) == fmpq(beta, alpha)')
    allowance=h-n
    require(allowance==2*k+20 and n>allowance, 'repair_limits: allowance == 2 * k + 20 and n > allowance')
    # Any multiplier degree <= allowance with nonzero evaluation must have
    # max l1 norm >= alpha / B^allowance >= B^(n-allowance).
    lower=(n-allowance)*log2(B)
    # Bounded-alphabet control for IG: constant sign source.
    NG=(B**T-A**T)//(B-A)
    require((B-A)*NG==A**T*(-1)+B**T, 'repair_limits: (B - A) * NG == A ** T * -1 + B ** T')
    require(max(B-A,B,B)==B, 'repair_limits: max(B - A, B, B) == B')
    # New trace-source CF sufficient condition, exact Euclidean quotients.
    GG=fmpz_poly(list(M.signs(r)));N=B**T;NG=eval_hom(GG,A,B,T-1)
    mu=NG*pow(A,-T,N)%N;aa,bb=N,mu;qs=[]
    while bb:
        q,rem=divmod(aa,bb);qs.append(q);aa,bb=bb,rem
    require(aa==1, 'repair_limits: aa == 1')
    amax=max(qs)
    clean=list(M.signs(r,False));NG0=eval_hom(fmpz_poly(clean),A,B,T-1)
    mu0=NG0*pow(A,-T,N)%N
    require(NG==NG0-2*clean[c]*A**c*B**c, 'repair_limits: NG == NG0 - 2 * clean[c] * A ** c * B ** c')
    require((mu-mu0+2*clean[c]*pow(A,-c-1,N)*B**c)%N==0, 'repair_limits: (mu - mu0 + 2 * clean[c] * pow(A, -c - 1, N) * B ** c) % N == 0')
    aa,bb=N,mu0;clean_qs=[]
    while bb:
        q,rem=divmod(aa,bb);clean_qs.append(q);aa,bb=bb,rem
    require(aa==1, 'repair_limits: aa == 1')
    clean_amax=max(clean_qs)
    # lambda_Omega >= sqrt(B^(T+1)/(amax+2)); record an outward integer
    # loss at grade h, using exact integers throughout the guard.
    num=(amax+2)*B**(2*h-T-1)
    loss=(num.bit_length()+1)//2
    require(2**(2*loss)>=num, 'repair_limits: 2 ** (2 * loss) >= num')
    out={'k':k,'a':a,'max_polynomial_multiplier_degree':allowance,
         'sparse_relation_log2_lower_bound':lower,'cf_length':len(qs),
         'max_cf_partial_quotient':amax,'cf_certified_loss_bits':loss,
         'clean_max_cf_partial_quotient_bits':clean_amax.bit_length(),
         'clean_max_cf_partial_quotient_log2':log2(clean_amax),
         'one_flip_middle_digit_identity':True}
    print(json.dumps(out),flush=True)
    return out

if __name__=='__main__':
    small_cf_check()
    central_flip_control()
    for k in map(int,sys.argv[1:] or [3,4,5]):
        for a in (3,5):run(k,a)
