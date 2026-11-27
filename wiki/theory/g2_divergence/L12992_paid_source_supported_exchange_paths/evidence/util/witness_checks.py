"""Replay the exact finite witnesses from original rows, without calling the search.

This is same-author exact checking, not independent verification. The last
outgoing row is also tested at the actual first-descent cut 149.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import re

from arithmetic_checks import core, local, need, orbit, pair

OUT = Path(__file__).resolve().parents[1] / 'assets'
FIXED = (133734320049626216811,308396621495008988467)
TAGS = ('source_support_repeated', 'source_support_fresh', 'gap_support_fresh', 'pigeonhole_short_lookahead', 'pigeonhole_repeated', 'pigeonhole_joint')


def body(z,row):
    a,b=local(z,row)
    return a*a<=z['x']**3 and 0<a*z['x']+b<=2*a*z['x']


def replay(tag):
    data=json.loads((OUT/f'{tag}.json').read_text())
    n=data['source']
    hs=orbit(n,149)
    need(all(z['x']>=n for z in hs[:149]) and hs[149]['x']<n,'actual first descent')
    need(len({z['x'] for z in hs[:149]})==149,'actual distinct positive prefix')
    originals=[tuple(row) for row in data['originals']]
    need(len(originals)==len(data['path'])+1,'path size')
    qs=[]
    for A,B in originals:
        need(A>0 and gcd(A,B)==1 and A*n+B>0,'positive primitive original')
        qs.append(F(A*n+B,A))
    need(body(hs[71],originals[0]),'initial complete payment')
    if not data['rule']['gap_initial']:
        need(originals[0]==FIXED,'fixed initial row')
    else:
        need(qs[0]==F(5*(n+1),9),'alternative paid initial row')
    initial_core=core(qs[0].numerator)
    triples=set()
    checked=[]
    for i,edge in enumerate(data['path']):
        t=edge['t']
        q,qq=qs[i:i+2]
        need(q==F(edge['q_in']) and qq==F(edge['q_out']),'original evaluations')
        ratio=qq/q
        need(ratio==F(edge['ratio']),'same-source exact multiplier')
        R0,S0=core(ratio.numerator),core(ratio.denominator)
        need((R0,S0)==(edge['R0'],edge['S0']),'relative cores')
        U,V=core(q.numerator),core(q.denominator)
        need(U%S0==0,'incoming source consumption')
        gg=gcd(V,R0)
        need(core(qq.numerator)==U*R0//(S0*gg) and core(qq.denominator)==V//gg,'exact U,V exchange')
        z=pair(hs[t],originals[i],originals[i+1])
        need(z and z['paid'] and z['subquarter'] and z['prototype'],'both rows and full pair price')
        need(z['J']/hs[t]['x']==F(edge['J_over_X']),'stored price')
        tri=tuple(sorted(map(abs,z['z'])))
        if data['rule']['fresh']:
            need(tri not in triples,'full primitive triple freshness')
        triples.add(tri)
        if i+1<len(data['cuts']):
            need(body(hs[data['cuts'][i+1]],originals[i+1]),'next scheduled transport')
        rem=core(qq.numerator)
        for cover in edge['source_cover']:
            label,factor=cover[:2]
            need(factor>1 and rem%factor==0,'source cover factor')
            rem//=factor
            if label=='initial':
                need(initial_core%factor==0,'initial source divisor')
            elif label in ('n','n+1'):
                need((n+(label=='n+1'))%factor==0,'constant source divisor')
            elif label.startswith('d'):
                j=int(label[1:])
                need(0<j<=t and hs[j]['x']>n and (hs[j]['x']-n)%factor==0,'positive source gap divisor')
            else:
                matched=re.fullmatch(r'abs\(X(\d+)-X(\d+)\)',label)
                need(matched is not None,'explicit difference label')
                a,b=map(int,matched.groups())
                need(0<=a<b<=t,'observed difference')
                witness=cover[2]
                p=witness['prime']
                diff=abs(hs[a]['x']-hs[b]['x'])
                need(5<=p<=t and all(p%d for d in range(2,int(p**0.5)+1)),'pigeonhole prime')
                need(diff>0 and diff==witness['dividend'] and diff%p==0,'same-source positive dividend')
                while factor%p==0:
                    factor//=p
                need(factor==1,'supported prime power; not a claimed dividend multiplicity')
        need(rem==1,'complete source support cover')
        checked.append(dict(t=t,leading_in=z['a'],leading_out=z['c'],J_over_X=str(z['J']/hs[t]['x']),
                            next_deadline=data['cuts'][i+1] if i+1<len(data['cuts']) else None))
    if data['rule']['fresh']:
        need(len(set(originals))==len(originals),'original freshness')
    terminal=body(hs[149],originals[-1]) if len(data['path'])==len(data['cuts']) else None
    if terminal is not None:
        need(terminal,'final outgoing payment at first descent 149')
    return dict(tag=tag,edges=len(data['path']),distinct_originals=len(set(originals)),
                distinct_triples=len(triples),initial_payment_cut=71,
                final_outgoing_paid_at_first_descent_149=terminal,checked=checked)
