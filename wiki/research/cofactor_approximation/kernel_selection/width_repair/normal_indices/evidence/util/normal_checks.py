"""Exact normal-index certificates, with a fixed source in each family.

Finite binary sources are reconstructed through a specified finite horizon.
They are never described as infinite ordinary sources. No numerical rank,
LLL nonexistence claim, or unrecorded denominator is used.
"""
import json
import math
import random
import sys
from fractions import Fraction as Q
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'
UTIL = Path(__file__).resolve().parents[3] / 'evidence/util'
sys.path.insert(0, str(UTIL))
from width_tools import matrix, value


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def chain(b0, eps, p, q):
    b = [b0]
    for e in eps:
        top = p*b[-1] + (p-q)*e
        require(top % q == 0, 'ordinary endpoint')
        b.append(top//q)
    w = [b[i]+e for i,e in enumerate(eps)]
    require(all(x > 0 and x % q == 0 for x in w), 'positive q-divisible source')
    return b, w


def finite_binary(eps):
    p,q,R = 243,128,115
    mod = q**len(eps)
    # Equivalent to -R sum eps_i q^i / p^(i+1), modulo q^N.
    a = -R*sum(e*pow(q,i,mod)*pow(pow(p,i+1,mod),-1,mod)
               for i,e in enumerate(eps)) % mod
    b0 = a + mod*((-9-a)*pow(mod,-1,R) % R)
    require(b0 > 0 and (b0+9) % R == 0, 'positive GE_bin source class')
    b,w = chain(b0,eps,p,q)
    v = [(x+9)//R for x in b]
    require(all((x+9) % R == 0 for x in b), 'ordinary original coordinates')
    require(all(q*v[i+1] == p*v[i]-9+e for i,e in enumerate(eps)), 'GE_bin equation')
    physical = 36*v[0]-5
    for j,e in enumerate(eps):
        word = '1101110' if e else '1110110'
        for bit in word:
            require(physical > 0 and physical % 2 == int(bit), 'literal GE_bin guard')
            physical = (3*physical+1)//2 if bit == '1' else physical//2
        require(physical == 36*v[j+1]-5, 'literal GE_bin endpoint at the same original')
    return b,w


def ternary(b0, length):
    eps,b = [],b0
    for _ in range(length):
        e = -4*b % 3
        eps.append(e)
        b = (4*b+e)//3
    B,W = chain(b0,eps,4,3)
    return eps,B,W


def normal_certificate(eps,w,r,p,q,b0,A):
    H = flint.fmpz_mat([[w[i+j] for i in range(r)] for j in range(r)])
    D = int(H.det())
    if not D:
        return {'r':r,'normal':False}
    M = matrix(eps,r,r-1) if r > 1 else flint.fmpz_mat(0,1)
    require(M.rank() == r-1, 'rank of the shortened digit matrix')
    Z,k = M.nullspace()
    require(k == 1, 'one-dimensional shortened kernel')
    f = [int(Z[i,0]) for i in range(r)]
    content = math.gcd(*f)
    require(content > 0, 'nonzero kernel vector')
    f = [x//content for x in f]
    i0 = next(i for i,x in enumerate(f) if x)
    minor = flint.fmpz_mat([[int(M[j,i]) for i in range(r) if i != i0]
                          for j in range(r-1)])
    ci = (-1)**i0*int(minor.det()) if r > 1 else 1
    require(ci % f[i0] == 0, 'complete integer cofactor quotient')
    signed_content = ci//f[i0]
    if signed_content < 0:
        f = [-x for x in f]
    g = abs(signed_content)
    require(g > 0, 'positive gcd of maximal minors')
    if r <= 12:
        cofactors = []
        for i0 in range(r):
            T = flint.fmpz_mat([[int(M[j,i]) for i in range(r) if i != i0]
                               for j in range(r-1)])
            cofactors.append((-1)**i0*int(T.det()) if r > 1 else 1)
        require(cofactors == [g*x for x in f], 'every signed maximal minor')
        require(math.gcd(*cofactors) == g, 'full minor gcd, no missing factor')
    N = sum(f[i]*w[i] for i in range(r))
    require(D == g*N and N != 0, 'Hankel determinant equals g times source value')
    require(N % q**r == 0, 'complete q^r divisibility of primitive source value')
    source_values = [sum(f[i]*w[i+j] for i in range(r)) for j in range(r)]
    require(all(Q(x) == Q(p,q)**j*N for j,x in enumerate(source_values)), 'all constant-column shifts')
    F = sum(map(abs,f))
    G = value(f,p,q)
    if A == 1:
        require((g*F)**2*2**(2*r-2) <= r**(r+2), 'binary maximal-minor Hadamard bound')
    # Propagate through all r source shifts before estimating the real tail.
    Ap = A*Q(q,p)**r
    require(abs(N) <= (b0+A)*abs(G)+Ap*F, 'original-height bound at the last shift')
    require(Q(F)*((b0+A)*Q(p,q)**(r-1)+Ap) >= q**r, 'necessary coefficient height')
    if A*F < p**r:
        require(G != 0, 'automatic geometric nonvanishing below p^r/A')
    lower = None if G == 0 else (Q(q**r)-Ap*F)/abs(G)-A
    if lower is not None:
        require(b0 >= lower, 'certified same-original floor')
    return {'r':r,'normal':True,'primitive_f':f,'minor_gcd':g,
            'hankel_det':D,'source_value':N,'source_value_over_qr':N//q**r,
            'norm':F,'log_norm_per_r':math.log(F)/r,
            'value':str(G),'source_lower':None if lower is None else str(lower)}


def run():
    length = 260
    rows = []
    for saved in json.loads((HERE/'assets/binary_sources.json').read_text()):
        name,eps = saved['name'],saved['eps']
        require(saved['finite_horizon']==length and len(eps)==length, 'finite binary horizon')
        b,w = finite_binary(eps)
        require(b[0]==saved['b0'] and (b[0]+9)//115==saved['v0'], 'retained same original')
        records = [normal_certificate(eps,w,r,243,128,b[0],1)
                   for r in list(range(1,17))+[24,32,40,48,64,80,96,128]]
        row = {'name':name,'finite_horizon':length,'eps':eps,'b0':b[0],
               'v0':(b[0]+9)//115,'records':records}
        # Zero extension is a real bounded-tail device, not a new ordinary path.
        last,extra = b[-1],0
        while last % 128 == 0:
            last = 243*last//128
            extra += 1
            require(extra <= b[-1].bit_length(), 'finite positive valuation')
        require(243*last % 128 != 0, 'zero extension eventually leaves the integers')
        row['zero_extension_first_noninteger_transition'] = length+extra+1
        if name == 'binary_random':
            z = next(x for x in records if x['r'] == 128)
            require(z['normal'] and z['minor_gcd'] == 1, 'primitive finite binary witness')
            require(z['norm'] > 4**128, 'binary-only 4^r cofactor bound is false')
            require(z['norm']*243**128 < 16384**128,
                    'this witness does not refute the larger GE_bin threshold')
            row['four_power_bound_refutation'] = {'r':128,'norm':z['norm'],'minor_gcd':1}
            witness=json.loads((HERE/'assets/primitive_height_witness.json').read_text())
            require(all(z[k]==witness[k] for k in ('r','primitive_f','minor_gcd','hankel_det','source_value','norm')),
                    'retained primitive lower certificate')
        rows.append(row)
        print(name,[(x['r'],x.get('minor_gcd'),round(x.get('log_norm_per_r',0),4))
                    for x in records],flush=True)
    for b0 in (1,7,106):
        eps,b,w = ternary(b0,length)
        records = [normal_certificate(eps,w,r,4,3,b0,2) for r in range(1,81)]
        row = {'name':f'ternary_{b0}','finite_horizon':length,'eps':eps,'b0':b0,
               'records':records}
        rows.append(row)
        normal = [x for x in records if x['normal']]
        require(normal,'control has normal indices')
        print(row['name'],'normal',len(normal),'minor_gcd_one',sum(x['minor_gcd']==1 for x in normal),
              'last',[(x['r'],x['minor_gcd'],round(x['log_norm_per_r'],4)) for x in normal[-5:]],flush=True)
    (OUT/'normal_indices.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('PASS normal-index certificates',sum(len(x['records']) for x in rows),flush=True)


    return rows
