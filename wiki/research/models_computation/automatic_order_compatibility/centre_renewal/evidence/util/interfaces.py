"""Replay the retained interfaces consumed by the return and renewal construction.

The literal inputs stay in their corpus homes. This module returns exact data to the shared evidence driver.
"""

import json
from pathlib import Path
import sys

from .checks import centre_identity, require

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
UTIL=ROOT/'wiki/research/models_computation/automatic_order_compatibility/return_compatibility/evidence/util'
sys.path.insert(0,str(UTIL))
from arithmetic import evaluate, load, T, MODEL_HOME
from calibrations import families, traps


def verify():
    clique=load('clique18_replayed.json')
    rows=[]
    reset_witness=None
    for rec in clique:
        for word,p in zip(rec['words'],rec['paths']):
            bits=tuple(x%2 for x in p[:-1])
            row=centre_identity(p[0],bits,len(word))
            require(row['path']==p,'unchanged literal path')
            rows.append(row)
        u,v=rec['pair']
        if {tuple(u),tuple(v)}=={(0,0,0),(0,1,0)}:
            require(all(w[0]==0 for w in rec['words']),'first-bit latch collision')
            reset_witness=rec
    require(len(rows)==306 and reset_witness is not None,'clique coverage')

    params=load('unit_composition_parameters.json')
    rank=lambda n:tuple(evaluate(p,n) for p in params)
    require(rank(67)==rank(101)==(6,0),'inherited equality')
    require(rank(97)==(7,5) and rank(146)==(8,3),'first coordinate increases')
    require(T(67)==101 and T(97)==146,'native unit edges')
    packet=json.loads((MODEL_HOME/'literal_packet_sources.json').read_text())
    require(len(packet)==191 and sum(rank(n)<=rank(T(n)) for n in packet)==70,
            'exact retained packet failure')

    # A three-state first-bit latch has only idempotent nonempty-word
    # transformations, but no common suffix synchronizes its two sinks.
    transitions=((1,2),(1,1),(2,2))
    for d in range(2):
        require(all(transitions[transitions[q][d]][d]==transitions[q][d]
                    for q in range(3)), 'idempotent letter')
    require(transitions[1]==(1,1) and transitions[2]==(2,2),
            'no word merges the two sinks')

    report=dict(clique_return_count=len(rows),
                up_expanding=sum(r['B']>r['A'] and r['a']>r['d'] for r in rows),
                down_contracting=sum(r['B']<r['A'] and r['a']<r['d'] for r in rows),
                first_bit_latch=dict(transitions=transitions,
                                     actual_conflict=reset_witness),
                tuple_failures=[dict(source=n,target=T(n),before=rank(n),after=rank(T(n)))
                                for n in (67,97)],
                families=families(),precision_traps=traps())
    return report
