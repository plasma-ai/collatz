"""Exact checks of the prime-power factorization and finite shifted detector."""
import json
from pathlib import Path

from sympy import Poly, factorint, resultant, symbols
from algebra_tests import require, norm
from norm_tests import full_data, shifted_norm

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
T,U=symbols('T U')
fixtures=[(1,2,2),(1,1,3),(1,1,1,1,1,5),(1,2,3,2),
          (1,1,1,1,2,2,1,4),(1,1,1,2,1,1,3,3),
          (1,1,1,3,2,1,2,2)]
require(norm([-1,1,0],2)==1,'proper-conjugate counterexample norm')
records=[]
for w in fixtures:
    K=len(w); A=sum(w); D,N,co=full_data(w)
    F=sum(a*T**j for j,a in enumerate(co))
    h=sum(3**j*T**(K-1-j) for j in range(K))
    H=Poly(resultant(h,F+U*(T-3),T),U)
    Q=Poly(resultant(T**K-(1<<A),F+U*(T-3),T),U)
    require(H.degree()==K-1,'H degree')
    require(H.LC()==(-1)**(K-1)*K*3**(K-1),'H leading coefficient')
    require(all(int(c)%D==0 for c in (Q-N*H).all_coeffs()),'factorization modulo full D')
    vals=[int(Q.eval(t)) for t in range(K)]
    require(vals==[shifted_norm(w,t) for t in range(K)],'independent determinant values')
    primes=[]
    for pp,ee in factorint(D).items():
        p,e=int(pp),int(ee); pe=p**e
        defect=(N%pe!=0)
        witness=next((t for t,v in enumerate(vals) if v%pe),None)
        if p>K and defect:
            require(witness is not None,'large-prime conditional detector')
        primes.append(dict(p=p,e=e,defect=defect,large_prime=p>K,witness=witness))
    records.append(dict(word=list(w),D=D,N=N,leading_coefficient=int(H.LC()),
                        residues=[v%D for v in vals],primes=primes))
(HERE/'prime_family_tests.json').write_text(json.dumps(records,indent=2)+'\n')
print('checked exact norm polynomial and prime-power detector on',len(records),'complete words')
