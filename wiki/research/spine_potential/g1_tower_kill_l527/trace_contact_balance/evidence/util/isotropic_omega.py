"""Exact two-dimensional shortest-vector certificate for the new isotropic gap."""
import sys,json,math
from pathlib import Path
from root_line_repair import *

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def gauss(u,v):
    steps=0
    while True:
        if dot(v,v)<dot(u,u):u,v=v,u
        nn=dot(u,u);dd=dot(u,v);q=(2*dd+nn)//(2*nn)
        if q==0:break
        v=[a-q*b for a,b in zip(v,u)];steps+=1
    require(dot(u,u)<=dot(v,v) and 2*abs(dot(u,v))<=dot(u,u), 'isotropic_omega: dot(u, u) <= dot(v, v) and 2 * abs(dot(u, v)) <= dot(u, u)')
    return u,v,steps

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18)
    G=fmpz_poly(list(M.signs(r)));NG=eval_hom(G,A,B,T-1);mod=B**T
    mu=NG*pow(A,-T,mod)%mod;z0=(NG-A**T*mu)//mod
    u,v,steps=gauss([1,B*mu,B*z0],[0,B*mod,-B*A**T])
    for z in (u,v):
        require(z[1]%B==z[2]%B==0, 'isotropic_omega: z[1] % B == z[2] % B == 0')
        require(z[0]*NG==A**T*(z[1]//B)+mod*(z[2]//B), 'isotropic_omega: z[0] * NG == A ** T * (z[1] // B) + mod * (z[2] // B)')
    # The original Omega coordinates have determinant B^T; changes are unimodular.
    require(abs(u[0]*v[1]-v[0]*u[1])==B*mod, 'isotropic_omega: abs(u[0] * v[1] - v[0] * u[1]) == B * mod')
    nn=dot(u,u);rhs=3*B**(2*h)
    deficit=max(0,(rhs.bit_length()-nn.bit_length()+1)//2)
    while (nn << (2*deficit))<rhs:deficit+=1
    while deficit>0 and (nn << (2*(deficit-1)))>=rhs:deficit-=1
    # Every nonzero point has L_B >= ||u||_2/sqrt(3) >= B^h / 2^deficit.
    require((nn << (2*deficit))>=rhs, 'isotropic_omega: nn << 2 * deficit >= rhs')
    centered=.5*(T+1)*log2(B)-.5*log2(nn)
    out={'k':k,'a':a,'gauss_steps':steps,'certified_deficit_bits':deficit,
         'log2_shortest_euclidean':.5*log2(nn),'centered_deficit_bits':centered,
         'shortest_primitive_content':str(reduce(gcd,map(abs,(u[0],u[1]//B,u[2]//B))))}
    print(json.dumps(out),flush=True)
    return out

if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [3,4,5]):
        for a in (3,5):run(k,a)
