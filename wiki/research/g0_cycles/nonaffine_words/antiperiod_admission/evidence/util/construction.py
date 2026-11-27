"""A parameterized full-antiperiod-cancellation path; test actual folding."""
from fractions import Fraction
from math import gcd
from words import carry, det, conductor, need, trace, phases, step, decode


def trans(state,e,f):
    a,b,c=state
    t=min(a+e,b+f)
    z=3*c+2**a-2**b
    need(z%2**t==0,'integer state row')
    return (a+e-t,b+f-t,z//2**t)


def build(u,v,w):
    # Closed signed loop based at (0,2,-3), inserted after (1,5),(1,1),(3,1).
    loop=[(2,2)]*u+[(2,3),(5,1)]+[(1,1)]*v
    loop += [(4,1),(1,2),(1,5)]+[(1,1)]*w+[(1,3),(2,1),(1,1)]
    rows=[(1,5),(1,1),(3,1)]+loop+[(2,1),(1,1),(3,2)]
    state=(0,0,2)
    for j,(e,f) in enumerate(rows):
        state=trans(state,e,f)
        if j+1<len(rows):
            need(state[:2]!=(0,0),'no internal equal-half cut')
    need(state==(0,0,-2),'exact anti-closure')
    U=tuple(e for e,f in rows)
    V=tuple(f for e,f in rows)
    need(len(U)==u+v+w+14 and sum(U)==2*u+v+w+28,'counts U')
    need(len(V)==len(U) and sum(V)==sum(U),'equal original halves')
    t,r=len(U),sum(U)
    E=2**r+3**t
    need(carry(V)-carry(U)==2*E,'full antiperiod factor')
    need((U+V).count(4)==1,'unique 4 proves primitive original source')
    return U,V


def run():
    report=[]
    for u,v,w in [(0,0,0),(0,0,4),(10,0,17),(30,0,29),(76,0,63)]:
        U,V=build(u,v,w)
        t,r=len(U),sum(U)
        Dh=2**r-3**t
        if Dh<=0:
            continue
        S=U+V
        q=conductor(S)
        cs=carry(U)+carry(V)
        h=(cs & -cs).bit_length()-1
        folded=decode(cs//2**h,t,r)
        X=phases(S,q)
        cuts=[i for i in range(len(S))
              if sum((S+S)[i:i+t])==r]
        need(cuts==[0,t],'all equal-half rotations tested')
        need(h==2,'exact fold normalization')
        need((X[0]+X[t])%4==0,'integral native fold')
        z=(X[0]+X[t])//4
        exponents=[]
        z_start=z
        for _ in range(3):
            z,e=step(z,q)
            exponents.append(e)
        need(exponents==[1,2,1] and z==X[3],
             'fold merges through the exact 121 prefix')
        need(folded is None,'half fold cannot close at half period')
        need(q==Dh//gcd(Dh,cs),'conductor all in first factor')
        entry={'parameters':[u,v,w],'half_counts':[t,r],
          'source_period':len(S),'q':q,'Dh':Dh,
          'half_difference':2,'source_minimum':str(Fraction(min(X),q)),
          'fold':folded,'fold_h':h,'equal_half_cuts':cuts,
          'coalescence_seed':z_start,'coalescence_phase':3,
          'source_U':U,'source_V':V}
        if len(S)<100:
            # At native forcing, the full first factor is cancelled by d=q.
            # This tests the literal odd-average basin, with no inferred return.
            y=(X[0]+X[t])//2
            while y%2==0:
                y//=2
            tr=trace(y,q,cap=30000)
            entry['native_fold_seed']=y
            entry['native_fold_trace']=tr
            if tr['status']=='cycle':
                entry['returned_rank']=[len(tr['values']),max(tr['values'])]
                entry['source_rank']=[len(S),max(X)]
        report.append(entry)
        print({k:v for k,v in entry.items() if k not in (
            'source_U','source_V','native_fold_trace','q','Dh')},flush=True)
    return report
