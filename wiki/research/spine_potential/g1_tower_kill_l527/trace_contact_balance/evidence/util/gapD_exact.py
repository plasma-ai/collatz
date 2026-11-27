"""Exact enlarged-box certificate; all rounding is outward."""
import sys,json,math
from pathlib import Path
from common import *

def first_residue(mu,N,Y):
    rp,rr=N,mu; qp,qq=0,1; steps=0
    if Y>=N: return 1,0,steps
    while rr>Y:
        a,rem=divmod(rp,rr);rp,rr=rr,rem; qp,qq=qq,a*qq+qp;steps+=1
    require(0<=rr<=Y, 'gapD_exact: 0 <= rr <= Y')
    require(abs((mu*qq+N//2)%N-N//2)<=Y, 'gapD_exact: abs((mu * qq + N // 2) % N - N // 2) <= Y')
    return qq,rr,steps

def lt_scaled(num,den,e):
    return (num<<e)<den if e>=0 else num<(den<<(-e))

def counts(k):
    T=4**k-1
    m=((6*k+46)*4**k+197)//9-k*k-17*k
    s=m+(7*4**k+26)//3-7*k
    return m+2*(k+9)*T,s+(2*(k+9)+7)*T

def run(k,a):
    T,r,c,b,h=params(k);rho=T-h;R=4*k+42;A=2**(2*k+25);B=a**(2*k+18)
    eps=M.signs(r);N=0;term=B**(T-1)
    for i in range(T):
        N+=eps[i]*term
        if i<T-1:term=(term//B)*A
    BT=B**T;mu=N*pow(A**T,-1,BT)%BT
    # (sqrt(R) covol_bound^(1/R))^(2R), exactly.
    cap=R**R*4*(2**(k-1)+1)**(2*rho)*(1+(h+1)**2)**R
    L=(cap.bit_length()+2*R-1)//(2*R)
    require((1<<(2*R*L))>=cap, 'gapD_exact: 1 << 2 * R * L >= cap')
    root=math.isqrt(h+1)
    if root*root<h+1:root+=1
    C=(8*root*(1<<L)+6)//7
    Y=C*B**(h-1)
    first,rem,steps=first_residue(mu,BT,Y)
    m,s=counts(k)
    num=C*B**h*(1<<s);den=a**m
    delta=(first*den).bit_length()-num.bit_length()-1
    while lt_scaled(num,first*den,delta+1):delta+=1
    while not lt_scaled(num,first*den,delta):delta-=1
    require(lt_scaled(num,first*den,delta), 'gapD_exact: lt_scaled(num, first * den, delta)')
    require(not lt_scaled(num,first*den,delta+1), 'gapD_exact: not lt_scaled(num, first * den, delta + 1)')
    out={'k':k,'a':a,'lambda_bound_power2':L,'C_bits':C.bit_length(),'Y_bits':Y.bit_length(),
         'first_denominator_bits':first.bit_length(),'certified_delta_integer':delta,'euclid_steps':steps,
         'all_rounding_outward':True}
    print(json.dumps(out),flush=True)
    return out

def small_check():
    for N in range(2,120):
        for mu in range(1,N):
            if math.gcd(mu,N)>1:continue
            for Y in range(min(N//2,5)+1):
                q,_,_=first_residue(mu,N,Y)
                brute=next(x for x in range(1,N+1) if min(x*mu%N,(-x*mu)%N)<=Y)
                require(q==brute, str((N,mu,Y,q,brute)))
if __name__=='__main__':
    small_check()
    for k in map(int,sys.argv[1:] or [4,5,6]):
        for a in (3,5):run(k,a)
