"""First test of literal common-content certificates on the fixed source.

Rebuilds both complete edge banks. Distinguishes a pair of source differences
whose reduced cores match an exchange from a source difference actually
dividing the incoming numerator. Runtime about 15 seconds.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
import support_bank as sb
from arithmetic_checks import core, pair, need

data=json.loads((EV/'assets/pigeonhole_joint.json').read_text())
n=data['source']
hs=sb.history(n,149)
q0=F(data['path'][0]['q_in'])
q1=F(data['path'][0]['q_out'])
U0=core(q0.numerator)
tri0=sb.triple_key(q1/q0)


@lru_cache(None)
def pools(t):
    plus={}
    diffs={}
    for j in range(t+1):
        z=hs[j]['x']+1
        plus.setdefault(core(z),(j,z))
        for i in range(j):
            z=abs(hs[j]['x']-hs[i]['x'])
            need(z>0,'distinct actual states')
            diffs.setdefault(core(z),(i,j,z))
    return plus,diffs


def supported(U,t):
    for z in (U0,*pools(t)[1]):
        while (g:=gcd(U,z))>1:
            U//=g
        if U==1:
            return True
    return False


def certificates(e,t,incoming):
    R,S=e['R0'],e['S0']
    U=core(incoming.numerator)
    result={}
    for name,pool in zip(('plus_one','differences'),pools(t)):
        witnesses=[]
        backed=[]
        for a,wa in pool.items():
            if a%S:
                continue
            b=a//S*R
            if b not in pool:
                continue
            g=gcd(a,b)
            need((b//g,a//g)==(R,S),'exact cofactor match')
            w=dict(incoming_source=wa,outgoing_source=pool[b],core_in=a,core_out=b,
                   common_core=g,common_paid_in=gcd(g,U),whole_incoming_divides=U%a==0)
            witnesses.append(w)
            if U%a==0:
                backed.append(w)
        result[name]=dict(count=len(witnesses),backed_count=len(backed),
                          witnesses=witnesses[:8],backed_witnesses=backed[:8])
    return result


cuts,idx=sb.build([104,109],hs)
deadline=sb.Cut(hs[112])
first=sb.outgoing(cuts[104],q1,idx[104],('exchange',))
blocks=[]
for e in first:
    if not cuts[109].body(e['q']) or not supported(core(e['q'].numerator),104):
        continue
    for f in sb.outgoing(cuts[109],e['q'],idx[109],('exchange',)):
        if not deadline.body(f['q']) or not supported(core(f['q'].numerator),109):
            continue
        if len({q0,q1,e['q'],f['q']})!=4:
            continue
        if len({tri0,sb.triple_key(e['ratio']),sb.triple_key(f['ratio'])})!=3:
            continue
        record=[]
        for t,q,edge in ((104,q1,e),(109,e['q'],f)):
            old=(q.denominator,q.numerator-n*q.denominator)
            new=(edge['q'].denominator,edge['q'].numerator-n*edge['q'].denominator)
            z=pair(hs[t],old,new)
            need(z and z['paid'] and z['prototype'] and z['subquarter'],'full price')
            record.append(dict(t=t,R0=edge['R0'],S0=edge['S0'],ratio=str(edge['ratio']),
                               q_in=str(q),q_out=str(edge['q']),
                               certificates=certificates(edge,t,q)))
        blocks.append(record)
summary={}
for kind in ('plus_one','differences'):
    summary[kind]=dict(
        both_cofactor_certified=sum(all(e['certificates'][kind]['count'] for e in b) for b in blocks),
        both_reservoir_backed=sum(all(e['certificates'][kind]['backed_count'] for e in b) for b in blocks),
        first_cofactor_certified=sum(bool(b[0]['certificates'][kind]['count']) for b in blocks),
        second_cofactor_certified=sum(bool(b[1]['certificates'][kind]['count']) for b in blocks))
initial_gcds={}
for t in (71,104,109,112,148):
    g=1
    for d in pools(t)[1]:
        g=lcm(g,gcd(U0,d))
    initial_gcds[t]=g
out=dict(source=n,initial=list(data['originals'][0]),initial_payment=71,
         complete_blocks=len(blocks),summary=summary,initial_common_part=initial_gcds,
         blocks=blocks)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='blocks'},indent=2))
