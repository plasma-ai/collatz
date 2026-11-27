"""Finite local automata for ordinary binary-source quotient legality.

For a fixed ternary precision r this covers every source period.  It is a
necessary local test, not a search for ordinary integer cycles.  No graph
cycle is accepted as an ordinary source without its complete determinant.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import networkx as nx

from cut_amplitudes import check, data, period
from cofactor_projection import valuation
from coupled_profiles import letters, prefix

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def residue(past,r):
    modulus=3**r
    total=0
    out=0
    for j in range(1,r+1):
        total+=past[-j]
        out+=3**(j-1)*pow(2,-total,modulus)
    return out%modulus


def coefficient(block,r,offset):
    modulus=3**r
    a=residue(block[:-1],r)
    b=residue(block[1:],r)
    a-=modulus*((a+offset)//modulus)
    b-=modulus*((b+offset)//modulus)
    numerator=1+3*a-2**block[-1]*b
    check(numerator%modulus==0,'local complete residue compatibility')
    return numerator//modulus


def chart(r,rounding):
    modulus=3**r
    offset={'floor':0,'nearest':(modulus-1)//2,'ceiling':modulus-1}[rounding]
    G=nx.DiGraph()
    coeff={node:coefficient(node,r,offset) for node in product((1,2),repeat=r+1)}
    p={node:valuation(a) for node,a in coeff.items() if a}
    for u in p:
        for bit in (1,2):
            v=u[1:]+(bit,)
            if v in p:
                letter=u[-1]+p[v]-p[u]
                if letter>=1:
                    G.add_edge(u,v,letter=letter)
    components=[]
    first_nonrotation=None
    for vertices in nx.strongly_connected_components(G):
        H=G.subgraph(vertices)
        if not H.number_of_edges() or (len(vertices)==1 and not H.has_edge(next(iter(vertices)),next(iter(vertices)))):
            continue
        rotations=[j for j in range(r+1) if all(d['letter']==u[-1-j] for u,v,d in H.edges(data=True))]
        rec=dict(vertices=sorted(vertices),edges=[(u,v,d['letter']) for u,v,d in H.edges(data=True)],rotations=rotations)
        # Simple graph cycles are only diagnostic when no uniform lag works.
        # We stop at the first nonrotation witness; no larger cycle census.
        if not rotations and first_nonrotation is None:
            for cyc in nx.simple_cycles(H):
                e=tuple(u[-1] for u in cyc)
                v=tuple(H[cyc[i]][cyc[(i+1)%len(cyc)]]['letter'] for i in range(len(cyc)))
                if all(v!=e[j:]+e[:j] for j in range(len(e))):
                    D,_,xs=data(3,1,e)
                    _,_,ys=data(3,1,v)
                    first_nonrotation=dict(e=e,v=v,D=D,source=xs,target=ys,
                                           source_rank=(period(e),max(xs)),target_rank=(period(v),max(ys)),
                                           forcing=[coeff[u] for u in cyc],powers=[p[u] for u in cyc])
                    break
        components.append(rec)
    return dict(r=r,rounding=rounding,nonzero_nodes=len(p),edges=G.number_of_edges(),
                components=components,first_nonrotation=first_nonrotation)


def main():
    out=[]
    for r in (1,2,3,4):
        for rounding in ('floor','nearest','ceiling'):
            rec=chart(r,rounding)
            out.append(rec)
            print('chart',r,rounding,'SCC',len(rec['components']),
                  'nonrotation',rec['first_nonrotation'],flush=True)
    paired=next(t for t in out if t['r']==2 and t['rounding']=='ceiling')
    nodes=[(1,1,2),(1,2,2),(2,2,1),(2,1,1),(2,2,2)]
    check(any(set(map(tuple,c['vertices']))==set(nodes) for c in paired['components']),
          'complete recurrent paired-one component')
    check([coefficient(u,2,8) for u in nodes]==[2,2,-1,-2,1],
          'paired-one coefficients including signs')
    # A fixed local nonrotation need not lower the rational maximum.
    e=(1,2,1,2,2,2,2,1)
    p=[valuation(coefficient(tuple(e[(i-j)%len(e)] for j in range(4,-1,-1)),4,80))
       for i in range(len(e))]
    v=letters(tuple(s+t for s,t in zip(prefix(e),p)),sum(e))
    D,_,xs=data(3,1,e)
    _,_,ys=data(3,1,v)
    check(D==1631 and max(xs)==Q(32863,1631) and max(ys)==Q(33343,1631),
          'fixed legal local quotient increases maximum')
    (OUTPUT/'local_quotients.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print('PASS: local quotient charts; no ordinary integer cycle inferred')


if __name__=='__main__':
    main()
