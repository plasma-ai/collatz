"""Reversal, rank, coalescence and the declared finite signed-seed bank."""
from collections import Counter
from pathlib import Path
import json
from words import carry, det, conductor, need, phases, step, trace, canonical

ASSETS=Path(__file__).resolve().parents[1]/"assets"

def first_tests():
    report = {}
    # N1: the first failing reversal is unchanged by every rotation.
    w = (1,1,1,2,5)
    r = w[::-1]
    report['reversal'] = {'source':w, 'source_conductor':conductor(w),
        'reversed':r, 'rotation_conductors':
        [conductor(r[i:]+r[:i]) for i in range(len(r))]}
    need(conductor(w) == 781, 'retained source conductor')
    need(all(conductor(r[i:]+r[:i]) == 71 for i in range(len(r))),
         'rotation does not repair reversal')
    pair = [(1,2,2), (1,1,3)]
    report['rank_pair'] = [{'word':v, 'phases':phases(v,5),
                           'conductor':conductor(v)} for v in pair]
    edited=(1,1,1,3,4)
    need(carry(edited)-carry(w)==32,'adjacent clock transfer coefficient')
    report['clock_transfer']={'source':w,'target':edited,'carry_change':32}
    cs=(1,2,2,2,2,2,2)
    ct=(1,2,2)
    sx=phases(cs,6005)
    tx=phases(ct,6005)
    need(min(tx)>max(sx),'period-first consumer need not have a small seed')
    report['changed_counts']={'source':sx,'target':tx,
        'source_conductor':conductor(cs),'target_conductor':conductor(ct)}
    # N2: plus-coupling is not the inverse of the coalescence identity.
    report['merge_sign'] = {'q':1, 'x':11, 'plus_seed':3,
        'Tx':step(11,1)[0], 'Tseed':step(3,1)[0],
        'corrected_x':13, 'Tcorrected_x':step(13,1)[0]}
    need(step(11,1)[0] != step(3,1)[0], 'wrong sign refuted')
    for d in (1,5,13,29,2428309,-1):
        for z in (1,3,5,7,17):
            if 3*z+d and 4*z+d:
                need(step(4*z+d,d)[0] == step(z,d)[0],
                     'correct coalescence identity')
    # The q=7 primitive 2-cycle gives an actual plus-coupled merging seed.
    xs = phases((1,3),7)
    need((xs[0]+7) % 4 == 0, 'coupled seed integer')
    y = (xs[0]+7)//4
    report['merge_native'] = {'source':xs, 'x':xs[0], 'seed':y,
        'trace':trace(y,7)}
    # N3: all eight exact states, and then their (a,b) pairs with |c| <= 64.
    states = [(0,2,-1),(0,2,-3),(0,3,-3),(1,0,-1),
              (4,0,-1),(3,0,3),(0,1,1),(0,3,1)]
    wider = [(a,b,c) for a,b in sorted({(a,b) for a,b,c in states})
             for c in range(-63,64,2)]
    records = [
        ('base',(2,),1,3),
        ('native5',(1,2,2),5,3),
        ('native13',(1,2,1,2,2),13,3),
        ('p186793',(1,)*12+(2,3,7),2428309,3),
        ('minus5',(1,2),-1,3),
        ('minus17',(1,1,1,2,1,1,4),-1,3),
        ('negative5',(1,2),1,3),
        ('negative17',(1,1,1,2,1,1,4),1,3),
        ('five13',(1,1,5),1,5),
        ('five17',(1,3,3),1,5),
    ]
    data = json.loads((ASSETS/'native29_sources.json').read_text())
    need(len(data) == 2, 'two retained native-29 controls')
    for i,r in enumerate(x for x in data if x['forcing']==29 and len(x['word'])==41):
        records.append((f'native29_{i}',tuple(r['word']),29,3))
    basin=[]
    for label,w,d,m in records:
        xs = phases(w,d,m)
        source = frozenset(xs)
        rank = (len(xs),max(abs(x) for x in xs))
        cached = {}
        entry = {'label':label, 'source':xs, 'rank':rank}
        for box,table in [('eight',states),('wide',wider)]:
            counts=Counter()
            witnesses={}
            for x in xs:
                for a,b,c in table:
                    n=2**a*x-c*d
                    if n % 2**b:
                        counts['noninteger']+=1
                        continue
                    y=n//2**b
                    if y==0 or y%2==0 or (y>0)!=(x>0):
                        counts['bad_sign_or_parity']+=1
                        continue
                    if y not in cached:
                        cached[y]=trace(y,d,m)
                    t=cached[y]
                    if t['status'] != 'cycle':
                        tag=t['status']
                    else:
                        cy=frozenset(t['values'])
                        cy_rank=(len(cy),max(abs(v) for v in cy))
                        if cy==source:
                            tag='source_cycle'
                        elif m==3 and len(cy)==1 or m==5 and cy=={1,3}:
                            tag='base_or_constant'
                        elif cy_rank<rank:
                            tag='lower_nonconstant'
                        else:
                            tag='other_nonconstant'
                        if d>0 and m==3:
                            need(conductor(t['word'])==conductor(w),
                                 'single-phase signed seeds preserve native conductor')
                    counts[tag]+=1
                    if tag not in witnesses:
                        witnesses[tag]={'anchor':x,'state':(a,b,c),'seed':y,
                                        'trace':t}
            entry[box]={'counts':dict(counts),'witnesses':witnesses}
        basin.append(entry)
        print(label, {box:entry[box]['counts'] for box in ('eight','wide')},flush=True)
    report['basin']=basin
    return report
