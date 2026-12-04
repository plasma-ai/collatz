"""Exact first tests of the cyclic finite-state frequency lemma.

The proof uses entropy, not these finite tests. One test component is
nondeterministic: its state at a position is the digit at that position.
"""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

D=Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def require(c,msg):
    if not c:raise ValueError(msg)

def period(e):
    q=3**e;r=1;word=[]
    while True:
        b,r=divmod(2*r,q)
        word.append(b)
        if r==1:break
    require(len(word)==2*3**(e-1),'primitive order')
    return word[::-1]

def deterministic_cycle(word,states,step):
    q=0;output=[]
    for repetitions in range(1,states+1):
        for b in word:
            qq=step(q,b)
            output.append((q,b,qq))
            q=qq
        if q==0:return output
    raise ValueError('no cycle in stated state bound')

out=[]
for e in range(1,10):
    word=period(e)
    row={'e':e,'period':len(word),'models':{}}
    examples={
        'parity':(2,lambda q,b:q^b),
        'two_parities':(4,lambda q,b:q^(1<<b)),
        'residue5':(5,lambda q,b:(2*q+b)%5),
    }
    for name,(d,step) in examples.items():
        edges=deterministic_cycle(word,d,step)
        count=Counter(edges)
        possible=[(i,b,step(i,b)) for i in range(d) for b in [0,1]]
        maximum=max(abs(Fraction(count[z],len(edges))-Fraction(1,2*d)) for z in possible)
        require(all(sum(count[z] for z in possible if z[0]==i)==
                    sum(count[z] for z in possible if z[2]==i) for i in range(d)),
                'cyclic flow balance')
        row['models'][name]={'cycle_length':len(edges),'maximum_edge_error':str(maximum)}
    edges=[(b,b,word[(j+1)%len(word)]) for j,b in enumerate(word)]
    count=Counter(edges)
    maximum=max(abs(Fraction(count[i,i,j],len(edges))-Fraction(1,4)) for i in [0,1] for j in [0,1])
    row['models']['nondeterministic_unambiguous']={
        'cycle_length':len(edges),'maximum_edge_error':str(maximum)}
    # Independent rational-period bounded-window obligations, for b<=5.
    for b in range(1,6):
        counts=Counter(tuple(word[(i+j)%len(word)] for j in range(b)) for i in range(len(word)))
        # The residue units comprise two progressions mod3, hence error<=2.
        require(all(abs(Fraction(counts.get(tuple((u>>j)&1 for j in range(b)),0))-
                            Fraction(len(word),2**b))<=2 for u in range(2**b)),
                'bounded-window discrepancy')
    out.append(row)
(D/'finite_state_periods.json').write_text(json.dumps({'tests':out,
    'standing':'exact finite tests; asymptotic statement is proved separately'},indent=2)+'\n')
print(out[-3:],flush=True)
