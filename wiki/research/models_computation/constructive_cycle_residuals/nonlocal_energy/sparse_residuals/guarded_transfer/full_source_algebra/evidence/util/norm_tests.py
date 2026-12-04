"""Selected-prime and shifted-norm first tests, keeping the full conductor."""
import json
from math import gcd
import os
from pathlib import Path

from sympy import Poly, factor_list, symbols
from algebra_tests import source, norm, words, require

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
T=symbols('T')


def full_data(w):
    D,ns,ss=source(w)
    K=len(w)
    F=[0]*K
    for j in range(K):
        F[K-1-j]=1<<ss[j]
    return D,ns[0],F


def shifted_norm(w,t):
    D,N,F=full_data(w)
    F[0]-=3*t
    if len(w)>1:
        F[1]+=t
    else:
        F[0]+=(1<<sum(w))*t
    return norm(F,1<<sum(w))


def prime_diagnostic(w):
    D,N,F=full_data(w)
    K=len(w); A=sum(w)
    out=dict(word=list(w),D=D,N=N,N_mod_D=N%D,primes=[])
    polynomial=sum(a*T**j for j,a in enumerate(F))
    for p in (7,233):
        f=Poly(T**K-(1<<A),T,modulus=p)
        sf=Poly(polynomial,T,modulus=p)
        shared=f.gcd(sf)
        factors=factor_list(shared.as_expr(),modulus=p)[1]
        roots=[r for r in range(p) if f.eval(r)%p==0]
        root_table=[dict(root=r,F_mod_p=int(sf.eval(r)%p),selected=(r==3)) for r in roots]
        shifts=[]
        for t in range(4):
            sg=sf+Poly(t*(T-3),T,modulus=p)
            shifts.append(dict(t=t,gcd=str(f.gcd(sg).as_expr()),
                               norm_mod_p=shifted_norm(w,t)%p))
        out['primes'].append(dict(p=p,F_at_selected=N%p,
                                  common_factors=[(str(v),m) for v,m in factors],
                                  root_table=root_table,shifts=shifts))
    out['shift_norm_mod_D']={str(t):shifted_norm(w,t)%D for t in range(-2,4)}
    return out


def main():
    print('pid',os.getpid(),flush=True)
    diagnostics=[prime_diagnostic(w) for w in [(1,1,1,1,2,2,1,4),
                 (1,1,1,2,1,1,3,3),(1,1,1,3,2,1,2,2)]]
    print(json.dumps(diagnostics,indent=2),flush=True)
    cells=[]; survivors=[]; count=0; norm_spurious=0; plus_spurious=0
    for K in range(2,11):
        A0=(3**K).bit_length()
        for A in range(A0,A0+3):
            D=(1<<A)-3**K
            cell=dict(K=K,A=A,D=D,words=0,source_integral=0,norm_integral=0,
                      plus_norm_integral=0)
            for w in words(K,A):
                DD,N,F=full_data(w)
                require(DD==D,'cell conductor')
                cell['words']+=1; count+=1
                if N%D==0:
                    cell['source_integral']+=1
                if norm(F,1<<A)%D:
                    continue
                cell['norm_integral']+=1
                if N%D: norm_spurious+=1
                if shifted_norm(w,1)%D:
                    continue
                cell['plus_norm_integral']+=1
                if N%D:
                    plus_spurious+=1
                    if len(survivors)<12:
                        survivors.append(dict(word=list(w),D=D,N=N,
                          residues={str(t):shifted_norm(w,t)%D for t in range(-2,5)}))
            cell['uniform_hit_prediction']=cell['words']/D
            cells.append(cell)
    result=dict(prime_diagnostics=diagnostics,cells=cells,words=count,
                norm_spurious=norm_spurious,plus_spurious=plus_spurious,
                two_norm_survivors=survivors)
    (HERE/'norm_tests.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['prime_diagnostics','cells']},indent=2))


if __name__=='__main__':
    main()
