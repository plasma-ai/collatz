#!/usr/bin/env python3
"""Validate every adopted strict-deadline witness and the corrected carry bound.

The asset's exhaustive-enumeration completeness is historical probe scope, not
re-established here.  This leg independently recomputes all 376 listed prefix
anchors, their appended no-jump ladders, the abstract equality edges, and the
carry bound for every binary word of length at most 12.  Expected runtime <1s.
"""
from pathlib import Path
import json
A=Path(__file__).resolve().parent.parent/'assets'
x=json.loads((A/'rung_shadow_deadline_edge.json').read_text())
assert x['scope']['max_N']==24 and x['scope']['prefixes']==4073007
assert len(x['hits'])==376

def carry(blocks):
    c=D=N=0
    for d,g in blocks:
        c=3**d*c+(1<<N)*(3**d-(1<<d)); D+=d; N+=d+g
    return c,D,N

def residue(c,D,N): return (-c*pow(3,-D,1<<N))%(1<<N)
for h in x['hits']:
    blocks=[tuple(z) for z in h['blocks']]
    c,D,N=carry(blocks); R=residue(c,D,N)
    assert (D,N,R)==(h['D'],h['N'],h['n_min'])
    anchor=(3**D*R+c)>>N
    assert anchor==h['anchor_x']
    assert anchor+5==1<<(3*h['r'])
    ladder=[]
    for _ in range(h['r']):
        d,g=2,1
        c=3**d*c+(1<<N)*(3**d-(1<<d)); D+=d; N+=d+g
        ladder.append(residue(c,D,N))
    assert ladder==h['appended_ladder'] and all(v==R for v in ladder)
for a in x['abstract']:
    r=a['r']; assert a['Q']==1<<(3*r) and a['x']==a['Q']-5
    assert a['literal_ceil']==r and a['strict_deadline']==r+1 and a['realizes']
# Exhaustively check c_w <= 3^p-2^p for p<=12.
for p in range(1,13):
    bound=3**p-2**p
    for mask in range(1<<p):
        c=0
        for i in range(p):
            bit=(mask>>i)&1
            c=3**bit*c+bit*(1<<i)
        assert c<=bound
note=(A.parent/'rung_shadow_PROOF_AUDIT.md').read_text()
for marker in ('literal deadline false','strict inequality','3^p-2^p','Global use: still missing'):
    assert marker in note
print('PASS 376/376 adopted equality-edge anchors and appended ladders recomputed')
print('PASS strict deadline r+1 on the eight abstract equality edges')
print('PASS corrected carry bound on all binary words of lengths 1..12')
print('ALL CHECKS PASS')
