"""Bounded search with block equations and exact affine-carry intervals.

Unknown is not UNSAT. A SAT model is replayed on ordinary integers.
"""
import argparse
import importlib
import json
import sys
import types
import time

import z3

from util.parameter_checks import BASE

_package = types.ModuleType('_phase_code_reference')
_package.__path__ = [str(BASE / 'power_separation/joint_residue_transfer/evidence/util')]
sys.modules[_package.__name__] = _package
replay = importlib.import_module(_package.__name__ + '.code_search').replay


def carry_ranges(blocks):
    rows=[{0:(0,0)}]
    for j in range(blocks):
        nxt={}
        for o,(lo,hi) in rows[-1].items():
            for d in (1,2,3):
                t=o+j
                a,b=3**d*lo+(1<<(t+d)),3**d*hi+(1<<(t+d))
                if o+d in nxt:
                    a,b=min(a,nxt[o+d][0]),max(b,nxt[o+d][1])
                nxt[o+d]=(a,b)
        rows.append(nxt)
    return rows


def main(timeout_ms):
    L,O,blocks=68,43,25
    z3.set_param('parallel.enable',False)
    solver=z3.SolverFor('QF_LIA')
    solver.set(timeout=timeout_ms,max_memory=1500,threads=1)
    ys=[z3.Int(f'z{j}') for j in range(2*blocks+1)]
    ds=[z3.Int(f'd{j}') for j in range(2*blocks)]
    solver.add(ys[0]>=2,ys[0]<(1<<L),ys[blocks]>=(1<<(L-1)),ys[blocks]<(1<<L))
    for j,d in enumerate(ds):
        solver.add(z3.Or(*[z3.And(d==a,(1<<(a+1))*ys[j+1]==3**a*ys[j]+(1<<a))
                           for a in (1,2,3)]))
        solver.add(ys[j+1]>=2)
        if j>0:
            solver.add(ys[j]%3==2)
    solver.add(z3.Or(*[ys[-1]%(1<<(a+1))==(1<<a) for a in (1,2,3)]))
    ranges=carry_ranges(blocks)
    for start in (0,blocks):
        solver.add(z3.Sum(ds[start:start+blocks])==O)
        for j in (5,10,15,20,25):
            count=z3.Sum(ds[start:start+j])
            for o,(lo,hi) in ranges[j].items():
                if o>O or not (blocks-j<=O-o<=3*(blocks-j)):
                    continue
                form=(1<<(o+j))*ys[start+j]-3**o*ys[start]
                solver.add(z3.Implies(count==o,z3.And(form>=lo,form<=hi)))
    started=time.monotonic()
    status=solver.check()
    out=dict(encoding='integer blocks and joint affine-carry intervals',result=str(status),
             elapsed_seconds=time.monotonic()-started,statistics=str(solver.statistics()))
    if status==z3.sat:
        root=solver.model()[ys[0]].as_long()
        out['witness']=replay(root,L,O)
    elif status==z3.unknown:
        out['reason']=solver.reason_unknown()
    print(json.dumps(out),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--timeout-ms', type=int, default=30000)
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error('--timeout-ms must be positive')
    main(args.timeout_ms)
