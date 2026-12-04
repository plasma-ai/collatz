"""Exact first tests for degree transfer and critical-group collisions.

No search result is used as a universal proof. Every lift has one original.
The 12-dimensional example has three four-state permutation components.
"""
import json
from pathlib import Path
import numpy as np
from fractions import Fraction

D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def require(c, msg):
    if not c:
        raise ValueError(msg)

def S(n):
    x = 3*n+1
    return x//(x & -x)

def lift(y,e,K):
    q=3**e
    require((2**(K-1)*y+1)%q == 0, 'lift congruence')
    u=(2**(K-1)*y+1)//q
    n=2**e*u-1
    path=[n]
    for i in range(e):
        z=3*path[-1]+1
        require((z & -z).bit_length()-1 == (1 if i<e-1 else K), 'valuation')
        path.append(S(path[-1]))
    require(path[-1]==y and min(path)>1, 'positive literal endpoints')
    if n%3==0:
        path=path[1:]
    require(all(x%2 and x%3 for x in path), 'unit path')
    return path

rare=[]
for e in range(2,7):
    t=2*3**(e-1)-1
    y=2**t-1
    path=lift(y,e,2)
    def value(n):
        w=bin(n)[2:]
        return 1+(len(w) if '0' not in w else 0)
    require(value(path[0]) < value(y), 'rare-degree first test must fail payment')
    rare.append({'e':e,'target_bits':t,'source':str(path[0]),'target':str(y),
                 'odd_steps':len(path)-1,'source_value':value(path[0]),'target_value':value(y)})

def mats():
    aa=[]
    for digit in range(2):
        P=np.zeros((4,4),dtype=object)
        for i in range(4):
            P[i,i^(1<<digit)]=1
        A=np.zeros((12,12),dtype=object)
        for layer in range(3):
            A[4*layer:4*layer+4,4*layer:4*layer+4]=P
        if digit==0:
            A[0,4]=2
        else:
            A[7,11]=1
        aa.append(A)
    return aa

def product(word, aa):
    V=np.eye(12,dtype=object)
    for digit in map(int,word):
        V=V@aa[digit]
    return V

if __name__=='__main__':
    aa=mats()
    a,b='00111100','11000011'
    V,W=product(a,aa),product(b,aa)
    require(np.array_equal(V,W), 'full matrix collision')
    N=V-np.eye(12,dtype=object)
    require(not np.any(N@N@N) and np.any(N@N), 'degree exactly two')
    require(int(a[::-1],2)%3==int(b[::-1],2)%3==0, 'complete residue collision')
    initial=np.r_[np.ones(4,dtype=object),np.zeros(8,dtype=object)]
    final=np.r_[np.zeros(8,dtype=object),np.ones(4,dtype=object)]
    iv=initial@product('11',aa)
    fv=product('1',aa)@final
    coefficients=[int(iv@fv),int(iv@N@fv),int(iv@(N@N)@fv)]
    seq=[]
    for t in range(1,10):
        exact=int(iv@np.linalg.matrix_power(V,t)@fv)
        predicted=coefficients[0]+coefficients[1]*t+coefficients[2]*t*(t-1)//2
        require(exact==predicted, 'polynomial formula')
        w='11'+a*t+'1'
        y=int(w[::-1],2)
        require(y>1 and y%2 and y%3, 'canonical unit collision family')
        seq.append({'t':t,'bits':len(w),'readout':exact})
    # A linear terminal-gated body is covered by the construction, too.
    parity=[]
    for t in range(1,10):
        for word in ['0110','1001']:
            w='101'+word*t+'11'
            n=int(w[::-1],2)
            require(n%2 and n%3 and w.count('1')%2==0, 'parity and unit gate')
            require(1+len(w)==4*t+6, 'linear collision output')
        parity.append({'t':t,'value':4*t+6})
    out={'rare_degree_countermodels':rare,'group_order':4,'matrices':[A.tolist() for A in aa],
         'blocks':[a,b],'collision_product':V.tolist(),
         'readout_coefficients_in_binomial_basis':coefficients,
         'degree_two_family':seq,'terminal_parity_linear_family':parity,
         'standing':'exact examples, not a universal transfer check'}
    (D/'degree_examples.json').write_text(json.dumps(out,indent=2)+'\n')
    print({'rare_paths':len(rare),'collision_blocks':[a,b],'binomial_coefficients':coefficients,
           'degree_two_examples':seq,'parity_examples':len(parity)},flush=True)
