"""Independent matrix versus marked-position semantics for a linear body.

Includes a nondeterministic finite diagonal monoid, a suffix parity monoid,
and coefficient2 between them. This is an exact representation check only.
"""
import itertools, json
from pathlib import Path
import numpy as np

D=Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def require(c,msg):
    if not c:raise ValueError(msg)

L=[np.array([[1,1],[0,0]],dtype=object),np.array([[0,0],[1,1]],dtype=object)]
R=[np.array([[0,1],[1,0]],dtype=object),np.eye(2,dtype=object)]
C=[np.array([[1,2],[0,1]],dtype=object),np.array([[0,1],[2,0]],dtype=object)]
A=[np.block([[l,c],[np.zeros((2,2),dtype=object),r]]) for l,c,r in zip(L,C,R)]
initial=np.array([1,0,0,1],dtype=object)
final=np.array([0,1,1,0],dtype=object)

def mm(word,matrices):
    out=np.eye(len(matrices[0]),dtype=object)
    for d in word:out=out@matrices[d]
    return out

def monoid(matrices):
    unit=np.eye(2,dtype=object)
    out=[unit];seen={tuple(unit.flat)}
    for M in out:
        for B in matrices:
            N=M@B;key=tuple(N.flat)
            if key not in seen:seen.add(key);out.append(N)
        require(len(out)<=20,'finite monoid test bound')
    return out

lm,rm=monoid(L),monoid(R)
samples=[];checked=0
for n in range(10):
    for word in itertools.product([0,1],repeat=n):
        matrix=int(initial@mm(word,A)@final)
        bounded=int(initial[:2]@mm(word,L)@final[:2]+initial[2:]@mm(word,R)@final[2:])
        marked=sum(int(initial[:2]@mm(word[:i],L)@C[d]@mm(word[i+1:],R)@final[2:]) for i,d in enumerate(word))
        require(matrix==bounded+marked,'matrix and marked expression')
        # Reconstruct the unique two-sided path with terminal r=I.
        suffix=[None]*(n+1);suffix[n]=np.eye(2,dtype=object)
        for i in range(n-1,-1,-1):suffix[i]=R[word[i]]@suffix[i+1]
        prefix=np.eye(2,dtype=object);cost=0
        for i,d in enumerate(word):
            require(np.array_equal(suffix[i],R[d]@suffix[i+1]),'suffix transition')
            cost+=int(initial[:2]@prefix@C[d]@suffix[i+1]@final[2:])
            prefix=prefix@L[d]
        ends=int(initial[2:]@suffix[0]@final[2:]+initial[:2]@prefix@final[:2])
        require(matrix==cost+ends,'additive path with finite end weights')
        checked+=1
        if n in [3,7] and word[:2]==(1,0) and word[-2:]==(0,1):
            samples.append({'word':''.join(map(str,word)),'value':matrix,'edge_cost':cost,'end_cost':ends})
(D/'linear_bimachine_test.json').write_text(json.dumps({'checked_words':checked,
    'left_monoid_size':len(lm),'right_monoid_size':len(rm),'samples':samples,
    'standing':'exact representation test, not payment'},indent=2)+'\n')
print({'checked_words':checked,'monoid_sizes':[len(lm),len(rm)],'samples':samples[:3]},flush=True)
