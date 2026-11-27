"""Bounded-state synthesis with exact canonical relation counterexamples.

The supplied carry-budget paths are positive inclusion constraints, not an
unjustified pump. Global O1/O2/O3 checking is the retained finite automaton
procedure. O4 is used only after O1 and O2 pass. No state-bound inference.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import z3

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/models_computation/automatic_order_exploration/constructions/evidence/util'))
from relations import (ALPHABET, PAD, convolution, canonicalized, minimized,
                       reflexivity, transitivity, edge_inclusion, infinite_clique)

p=argparse.ArgumentParser()
p.add_argument('--states',type=int,default=5)
p.add_argument('--timeout',type=int,default=10000)
p.add_argument('--rounds',type=int,default=30)
p.add_argument('--encoding',choices=('integer','bitvector'),default='integer')
p.add_argument('--out',required=True)
a=p.parse_args()
N=a.states
symbols=[t for t in ALPHABET if t!=(PAD,PAD)]
if a.encoding == 'bitvector':
    width = max(1,(N-1).bit_length())
    state_sort = z3.BitVecSort(width)
    state_zero = z3.BitVecVal(0,width)
    state_var = lambda name: z3.BitVec(name,width)
    in_range = lambda value: z3.ULE(value,N-1)
    solver = z3.SolverFor('QF_AUFBV')
else:
    state_sort = z3.IntSort()
    state_zero = z3.IntVal(0)
    state_var = z3.Int
    in_range = lambda value: z3.And(value>=0,value<N)
    solver = z3.Solver()
solver.set(timeout=a.timeout)
trans=[z3.Array(f'd_{i}',state_sort,state_sort) for i in range(len(symbols))]
final=z3.Array('final',state_sort,z3.BoolSort())
for d in trans:
    for q in range(N): solver.add(in_range(d[q]))
cache={():state_zero}
def run(word):
    if word not in cache:
        prev=run(word[:-1])
        s=state_var(f'run_{len(cache)}')
        solver.add(s==trans[symbols.index(word[-1])][prev])
        cache[word]=s
    return cache[word]
def accept(x,y):
    return final[run(convolution(x,y))]
def T(n): return (3*n+1)//2 if n%2 else n//2
from inputs import positive_pairs
positives = positive_pairs(ROOT)
for x,y in positives:
    solver.add(accept(x,y),z3.Not(accept(y,x)),z3.Not(accept(x,x)),z3.Not(accept(y,y)))
records=[]
for i in range(a.rounds):
    start=time.monotonic(); result=solver.check()
    row={'round':i,'result':str(result),'seconds':time.monotonic()-start}
    if result!=z3.sat:
        if result==z3.unknown: row['reason']=solver.reason_unknown()
        records.append(row)
        Path(a.out).write_text(json.dumps({'args':vars(a),'forced_pairs':len(positives),'records':records},indent=2)+'\n')
        print(row,flush=True); break
    m=solver.model()
    finals={q for q in range(N) if z3.is_true(m.eval(final[q],model_completion=True))}
    dt={(q,s):m.eval(trans[j][q],model_completion=True).as_long() for q in range(N) for j,s in enumerate(symbols)}
    raw=(0,finals,dt,N)
    dfa=minimized(canonicalized(raw))
    row['dfa']={'finals':sorted(finals),'transitions':[[q,list(s),t] for (q,s),t in dt.items()]}
    row['canonical_states']=dfa[-1]
    r1=reflexivity(dfa); row['O1']=r1
    if r1[0] is not None:
        x=r1[0][0]; solver.add(z3.Not(accept(x,x)))
    r2=transitivity(dfa); row['O2']=r2
    if r2[0] is not None:
        x,y,z=r2[0]; solver.add(z3.Or(z3.Not(accept(x,y)),z3.Not(accept(y,z)),accept(x,z)))
    r3=edge_inclusion(dfa); row['O3']=r3
    for pair,count in r3.values():
        if pair is not None: solver.add(accept(*pair))
    if r1[0] is None and r2[0] is None:
        row['O4']=infinite_clique(dfa)
        if row['O4'][0]:
            solver.add(z3.Or(*([final[q]!=(q in finals) for q in range(N)]+
                              [trans[j][q]!=dt[q,s] for q in range(N) for j,s in enumerate(symbols)])))
        elif all(pair is None for pair,count in r3.values()):
            records.append(row)
            Path(a.out).write_text(json.dumps({'args':vars(a),'forced_pairs':len(positives),'records':records},indent=2)+'\n')
            print('FINITE AUTOMATON CHECKS PASSED: candidate requires independent scrutiny',flush=True)
            break
    records.append(row)
    Path(a.out).write_text(json.dumps({'args':vars(a),'forced_pairs':len(positives),'records':records},indent=2)+'\n')
    print({k:v for k,v in row.items() if k!='dfa'},flush=True)
