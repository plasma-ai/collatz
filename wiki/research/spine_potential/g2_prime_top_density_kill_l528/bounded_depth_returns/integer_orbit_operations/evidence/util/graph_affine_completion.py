"""Enumerate binary-output affine state cocycles on the first image graph."""

from collections import defaultdict
from fractions import Fraction
from math import lcm
from pathlib import Path
import json
import sys

from flint import fmpz_mat

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'
P,Q=243,128


def need(ok,message):
    if not ok:
        raise RuntimeError(message)


def subset_sums(values):
    sums=[0]
    for value in values:
        sums += [x+value for x in sums]
    return sums


def main():
    mode=sys.argv[1] if len(sys.argv)>1 else 'output'
    data=json.loads((ASSETS/'filter_graph.json').read_text())
    graph={int(k):v for k,v in data['core_edges'].items()}
    vertices=sorted(graph)
    vertex_index={v:i+1 for i,v in enumerate(vertices)}
    edges=[(at,nxt,(at>>7)&1 if mode=='leading' else label)
           for at in vertices for nxt,_,label in graph[at]]
    rows=[]
    for at,nxt,label in edges:
        row=[label-9]+[0]*len(vertices)
        row[vertex_index[at]]-=P
        row[vertex_index[nxt]]+=Q
        rows.append(row)
    selected=[]
    basis=[]
    for i,row in enumerate(rows):
        if fmpz_mat(basis+[row]).rank()>len(basis):
            basis.append(row)
            selected.append(i)
    rank=len(basis)
    need(rank==len(vertices)+1 and len(edges)==rank+1,'one exact cycle constraint')
    omitted=next(i for i in range(len(edges)) if i not in selected)
    inverse=fmpz_mat(basis).inv()
    inv=[[Fraction(str(inverse[i,j])) for j in range(rank)] for i in range(rank)]
    linear=[sum(Fraction(rows[omitted][j])*inv[j][i] for j in range(rank)) for i in range(rank)]
    denominator=lcm(*(c.denominator for c in linear))
    constraint=[0]*len(edges)
    constraint[omitted]=denominator
    for i,c in zip(selected,linear):
        constraint[i]=-int(denominator*c)
    need(all(sum(c*row[j] for c,row in zip(constraint,rows))==0 for j in range(rank)),
         'exact left kernel')
    target=9*sum(constraint)
    split=len(edges)//2
    left=defaultdict(list)
    for mask,value in enumerate(subset_sums(constraint[:split])):
        left[value].append(mask)
    solutions=[]
    for right_mask,value in enumerate(subset_sums(constraint[split:])):
        for left_mask in left[target-value]:
            mask=left_mask+(right_mask<<split)
            output=[(mask>>i)&1 for i in range(len(edges))]
            rhs=[output[i]-9 for i in selected]
            solution=[sum(c*b for c,b in zip(row,rhs)) for row in inv]
            need(all(sum(c*x for c,x in zip(row,solution))==digit-9 for row,digit in zip(rows,output)),
                 'every graph edge cocycle')
            rho=solution[0]
            all_dyadic=all(x.denominator&(x.denominator-1)==0 for x in solution)
            solutions.append(dict(output=output,rho=str(rho),
                                  potentials=list(map(str,solution[1:])),
                                  dyadic=all_dyadic,contracting=0<rho<1))
    result=dict(vertices=vertices,edges=edges,constraint=constraint,target=target,
                selected_rows=selected,solutions=solutions)
    filename='graph_affine_completion.json' if mode=='output' else 'graph_affine_leading.json'
    (HERE/filename).write_text(json.dumps(result,indent=2)+'\n')
    positives=sorted(Fraction(s['rho']) for s in solutions if Fraction(s['rho'])>0)
    print(json.dumps(dict(mode=mode,edges=len(edges),rank=rank,solutions=len(solutions),
          dyadic=sum(s['dyadic'] for s in solutions),
          contracting=sum(s['contracting'] for s in solutions),
          least_positive=str(positives[0]),second_positive=str(positives[1]))),flush=True)


if __name__=='__main__':
    main()
