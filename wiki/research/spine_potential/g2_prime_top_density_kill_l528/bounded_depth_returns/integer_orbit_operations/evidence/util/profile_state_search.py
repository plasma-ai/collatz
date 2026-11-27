"""Exact affine profile recodings with finite future-depth state."""

from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path
import json
import time

from flint import fmpz_mat

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'
DEPOSITS={2:(5,7,10),3:(19,23,29,38)}


def need(ok,message):
    if not ok:
        raise RuntimeError(message)


def search(k):
    vertices=list(product((2,3),repeat=k)) if k else [()]
    idx={s:i+1 for i,s in enumerate(vertices)}
    edges=[]
    for state in vertices:
        for nxt_bit in (2,3):
            depth=state[0] if k else nxt_bit
            nxt=state[1:]+(nxt_bit,) if k else ()
            edges.append((state,nxt,depth))
    rows=[]
    for state,nxt,depth in edges:
        row=[0 if depth==2 else -1]+[0]*len(vertices)
        row[idx[state]]-=3**depth
        row[idx[nxt]]+=2**(depth+1)
        rows.append(row)
    selected=[];basis=[]
    for i,row in enumerate(rows):
        if fmpz_mat(basis+[row]).rank()>len(basis):
            basis.append(row);selected.append(i)
    rank=len(basis)
    need(rank==len(vertices)+1,'full affine coefficient rank')
    inverse=fmpz_mat(basis).inv()
    fr=[[Fraction(str(inverse[i,j])) for j in range(rank)] for i in range(rank)]
    den=lcm(*(x.denominator for row in fr for x in row))
    inv=[[int(x*den) for x in row] for row in fr]
    omitted=[i for i in range(len(edges)) if i not in selected]
    checks=[[sum(rows[e][i]*inv[i][j] for i in range(rank)) for j in range(rank)] for e in omitted]
    allowed=[set(c*den for c in DEPOSITS[edges[e][2]]) for e in omitted]
    options=[DEPOSITS[edges[e][2]] for e in selected]
    before=time.monotonic()
    tested=0;admitted=0;dyadic_count=0;positive=[];improvements=[]
    for rhs in product(*options):
        tested+=1
        if any(sum(a*b for a,b in zip(check,rhs)) not in values for check,values in zip(checks,allowed)):
            continue
        numerators=[sum(a*b for a,b in zip(row,rhs)) for row in inv]
        solution=[Fraction(x,den) for x in numerators]
        admitted+=1
        dyadic=all(x.denominator&(x.denominator-1)==0 for x in solution)
        dyadic_count+=dyadic
        a=solution[0]
        if dyadic and a>0:
            positive.append(a)
        if 0<a<17:
            output=[sum(x*c for x,c in zip(solution,row)) for row in rows]
            need(all(c in DEPOSITS[e[2]] for c,e in zip(output,edges)),'all exact profile edge identities')
            improvements.append(dict(a=str(a),potentials=list(map(str,solution[1:])),
                                     dyadic=dyadic,output=list(map(int,output))))
    result=dict(future_depths=k,vertices=vertices,edges=edges,rank=rank,
                selected_rows=selected,denominator=den,tested=tested,
                admitted=admitted,dyadic=dyadic_count,
                least_positive_dyadic=str(min(positive)) if positive else None,
                improvements=improvements,seconds=time.monotonic()-before)
    print(json.dumps({key:result[key] for key in ('future_depths','rank','denominator','tested','admitted','dyadic','least_positive_dyadic','seconds')})+
          ' improvements='+str(len(improvements)),flush=True)
    return result


if __name__=='__main__':
    results=[search(k) for k in range(4)]
    (HERE/'profile_state_search.json').write_text(json.dumps(results,indent=2)+'\n')
