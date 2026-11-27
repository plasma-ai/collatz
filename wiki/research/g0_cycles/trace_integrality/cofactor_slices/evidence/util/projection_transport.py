"""Replay every same-density repair through all signed mass and source rows.

Uses the phase mass matrix directly, independently of the cofactor generator.
Singular consistency is tested rather than assuming the source is a unit.
All generated files remain in the ignored output directory.
"""

from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import json
import sympy as sp

from cut_amplitudes import check,data,period

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True,exist_ok=True)


def prefix(word,start,length):
    return sum(word[(start+i)%len(word)] for i in range(length))


def certify(m,b,e,v):
    K=len(e)
    check(K==len(v) and sum(e)==sum(v),'same full source density')
    D,_,xs=data(m,b,e)
    _,_,ys=data(m,b,v)
    check(all(x.denominator==1 for x in xs+ys),'full source and target integrality')
    M=sp.Matrix([[2**prefix(e,s,i) for s in range(K)] for i in range(K)])
    V=sp.Matrix([2**prefix(v,0,i) for i in range(K)])
    consistent=M.row_join(V).rank()==M.rank()
    if not consistent:
        return dict(m=m,b=b,e=e,v=v,source_rank=M.rank(),supported=False)
    sol,pars=M.gauss_jordan_solve(V)
    sol=sol.subs({p:0 for p in pars})
    c=[Q(q) for q in sol]
    t=period(v)
    A_t=sum(v[:t])
    averaged=[Q(0)]*K
    raw=c[:]
    for _ in range(K//t):
        averaged=[u+w/Q(K//t) for u,w in zip(averaged,c)]
        nc=[Q(0)]*K
        for s,w in enumerate(c):
            nc[(s+t)%K]=w*Q(2)**(prefix(e,s,t)-A_t)
        c=nc
    check(c==raw,'finite target-period shift action')
    c=averaged
    weights=[]
    for i in range(K):
        row=[c[s]*Q(2)**(prefix(e,s,i)-prefix(v,0,i)) for s in range(K)]
        check(sum(row)==1,'every signed mass row')
        check(sum(row[s]*xs[(s+i)%K] for s in range(K))==ys[i],
              'every actual signed source-state row')
        weights.append(row)
    for s in range(K):
        check(c[(s+t)%K]==c[s]*Q(2)**(prefix(e,s,t)-A_t),
              'each primitive shift-orbit closure')
    orbits=[]
    seen=set()
    for s in range(K):
        if s in seen:
            continue
        orbit=[]
        p=s
        while p not in seen:
            seen.add(p)
            orbit.append(p)
            p=(p+t)%K
        orbits.append(orbit)
    source_rank=(period(e),max(abs(x) for x in xs))
    target_rank=(t,max(abs(y) for y in ys))
    check(target_rank<source_rank and t>1,'nonfixed original primitive rank')
    check(all(m*ys[i]+b == 2**v[i]*ys[(i+1)%K] for i in range(K)),
          'every literal target edge including the last')
    return dict(m=m,b=b,e=e,v=v,supported=True,matrix_rank=M.rank(),D=D,
                source_rank=source_rank,target_rank=target_rank,coefficients=c,
                coefficient_denominator=lcm(*(q.denominator for q in c)),
                weights=weights,shift_orbits=orbits,source=xs,target=ys)


def main():
    records=json.loads((OUTPUT/'cofactor_projection.json').read_text())
    out=[]
    for rec in records:
        for target in rec['repair']['descents']:
            out.append(certify(rec['m'],rec['b'],rec['e'],target['word']))
    check(len(out)==17,'all seventeen constructed source-target pairs replayed')
    check(all(r['supported'] for r in out),'all observed repairs preserve full rational source support')
    check(any(r['matrix_rank']<len(r['e']) for r in out),'singular controls included')
    best=next(r for r in out if r['b']==2617 and r['target_rank']==(9,Q(21209)))
    (OUTPUT/'projection_transport.json').write_text(json.dumps(dict(records=out,best=best),indent=2,default=str)+'\n')
    print('PASS: seventeen full signed transports, including singular sources and separate primitive shift orbits.')
    print('Best control coefficients:',list(map(str,best['coefficients'])))
    print('Coefficient denominator:',best['coefficient_denominator'])


if __name__ == "__main__":
    main()
