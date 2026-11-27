"""Independently replay the repaired source-weight blocks and freeze a witness.

The 400 continuations use one earliest representative for each first output;
they are not a count of all schedules. Also consider other first histories
when checking global freshness, without changing the mathematical rows.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, need, orbit, pair, local
from support_bank import N0, INIT, triple_key

path=(OUT/'variable_weight_blocks_replant_full_support.json')
data=json.loads(path.read_text())
hs=orbit(N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
A0,B0=INIT
q0=F(A0*N0+B0,A0)

def row(q):
    return q.denominator,q.numerator-N0*q.denominator

def source_support(z,t,allow11=False):
    z=core(z)
    if allow11:
        while z%11==0:
            z//=11
    while (g:=gcd(z,core(q0.numerator)))>1:
        z//=g
    for j in range(t+1):
        for i in range(j):
            while (g:=gcd(z,abs(hs[j]['x']-hs[i]['x'])))>1:
                z//=g
    return z==1

def body(q,t):
    a,b=local(hs[t],row(q))
    y=F(a*hs[t]['x']+b,a)
    return a*a<=hs[t]['x']**3 and 0<y<=2*hs[t]['x']

def certify(q,t,c):
    need(c['available']<=t,'causal certificate')
    qa=F(c['qa'])
    wa=c['a']
    i,j=wa['i'],wa['j']
    need(j<=t and qa==F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i]),'first actual return')
    lam=F(c['weight'])
    if not lam:
        need(q==qa,'zero-weight return')
        return
    qb=F(c['qb'])
    wb=c['b']
    i,j=wb['i'],wb['j']
    need(j<=t and qb==F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i]),'second actual return')
    need(q==qa+lam*(qb-qa),'exact affine certificate')
    need(source_support(lam.numerator,t) and source_support(lam.denominator,t,True),
         'both coefficient supports rechecked against actual differences')

def replay(first,second,terminal=None):
    seed=first['planting']
    qs,qf,qq=F(seed['q_out']),F(first['q_out']),F(second['q_out'])
    ts=[71,first['t'],second['t']]
    terminal=second['terminal'] if terminal is None else terminal
    need(ts[0]<ts[1]<ts[2]<terminal<=149,'ordered cuts')
    rec=[]
    for t,q,qp,meta in zip(ts,[q0,qs,qf],[qs,qf,qq],[seed,first,second]):
        z=pair(hs[t],row(q),row(qp))
        need(z and z['paid'] and z['prototype'] and z['subquarter'],'complete edge')
        ratio=qp/q
        R0,S0=core(ratio.numerator),core(ratio.denominator)
        need((R0,S0)==(meta['R0'],meta['S0']),'source ratio labels')
        need(core(q.numerator)%S0==0 and core(q.denominator)%core(qp.denominator)==0,
             'actual incoming divisor and no new nonnative denominator')
        need(source_support(qp.numerator,t),'actual outgoing numerator support')
        certify(qp,t,meta['certificate'])
        rec.append(dict(t=t,R0=R0,S0=S0,J=str(z['J']),J_over_X=str(z['J']/hs[t]['x']),
                        incoming_leading=z['a'],outgoing_leading=z['c'],
                        Y_over_X=str(z['Y']/hs[t]['x']),ratio=str(ratio),
                        triple=list(triple_key(ratio)),certificate=meta['certificate']))
    need(body(qq,terminal),'last payment')
    fresh_rows=len({q0,qs,qf,qq})==4
    fresh_triples=len({tuple(r['triple']) for r in rec})==3
    return dict(source=N0,initial=list(INIT),initial_payment=71,cuts=ts,terminal=terminal,
                originals=[list(row(q)) for q in (q0,qs,qf,qq)],
                q=[str(q) for q in (q0,qs,qf,qq)],edges=rec,
                fresh_originals=fresh_rows,fresh_triples=fresh_triples)

replayed=[]
for b in data['blocks']:
    replayed.append(replay(b['first'],b['second']))
direct_fresh=[r for r in replayed if r['fresh_originals'] and r['fresh_triples']]

# Search the exact requested clocks with other already checked first histories.
fixed=[]
for b in data['blocks']:
    second=b['second']
    if second['t']!=109 or not body(F(second['q_out']),112):
        continue
    qf=b['first']['q_out']
    for f in data['first']:
        if f['t']!=104 or f['q_out']!=qf:
            continue
        r=replay(f,second,112)
        if r['fresh_originals'] and r['fresh_triples']:
            fixed.append(r)

if fixed:
    witness=next(r for r in fixed if [(e['R0'],e['S0']) for e in r['edges']]
                 ==[(11507,1),(45395,311),(1,5)])
elif direct_fresh:
    witness=min(direct_fresh,key=lambda r:(r['cuts'][2],r['cuts'][1],r['terminal']))
else:
    witness=replayed[0] if replayed else None
derivation=None
if fixed:
    U0=core(q0.numerator)
    G=70582147481
    qb=F(witness['edges'][0]['certificate']['qb'])
    need((qb-q0)/q0==F(-G,2**42*U0),'exact normalized two-return gap')
    mus=[F(8388603,8388608),F(1679615,1679616),F(42998144,43046721)]
    weights=[F(5*2**19*U0,G),F(2**34*U0,3**8*G),F(2**42*48577*U0,3**16*G)]
    need([F(q)/q0 for q in witness['q'][1:]]==mus,'three cumulative ratios')
    need([F(e['certificate']['weight']) for e in witness['edges']]==weights,'source weights')
    provenance=[(18,39,106537),(22,56,662513),(1,10,31),(23,94,1567),
                (4,9,37),(7,41,311),(0,2,5),(0,4,7),(21,43,1297)]
    for i,j,f in provenance:
        need((hs[j]['x']-hs[i]['x'])%f==0,'exact actual difference dividend')
    need(G==106537*662513 and 48577==31*1567 and 11507==37*311 and 45395==5*7*1297,
         'whole support factorizations; no primality premise needed')
    a,b=local(hs[112],row(F(witness['q'][-1])))
    derivation=dict(U0=U0,G=G,second_return=[14,18],basis_gap=str(qb-q0),
                    normalized_gap=str((qb-q0)/q0),cumulative_ratios=list(map(str,mus)),
                    weights=list(map(str,weights)),support_dividends=provenance,
                    terminal_leading=a,terminal_value=str(F(a*hs[112]['x']+b,a)))
out=dict(replayed_continuations=len(replayed),
         distinct_originals_continuations=sum(r['fresh_originals'] for r in replayed),
         fresh_originals_and_triples_continuations=len(direct_fresh),
         fixed_104_109_112_fresh_histories=len(fixed),witness=witness,
         fixed_histories=fixed,derivation=derivation)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('witness','fixed_histories','derivation')},indent=2))
if witness:
    print('witness cuts',witness['cuts'],'terminal',witness['terminal'])
    print('source ratio cores',[(e['R0'],e['S0']) for e in witness['edges']])
    print('auxiliary returns',[(e['certificate']['a'],e['certificate'].get('b')) for e in witness['edges']])
