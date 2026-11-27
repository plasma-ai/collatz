"""A full-head-set counterexample, then an exact extension repair test."""
import json
from fractions import Fraction as F
from pathlib import Path
from coupled_runs import decode,affine
from residual_symbolic import complete
from symbolic_decoder import compile_B,eventual


def main():
    src=json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'reset_counterexample.json').read_text())
    b=int(src['b']); C=int(src['C']); baseline=src['a']
    B=decode(baseline,b,C)
    if B != src['B'] or not B.startswith('u'):
        raise ValueError('literal u root absent')
    rows=compile_B(B)
    fs=[f for f in range(b) if decode(f,b,C) is not None]
    ds=[f-baseline+2 for f in fs if f>baseline]
    checks={D:complete(D) for D in ds}
    if any(r['family'] or r['fallback'] for rr in checks.values() for r in rr):
        raise ValueError('not a full residual obstruction')
    if any(row['family'] for row in rows):
        raise ValueError('unexpected eventual direct head')
    counter=dict(B=B,a=baseline,b=b,C=str(C),spectrum=fs,D=ds,
                 direct_cutoff=max(r['cutoff'] for r in rows),
                 residual_cutoffs={D:max(r['cutoff'] for r in rr) for D,rr in checks.items()})
    print('counterexample',counter,flush=True)
    good={}
    nodes=[('',baseline,b,C)]
    repair=None
    levels=[]
    for depth in range(1,9):
        nextnodes=[]
        for suffix,a,bb,cc in nodes:
            for letter in ('o','u','p'):
                if letter=='o': aa,bbb,ccc=a+1,bb+1,3*cc
                elif letter=='u': aa,bbb,ccc=a+1,bb+2,3*cc+2**bb
                else: aa,bbb,ccc=a,bb+2,cc+2**bb
                ss=suffix+letter
                candidate=[]
                for f in range(aa+1,bbb):
                    h=decode(f,bbb,ccc)
                    if h is None:
                        continue
                    D=f-aa+2
                    if D not in good:
                        good[D]=[r for r in complete(D) if r['family'] or r['fallback']]
                    if good[D]:
                        candidate.append(dict(D=D,f=f,head=h,residual=good[D]))
                if candidate:
                    repair=dict(suffix=ss,a=aa,b=bbb,C=str(cc),candidates=candidate)
                    break
                nextnodes.append((ss,aa,bbb,ccc))
            if repair:
                break
        levels.append(dict(depth=depth,unresolved=len(nextnodes)))
        print('extension',levels[-1],'repair',None if repair is None else repair['suffix'],flush=True)
        if repair:
            break
        nodes=nextnodes
    (Path(__file__).resolve().parents[1] / 'output' / 'transfer_counter.json').write_text(json.dumps(
        dict(counter=counter,repair=repair,levels=levels),indent=2)+'\n')


if __name__=='__main__':
    main()
