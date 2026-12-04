"""Prescribed ternary valuation in a full integral window kernel.

The basis and exact Gram--Schmidt bound certify an inhomogeneous coset.
No claim of an all-height covering-radius estimate is made.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
import sys

from window_arithmetic import A, B, M, d, c0, CORPUS, ROOT, need, kernel, codes
from flint import fmpz_mat

def vp(x,p):
    if not x:
        return None
    s=0
    while x%p == 0:
        s+=1
        x//=p
    return s

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def gs(rows):
    ortho=[]
    norms=[]
    for row in rows:
        v=list(map(F,row))
        for previous,norm in zip(ortho,norms):
            mu=dot(row,previous)/norm
            v=[x-mu*y for x,y in zip(v,previous)]
        norm=dot(v,v)
        need(norm>0,'independent full kernel basis')
        ortho.append(v)
        norms.append(norm)
    return ortho,norms

def ceil_sqrt(q):
    a=isqrt(q.numerator//q.denominator)
    return a if a*a >= q else a+1

def select(bits, values, t, w, N, source_cap):
    h=40*t-1
    P=3**(h+1)
    rows=kernel(bits,t,w,N)
    # The residue is computed using past digits alone, not actual values.
    past=[M*d*sum(A**(t-1-j)*B**j*bits[i+j] for j in range(t))
          *pow(B,-t,P)%P for i in range(N)]
    residues=[dot(row,past)%P for row in rows]
    need(all(dot(row,values[t:t+N])%P == val for row,val in zip(rows,residues)),
         'past functional equals actual source functional')
    g=min((vp(v,3) for v in residues if v), default=h+1)
    if g>h:
        return {'t':t,'w':w,'N':N,'h':h,'feasible':False,'g':g}
    pivot=next(i for i,x in enumerate(residues) if x and vp(x,3)==g)
    rows[0],rows[pivot]=rows[pivot],rows[0]
    residues[0],residues[pivot]=residues[pivot],residues[0]
    modulus=P//3**g
    inverse=pow(residues[0]//3**g,-1,modulus)
    zero_basis=[[modulus*x for x in rows[0]]]
    for row,val in zip(rows[1:],residues[1:]):
        multiplier=(val//3**g*inverse)%modulus
        zero_basis.append([x-multiplier*y for x,y in zip(row,rows[0])])
    target_multiplier=3**(h-g)*inverse%modulus
    target=[target_multiplier*x for x in rows[0]]
    raw=fmpz_mat(zero_basis)
    reduced, transform=raw.lll(transform=True)
    need(transform*raw == reduced and abs(int(transform.det()))==1,'same congruence lattice')
    basis=[list(map(int,row)) for row in reduced.tolist()]
    need(all(dot(row,past)%P == 0 for row in basis),'homogeneous ternary coset lattice')
    orthogonal,norms=gs(basis)
    c=target[:]
    for row,ortho,norm in reversed(list(zip(basis,orthogonal,norms))):
        q=dot(c,ortho)/norm
        nearest=(2*q.numerator+q.denominator)//(2*q.denominator)
        c=[x-nearest*y for x,y in zip(c,row)]
    H=sum(map(abs,c))
    bound=ceil_sqrt(F(N,4)*sum(norms))
    need(H<=bound,'exact Gram--Schmidt inhomogeneous norm bound')
    need(all(dot(c,bits[t+j:t+j+N])==0 for j in range(w)), 'forward exact window contacts')
    need(dot(c,past)%P == 3**h,'prescribed past residue')
    Z=dot(c,values[t:t+N])
    need(Z != 0 and Z % B**w == 0 and vp(Z,3) == h,'nonzero actual integer with both divisors')
    maxdigit=max(bits)
    boundaries=[dot(c,bits[j:j+N]) for j in range(t)]
    k=0
    backward=[]
    for r,j in enumerate(range(t-1,0,-1),1):
        numerator=boundaries[j]+B*k
        need(numerator%A == 0,'reverse carry integrality')
        k=numerator//A
        backward.append(k)
        need(abs(k)*M*A**r <= H*maxdigit*(A**r-B**r),'contracting reverse carry height')
    terminal=boundaries[0]+B*k
    need(terminal%3**21 == (B**t*pow(M,-1,3**21)*3**20)%3**21,
         'fixed modulus reverse-carry terminal')
    D=max(i for i,x in enumerate(c) if x)
    need(abs(Z)*B**(t+D)<=H*A**(t+D)*source_cap,'height paid at original cap')
    need(B**(w+t+D)*3**h<=H*A**(t+D)*source_cap,'no false exclusion of finite source')
    # Generic cover bound is the proved bound, while H is a certificate only.
    need(B**(w+t+N-1)*3**h<=bound*A**(t+N-1)*source_cap,'cover bound also pays full source')
    return dict(t=t,w=w,N=N,h=h,g=g,feasible=True,H=str(H),H_bits=H.bit_length(),
                cover_bound=str(bound),cover_bits=bound.bit_length(),D=D,
                modulus_index=str(modulus),coefficients=c,Z=str(Z),
                past_residue=str(3**h),source_cap=str(source_cap),
                backward_carries=backward,backward_max=max(map(abs,backward),default=0),
                terminal_boundary=str(terminal),maxdigit=maxdigit,
                paid_margin_positive=False)

def main():
    assets=CORPUS/'windows/assets'
    words=codes(640)
    out={'native':[],'control':[],'periodic':[]}
    for item in json.loads((assets/'actual_sources.json').read_text()):
        bits=words[item['code']][:item['L']]
        values=[int(item['Y0'])]
        for e in bits:
            numerator=A*values[-1]+M*d*e
            need(numerator%B == 0,'same original path')
            values.append(numerator//B)
        tests=[select(bits,values,t,16,32,values[0]+d) for t in (1,2,4,8)]
        out['native'].append(dict(code=item['code'],original=item['source'],
                                  atom_numerator=4,atom_denominator=item['atom_denominator'],
                                  tests=tests))
        print(item['code'],[(x['t'],x['g'],x.get('H_bits'),x.get('cover_bits')) for x in tests],flush=True)
    y=1
    bits=[]
    values=[M*y+c0]
    inverse=pow(d,-1,B)
    for _ in range(64):
        e=-(A*y+c0)*inverse%B
        y=(A*y+c0+d*e)//B
        bits.append(e)
        values.append(M*y+c0)
    cap=values[0]+d*(B-1)
    for t in (1,2,4,8):
        row=select(bits,values,t,8,16,cap)
        out['control'].append(row)
        print('control',t,row['g'],row.get('H_bits'),row.get('cover_bits'),flush=True)
    periodic=json.loads((assets/'periodic_source.json').read_text())
    word=json.loads((assets/'large_index.json').read_text())[1]['word']
    bits=(word*((periodic['L']+len(word)-1)//len(word)))[:periodic['L']]
    values=[int(periodic['Y0'])]
    for e in bits:
        numerator=A*values[-1]+M*d*e
        need(numerator%B == 0,'same periodic original')
        values.append(numerator//B)
    for w in (7,6):
        for t in (1,2,4,8):
            row=select(bits,values,t,w,2*w,values[0]+d)
            if row['feasible']:
                lower=3**(row['h']-19)
                need(int(row['H'])>=lower,'periodic one-boundary coefficient lower bound')
                row['coefficient_lower_bound']=str(lower)
            out['periodic'].append(row)
            print('periodic',w,t,row['feasible'],row['g'],row.get('H_bits'),flush=True)
    (ROOT/'past_coset.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
