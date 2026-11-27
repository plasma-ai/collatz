"""Exact full evaluated image index in Omega, with no selected-space claim."""
import sys,json
from pathlib import Path
from root_line_repair import *

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18)
    G=fmpz_poly(list(M.signs(r)));NG=eval_hom(G,A,B,T-1);mod=B**T
    mu=NG*pow(A,-T,mod)%mod
    rows=load_basis(k)['P']
    vals=[]
    for v in rows:
        Q=fmpz_poly(v[:h+1]);R=fmpz_poly(v[h+1:]);S=(Q*G-R).right_shift(T)
        x=eval_hom(Q,A,B,h);y=eval_hom(S,A,B,h-1);z=eval_hom(R,A,B,h-1)
        require(x*NG==A**T*y+mod*z, 'evaluation_image: x * NG == A ** T * y + mod * z')
        require((y-mu*x)%mod==0, 'evaluation_image: (y - mu * x) % mod == 0')
        vals.append((x,(y-mu*x)//mod))
    index=0
    for i in range(len(vals)):
        for j in range(i):
            index=gcd(index,abs(vals[i][0]*vals[j][1]-vals[j][0]*vals[i][1]))
            if index==1:break
        if index==1:break
    require(index>0, 'evaluation_image: index > 0')
    out={'k':k,'a':a,'image_index':str(index),'log2_index':log2(index),'rows_to_certify_index':i+1}
    print(json.dumps(out),flush=True)
    return out
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [3,4,5]):
        for a in (3,5):run(k,a)
