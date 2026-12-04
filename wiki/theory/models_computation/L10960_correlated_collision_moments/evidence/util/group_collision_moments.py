"""Exact division moments for a critical C2 x C2, degree-two collision.

Full products agree before filtering. Canonical outputs and n=2 mod3 are
part of the division transducer. Characteristic/projector arithmetic is exact.
"""
import json, math
from pathlib import Path
from collections import deque
from fractions import Fraction
import sympy as sp
from flint import fmpz_mat, fmpq_mat
import numpy as np
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'L10957_payer_polynomial_degree_transfer/evidence/util'))
from degree_examples import mats, product, require, S

D=Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)
aa=mats()
blocks=['00111100'+w+'01' for w in ['011010','101001']]
VV=[product(w,aa) for w in blocks]
require(np.array_equal(*VV),'full product equality')
V=VV[0]
N=V-np.eye(12,dtype=object)
require(not np.any(N@N@N) and np.any(N@N),'degree two')
require(all(len(w)%2==0 and int(w[::-1],2)%3==0 for w in blocks),'residue collision')

initial=np.r_[np.ones(4,dtype=object),np.zeros(8,dtype=object)]
final=np.r_[np.zeros(8,dtype=object),np.ones(4,dtype=object)]
iv=initial@product('11',aa)
fv=product('1',aa)@final
binom=[int(iv@fv),int(iv@N@fv),int(iv@(N@N)@fv)]
t=sp.Symbol('t')
target=sp.expand(binom[0]+binom[1]*t+binom[2]*t*(t-1)/2)

def step(state,word,phase=0):
    c,r=state
    out=''
    for d in map(int,word):
        b=c%2
        c=(c+8*d-9*b)//2
        r=(r+(1 if phase==0 else -1)*b)%3
        phase^=1
        out+=str(b)
    return (c,r),out

start,low=step((-5,0),'11')
require(start==(-2,0) and low=='11','initial division')
states=[start]
idx={start:0}
trans={}
for st in states:
    for word in blocks:
        dest,out=step(st,word)
        if dest not in idx:
            idx[dest]=len(states)
            states.append(dest)
        trans[st,word]=(dest,out)
k=len(states)
dim=12*k
B=fmpz_mat(dim,dim)
C=fmpz_mat(k,k)
base=fmpz_mat(4*k,4*k)
for i,st in enumerate(states):
    for word in blocks:
        dest,out=trans[st,word]
        j=idx[dest]
        W=product(out,aa)
        C[j,i]+=1
        for s in range(12):
            for r in range(12):
                B[12*j+r,12*i+s]+=int(W[s,r])
        for s in range(4):
            for r in range(4):
                base[4*j+r,4*i+s]+=int(W[s,r])
F=fmpz_mat(1,dim)
FC=fmpz_mat(1,k)
for i,st in enumerate(states):
    dest,out=step(st,'1')
    if dest==(0,2):
        require(out=='1','terminal source must be canonical without padded zero')
        FC[0,i]=1
        ff=product(out,aa)@final
        for r in range(12):
            F[0,12*i+r]=int(ff[r])
v=fmpz_mat(dim,1)
for r,x in enumerate(iv):v[r,0]=int(x)
cv=fmpz_mat(k,1)
cv[0,0]=1
print('carry states',k,'dimension',dim,'target',target,flush=True)

# The diagonal block is twice a finite Markov matrix. Its closed classes
# must be aperiodic to justify discarding all eigenvalues other than2.
adj=[[j for j in range(4*k) if base[j,i]] for i in range(4*k)]
require(all(sum(int(base[j,i]) for j in range(4*k))==2 for i in range(4*k)),
        'diagonal transfer is twice stochastic')
def reach(i):
    seen={i};todo=[i]
    for s in todo:
        for j in adj[s]:
            if j not in seen:seen.add(j);todo.append(j)
    return seen
reaches=[reach(i) for i in range(4*k)]
pending=set(range(4*k));classes=[]
while pending:
    i=min(pending)
    comp={j for j in pending if j in reaches[i] and i in reaches[j]}
    pending-=comp
    if any(j not in comp for r in comp for j in adj[r]):continue
    dist={i:0};todo=[i]
    for r in todo:
        for j in adj[r]:
            if j not in dist:dist[j]=dist[r]+1;todo.append(j)
    period=0
    for r in comp:
        for j in adj[r]:period=math.gcd(period,dist[r]+1-dist[j])
    classes.append({'size':len(comp),'period':period})
require(all(c['period']==1 for c in classes),'aperiodic closed classes')

x=sp.Symbol('x')
cp=B.charpoly()
require(cp==base.charpoly()**3,'three identical diagonal permutation layers')
require(not (base.charpoly() % C.charpoly()),'count characteristic divides diagonal characteristic')
cp_sp=sp.Poly.from_list(list(reversed([int(c) for c in cp])),x)
expected_cp=(x-2)**6*x**6*(x*x-x+1)**6*(x*x+x-1)**6*(x**6-x**3+1)**6*(x**6+2*x**5+2*x**4+x**3+4*x*x+6*x+3)**6
require(cp_sp==sp.Poly(expected_cp,x),'stated characteristic polynomial')
facts=sp.factor_list(cp_sp)
print('characteristic factors',[(str(f.as_expr()),e) for f,e in facts[1]],flush=True)
dom=sp.Poly(1,x);other=sp.Poly(1,x)
for f,e in facts[1]:
    if f.eval(2)==0:dom*=f**e
    else:other*=f**e
proj=sp.rem(other*sp.invert(other,dom),cp_sp)

def apply_polynomial(poly,mat,vector):
    R=fmpq_mat(mat.nrows(),1)
    mv=fmpq_mat(vector)
    mm=fmpq_mat(mat)
    for coefficient in poly.all_coeffs():
        num,den=coefficient.as_numer_denom()
        from flint import fmpq
        R=mm*R+fmpq(int(num),int(den))*mv
    return R

ve=apply_polynomial(proj,B,v)
require(apply_polynomial(proj,B,ve)==ve,'projector idempotence on starting vector')
nv=ve
for _ in range(3):nv=B*nv-2*nv
require(not any(nv[i,0] for i in range(dim)),'dominant degree at most two')
Ps=[]
for h in range(3):
    rat=(F*ve)[0,0]/2**h
    Ps.append(sp.Rational(str(rat)))
    ve=B*ve
polyP=sp.interpolate(list(enumerate(Ps)),t)
# Count projection, using the same polynomial modulo the count operator.
ce=apply_polynomial(proj,C,cv)
require(C*ce==2*ce,'count has a constant dominant coefficient')
Cs=[]
for h in range(3):
    Cs.append(sp.Rational(str((FC*ce)[0,0]/2**h)))
    ce=C*ce
polyC=sp.interpolate(list(enumerate(Cs)),t)
polyD=sp.expand(polyP-target*polyC)
require(k==9 and dim==108 and target==16*t*t,'stated state count and target')
require(polyC==sp.Rational(1,9) and sp.expand(polyD+t/18+sp.Rational(689,270))==0,
        'stated dominant coefficients')
print('count/2^t' ,polyC,'source/2^t',polyP,'drop/2^t',polyD,flush=True)

seq=[]
vv=v;cc=cv
for h in range(31):
    count=int((FC*cc)[0,0]);src=int((F*vv)[0,0])
    tar=int(target.subs(t,h));drop=src-count*tar
    if h in [2,4,6,8,10,12,20,30]:
        seq.append({'t':h,'count':count,'source_sum':str(src),'target_value':tar,
                    'drop_sum':str(drop),'mean_drop':str(Fraction(drop,count)) if count else None})
    if h<=12:
        enumerated=total=0
        for bits in range(2**h):
            word='11'+''.join(blocks[(bits>>j)&1] for j in range(h))+'1'
            y=int(word[::-1],2)
            if y%27!=13:continue
            n=(8*y-5)//9
            require(n>1 and n%2 and n%3 and S(S(n))==y,'literal two-step original')
            require(bin(n)[2:][-1]=='1' and n.bit_length()==len(word),'canonical source length')
            val=int(initial@product(bin(n)[2:][::-1],aa)@final)
            require(int(initial@product(word,aa)@final)==tar,'collision target scalar')
            enumerated+=1;total+=val
        require((count,src)==(enumerated,total),'independent enumeration')
    vv=B*vv;cc=C*cc
(D/'group_collision_moments.json').write_text(json.dumps({
    'blocks':blocks,'carry_states':states,'dimension':dim,'diagonal_closed_classes':classes,
    'characteristic_factors':[[str(f.as_expr()),e] for f,e in facts[1]],
    'target_polynomial':str(target),'dominant_count':str(polyC),
    'dominant_source_sum':str(polyP),'dominant_drop_sum':str(polyD),
    'exact_replay':seq,'enumeration_through_t':12,
    'standing':'exact moment test of this full-matrix collision and reader only'},indent=2)+'\n')
print(seq,flush=True)
