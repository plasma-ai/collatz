"""Test native affine combinations, then verify the full source-weight module.

All positive observed return centers with nonnative denominator dividing 11
are allowed as auxiliary rows. Native weights may be signed and may spend a
factor 11 in their denominator. Ignoring auxiliary body costs strengthens the
absence test. Complete output prices are replayed from exact witnesses.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, orbit, need, pair, v2
from support_bank import N0, INIT

hs=orbit(N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
A,B=INIT
q0=F(A*N0+B,A)
returns={}
for j in range(1,149):
    for i in range(j):
        q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
        if q>0 and 11%core(q.denominator)==0:
            returns.setdefault(q,dict(i=i,j=j))


def cc(q):
    return F(core(q.numerator),core(q.denominator))


def row(q):
    return q.denominator,q.numerator-N0*q.denominator


targets={}
blocks=json.loads((OUT/'common_content.json').read_text())['blocks']
for b in blocks:
    for e in b:
        q,qq=F(e['q_in']),F(e['q_out'])
        z=pair(hs[e['t']],row(q),row(qq))
        need(z and z['paid'] and z['prototype'] and z['subquarter'],'priced output replay')
        targets.setdefault(qq,dict(t=e['t'],R0=e['R0'],S0=e['S0']))

matches={q:[] for q in targets}
for qa,wa in returns.items():
    delta_classes={}
    for qb,wb in returns.items():
        if qa==qb:
            continue
        delta_classes.setdefault(cc(qb-qa),[]).append((qb,wb))
    for q in targets:
        if q==qa:
            continue
        target_class=cc(q-qa)
        for d in (1,11):
            for qb,wb in delta_classes.get(d*target_class,[]):
                lam=(q-qa)/(qb-qa)
                if lam in (0,1):
                    continue
                need(core(lam.numerator)==1 and core(lam.denominator) in (1,11),'native weight')
                need(q==(1-lam)*qa+lam*qb,'exact affine reconstruction')
                matches[q].append(dict(a=wa,b=wb,qa=str(qa),qb=str(qb),weight=str(lam),
                    available=max(wa['j'],wb['j'])<=targets[q]['t']))

# Canonical module basis: initial odd run followed by its first even state.
d=v2(N0+1)
base_high=F(N0+1)
base_low=F(hs[d]['x'])/P[d]
gap=base_high-base_low
need(gap==F(2,3)**d,'native basis gap')
module=[]
for q,meta in targets.items():
    lam=(q-base_low)/gap
    need(q==base_low+lam*gap,'full module reconstruction')
    need(11%core(lam.denominator)==0,'weight in (1/11) Z[1/6]')
    module.append(dict(**meta,q=str(q),weight=str(lam),
                       weight_core_num=core(lam.numerator),
                       weight_core_den=core(lam.denominator),
                       core_num_bits=core(lam.numerator).bit_length()))

out=dict(source=N0,initial=list(INIT),initial_payment=71,return_originals=len(returns),
         targets=len(targets),globally_native_affine_targets=sum(bool(x) for x in matches.values()),
         causally_native_affine_targets=sum(any(m['available'] for m in ms) for ms in matches.values()),
         matches=[dict(q=str(q),matches=ms) for q,ms in matches.items() if ms],
         module_basis=dict(depth=d,low=str(base_low),high=str(base_high),gap=str(gap)),
         module=module)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('matches','module')},indent=2))
print('canonical weight core bits', [x['core_num_bits'] for x in module])
