"""Exact rank-two affine image and saturated window-kernel deflation."""
import json
from math import gcd
from window_arithmetic import A,B,M,d,CORPUS,ROOT,codes,need,kernel
from flint import fmpz_mat

def int_kernel(matrix):
    h,u=matrix.hnf(transform=True)
    need(u*matrix==h and abs(int(u.det()))==1,'full kernel HNF')
    rows=[[int(u[i,j]) for j in range(matrix.nrows())] for i in range(matrix.nrows())
          if all(h[i,j]==0 for j in range(matrix.ncols()))]
    return fmpz_mat(rows) if rows else None

def nonzero_rows(matrix):
    return [list(map(int,row)) for row in matrix.tolist() if any(row)]

def analyze(bits,values,t,w,N):
    D=N-1
    K=fmpz_mat(kernel(bits,t,w,N))
    smaller=fmpz_mat(kernel(bits,t,w+1,N-1))
    pairs=[]
    for m in range(N):
        U=A**m*B**(D-m)
        V=sum(A**(m-1-j)*B**(D-m+j)*bits[t+j] for j in range(m))
        need(B**D*values[t+m]==U*values[t]+M*d*V,'literal affine coefficient image')
        pairs.append([U,V])
    Phi=fmpz_mat(pairs)
    image=K*Phi
    rank=image.rank()
    hh,tt=image.hnf(transform=True)
    need(tt*image==hh and abs(int(tt.det()))==1,'full image lattice')
    G=nonzero_rows(hh)
    lifted=tt*K
    exact=int_kernel(fmpz_mat([bits[t+i:t+i+w]+pairs[i] for i in range(N)]))
    deflated=[]
    for row in smaller.tolist():
        row=list(map(int,row))
        c=[-A*row[0]]+[B*row[i-1]-A*row[i] for i in range(1,N-1)]+[B*row[-1]]
        hnorm=sum(map(abs,row))
        cnorm=sum(map(abs,c))
        need(M*hnorm<=cnorm<=(A+B)*hnorm,'deflation norm equivalence')
        need(sum(c[i]*values[t+i] for i in range(N))==0,'source-free exact zero')
        deflated.append(c)
    deflated=fmpz_mat(deflated)
    need(nonzero_rows(deflated.hnf())==nonzero_rows(exact.hnf()),'same saturated exact-zero lattice')
    det=abs(int(fmpz_mat(G).det())) if rank==2 else None
    extra=None
    if rank==2:
        need(det%B**(D+w)==0,'binary divisibility in full image index')
        extra=det//B**(D+w)
    rows=nonzero_rows(lifted)
    return dict(t=t,w=w,N=N,kernel_rank=K.nrows(),image_rank=rank,
                exact_zero_rank=exact.nrows(),smaller_rank=smaller.nrows(),
                image_basis=[[str(x) for x in row] for row in G],
                image_determinant=str(det),image_extra_index=str(extra),
                image_extra_bits=extra.bit_length() if extra else None,
                image_lifts=rows[:rank],same_lattice=True)

def main():
    assets=CORPUS/'windows/assets'
    words=codes(640)
    out=[]
    for item in json.loads((assets/'actual_sources.json').read_text()):
        name=item['code']; bits=words[name][:item['L']]
        values=[int(item['Y0'])]
        for bit in bits:
            x=A*values[-1]+M*d*bit
            need(x%B==0,'same literal source')
            values.append(x//B)
        rows=[]
        for w,t in ((8,1),(8,8),(8,16),(12,4),(12,16)):
            row=analyze(bits,values,t,w,2*w)
            rows.append(row)
            print(name,w,t,'ranks',row['kernel_rank'],row['image_rank'],row['exact_zero_rank'],
                  'extra_index_bits',row['image_extra_bits'],flush=True)
        out.append(dict(code=name,original=item['source'],tests=rows))
    (ROOT/'deflation.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
