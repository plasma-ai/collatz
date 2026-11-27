"""Retain literal binary labels on every recurrent mixed joined component."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import json
from coupled_exact import bit_rho

from shared import OUT
HERE=Path(__file__).resolve().parent


def make():
    rows=json.loads((OUT/'joined_even.json').read_text())
    components=[]
    for row in rows:
        if 'mixed_examples' not in row:
            continue
        lam=F(row['lam'])
        for comp in row['mixed_examples']:
            nodes=[(F(mu),a) for mu,a in comp]
            edges=[]
            for i,(mu,a) in enumerate(nodes):
                l=a+4;E=l+4
                for zeros in combinations(range(E),4):
                    zz=set(zeros);bits=[int(t not in zz) for t in range(E)]
                    c=bit_rho(bits)
                    nu=(3**l*mu+c-lam*(3**l-2**l))/2**E
                    for j,(mu2,a2) in enumerate(nodes):
                        if nu==mu2:
                            edges.append(dict(i=i,j=j,padding=a,target_bits=bits,
                                              target_numerator=c,leading_even=bits.index(1)))
            rec=dict(lam=str(lam),states=[(str(mu),a) for mu,a in nodes],edges=edges)
            labels={a for mu,a in nodes}
            if labels<={0,1,2,3}:
                rec['covered_by']='L8681 alphabet0123'
            elif labels<={0,1,2,4}:
                rec['covered_by']='L8681 alphabet0124'
            elif min(labels)>=2:
                rec['covered_by']='L8680 all padding at least2'
            elif labels<={0,1,2,3,4} and all((nodes[e['i']][1],nodes[e['j']][1]) not in ((0,4),(1,4)) for e in edges):
                rec['covered_by']='L8685 avoidance of04 and14'
            else:
                raise ArithmeticError('mixed recurrent component not covered by the claimed old languages')
            # All simple directed source-state cycles; classify count growth.
            cycles=[]
            def walk(path):
                for e in edges:
                    if e['i']!=path[-1]:
                        continue
                    if e['j']==path[0]:
                        if path[0]!=min(path):
                            continue
                        word=[nodes[t][1] for t in path]
                        k=sum(a+4 for a in word);E=sum(a+8 for a in word)
                        cycles.append(dict(states=path,word=word,odd_returns=len(word)%2==1,
                                           positive_D=2**E>3**k))
                    elif e['j'] not in path:
                        walk(path+[e['j']])
            for i in range(len(nodes)):
                walk([i])
            rec['simple_cycles']=cycles
            components.append(rec)
            print(str(lam),[a for mu,a in nodes],[(e['i'],e['j'],e['leading_even']) for e in edges],
                  [(c['word'],c['positive_D']) for c in cycles],flush=True)
    (OUT/'joined_witnesses.json').write_text(json.dumps(components,indent=2))


if __name__=='__main__':
    make()
