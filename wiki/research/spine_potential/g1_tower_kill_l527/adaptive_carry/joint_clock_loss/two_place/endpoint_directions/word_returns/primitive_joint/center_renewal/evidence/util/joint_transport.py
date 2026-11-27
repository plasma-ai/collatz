"""Allow BOTH rational centers to move on a transported centered ratio.

Compare all cheap rays at consecutive small-word prefixes.  The covers have
no imposed center-height cutoff.  Their own saturation guards are checked.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import contextlib
import io
import json
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE/'packet_trees/evidence/util'))
sys.path.insert(0, str(BASE/'complete_centers/evidence/util'))
from common import records, hist, out, v, lg
from common import require
from center_grid import canonical
from complete_grid import cover

HERE = Path(__file__).resolve().parents[1] / 'output'
words = records()
algebra = 0
for name, original, es in words:
    ms, ns, ss = hist(es)
    M = ms[0]
    for p, edge in enumerate(es):
        for qp in [F(1,3), F(-1,5), F(edge['C'],3**edge['D'])]:
            old = canonical(M,ms[p],ns[p],ss[p],F(0),qp)
            if old is None or old['zero']:
                continue
            core = F((1 << ns[p])*old['b0'],3**ss[p]*old['r0'])
            x,y = core.numerator,core.denominator
            require(old['Q'] == x - y, "joint_transport: old['Q'] == x - y")
            for j in [p+1,len(es)]:
                factor = F(3**(ss[j]-ss[p]),1 << (ns[j]-ns[p]))
                for scale in [F(1,3),F(2,5),F(1),F(3),F(32)]:
                    q0 = (scale-1)*M
                    qj = scale*factor*(ms[p]+qp)-ms[j]
                    z = canonical(M,ms[j],ns[j],ss[j],q0,qj)
                    require(z is not None and (not z['zero']), "joint_transport: z is not None and (not z['zero'])")
                    require(z['Q'] == x - y, "joint_transport: z['Q'] == x - y")
                    g = 2**min(v(x,2),ns[j])*3**min(v(y,3),ss[j])
                    require(z['r0'] * g == y * 2 ** ns[j], "joint_transport: z['r0'] * g == y * 2 ** ns[j]")
                    require(z['W'] * g >= y * 2 ** ns[j] * out(x - y), "joint_transport: z['W'] * g >= y * 2 ** ns[j] * out(x - y)")
                    algebra += 1

comparisons = []
for name, original, es in words:
    if name not in {'content_27','chronology_379','prefix_first_4099'}:
        continue
    ms,ns,ss = hist(es)
    M=ms[0]
    covers={}
    for p in range(1,len(ms)):
        threshold = 1 << (ns[p]-2)
        if threshold*(ms[p]+1) > (M+1)*3**ss[p]:
            covers[p]=None
        else:
            with contextlib.redirect_stdout(io.StringIO()):
                covers[p]=cover(name,M,ms[p],ns[p],ss[p])
    for p in range(1,len(ms)-1):
        a,b=covers[p],covers[p+1]
        if not a or not b or not a['witnesses']:
            continue
        next_rays={}
        for z in b['witnesses']:
            R=F(z['b0'],z['r0'])
            if R not in next_rays or z['W']<next_rays[R]['W']:
                next_rays[R]=z
        e=es[p]
        transported={}
        for z in a['witnesses']:
            R=F(z['b0']*3**e['D'],z['r0']*2**e['K'])
            qj=(3**e['D']*F(z['qj'])-e['C'])/2**e['K']
            w=canonical(M,ms[p+1],ns[p+1],ss[p+1],F(z['q0']),qj)
            if R not in transported or w['W']<transported[R]['W']:
                transported[R]=w
        common=set(transported)&set(next_rays)
        fixed_best=min(w['W'] for w in transported.values())
        joint_best=min(next_rays[R]['W'] for R in common) if common else None
        improved=sum(next_rays[R]['W']<transported[R]['W'] for R in common)
        bestw=min((next_rays[R] for R in common),key=lambda z:z['W']) if common else None
        row=dict(name=name,p=p,old_rays=len(transported),next_rays=len(next_rays),
                 retained_rays=len(common),jointly_improved_rays=improved,
                 joint_attains_global=joint_best == b['best']['W'],
                 fixed_source_attains_global=fixed_best == b['best']['W'],
                 joint_min_price=joint_best, next_global_min_price=b['best']['W'],
                 best_fixed_source_margin=ns[p+1]-lg(fixed_best),
                 best_joint_margin=None if joint_best is None else ns[p+1]-lg(joint_best),
                 next_global_margin=ns[p+1]-lg(b['best']['W']),
                 best_joint=bestw)
        comparisons.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='best_joint'}),flush=True)
result=dict(algebra_checks=algebra,comparisons=comparisons)
(HERE/'joint_transport.json').write_text(json.dumps(result,indent=2)+'\n')
print('exact joint-ray checks',algebra,flush=True)
