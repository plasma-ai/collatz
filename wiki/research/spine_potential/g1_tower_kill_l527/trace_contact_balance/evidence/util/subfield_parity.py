"""Full coupled-cut inverse image; exact congruence lattice and content tests."""
import sys,json
from pathlib import Path
from common import *
from flint import fmpz_mat,fmpq_mat
from functools import reduce

def gf2_rows(rows,n):
    piv={}
    for row in rows:
        v=sum((int(x)&1)<<i for i,x in enumerate(row))
        while v:
            p=(v&-v).bit_length()-1
            if p in piv:v^=piv[p]
            else:
                piv[p]=v
                break
    return piv

def cong_kernel(rows,n):
    piv=gf2_rows(rows,n)
    for p in sorted(piv,reverse=True):
        for j in piv:
            if j<p and ((piv[j]>>p)&1):piv[j]^=piv[p]
    out=[]
    for j in range(n):
        a=[0]*n
        if j in piv:a[j]=2
        else:
            a[j]=1
            for p in piv:a[p]=(piv[p]>>j)&1
        out.append(a)
    require(all(sum(a[j]*r[j] for j in range(n))%2==0 for a in out for r in rows), 'subfield_parity: all((sum((a[j] * r[j] for j in range(n))) % 2 == 0 for a in out for r in rows))')
    return fmpz_mat(out),len(piv)

def sigma_for(k):
    T,r,c,b,h=params(k);mod=M.MODULI[r]
    mul=lambda x,y:M.mul(x,y,mod,r)
    x=1; powers=[]
    for i in range(T):powers.append(x);x=mul(x,2)
    beta=powers[2**k+1];x=1;sigma=[]
    for i in range(2**k-1):
        a=x;tr=0
        for j in range(k):tr^=a;a=mul(a,a)
        require(tr in (0,1), 'subfield_parity: tr in (0, 1)')
        sigma.append(1-2*tr);x=mul(x,beta)
    return sigma

def Ds_apply(v,k,sigma):
    l=2**k-1;n=2**k+1
    return [sum(sigma[(i-j)%l]*v[j*n+a] for j in range(l)) for i in range(l) for a in range(n)]

def psi(v,k):
    T,r,c,b,h=params(k);e=M.signs(r)
    q=v[:h+1]
    ell=sum(q[j]*e[T-j] for j in range(1,h+1))
    require((ell+q[0])%2==0, 'subfield_parity: (ell + q[0]) % 2 == 0')
    return [q[0],(ell+q[0])//2]

def run(k):
    T,r,c,b,h=params(k);p=2**(k-1);sigma=sigma_for(k)
    base=load_basis(k)['P']
    rank=len(base); P=fmpz_mat(base)
    DB=fmpz_mat([Ds_apply(v[:h+1]+[0]*(T-h-1),k,sigma) for v in base])
    E=fmpz_mat([[int(i==j) for j in range(rank)] for i in range(rank)])
    steps=[]
    for t in range(k-1):
        W=E*DB
        require(all(int(x)%2**t==0 for row in W.tolist() for x in row), 'subfield_parity: all((int(x) % 2 ** t == 0 for row in W.tolist() for x in row))')
        constraints=[[int(W[j,i])//2**t for j in range(rank)] for i in range(T)]
        H,rr=cong_kernel(constraints,rank)
        E=H*E
        steps.append(rr)
    X=E*P
    require(all(int(x)%p==0 for row in (E*DB).tolist() for x in row), 'subfield_parity: all((int(x) % p == 0 for row in (E * DB).tolist() for x in row))')
    Z=fmpz_mat([[int(x)//p for x in row] for row in (E*DB).tolist()])
    Zr,U=Z.lll(transform=True)
    Xr=U*X
    rows=[[int(x) for x in row] for row in Xr.tolist()]
    pp=[psi(v,k) for v in rows]
    content=reduce(gcd,(abs(x) for v in rows for x in v),0)
    divided=[[x//content for x in v] for v in rows]
    ppd=[psi(v,k) for v in divided]
    least=lambda data:next((j for j in range(1,len(data)+1) if len(gf2_rows(data[:j],2))==2),None)
    out={'k':k,'rank':rank,'p':p,'congruence_ranks':steps,'image_index_log2':sum(steps),
    'full_image_content':content,'binary_image_rank':len(gf2_rows(pp,2)),
    'first_two_classes':least(pp),'divided_binary_rank':len(gf2_rows(ppd,2)),'divided_first_two':least(ppd),
    'Z_log2_minmax':[min(.5*log2(sum(int(x)**2 for x in row)) for row in Zr.tolist()),max(.5*log2(sum(int(x)**2 for x in row)) for row in Zr.tolist())],
    'full_pair_log2_minmax':[min(.5*log2(sum(x*x for x in v)) for v in rows),max(.5*log2(sum(x*x for x in v)) for v in rows)],
    'psi_divided_first10':ppd[:10]}
    (OUTPUT/f'subfield_parity_{k}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
    return out
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [4,5]):run(k)
