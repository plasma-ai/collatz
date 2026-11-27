"""Exact replay of source refinement witnesses; it makes no universal supplier claim."""
from fractions import Fraction as F
import json

from word_order import numerators,compositions
from arc_refinement import decode,refine
from neighbor_refinement import neighbors
from finite_graph import maximum_root,analyze
from harmonic import early_cycle,source_case
from minimum_cut import test_case


def require(p,label):
    if not p:
        raise AssertionError(label)


def main():
    bound_checks=0
    for m,b in [(3,1),(3,59),(5,1),(3,-1)]:
        for d in range(1,6):
            cap=(m**d).bit_length()+3
            for a in range(d,cap+1):
                for w in compositions(a,d):
                    D,N=numerators(w,m);z=F(b*N[0],D)
                    if z>0:
                        require(z<=maximum_root(d,m,b),'positive return-root maximum')
                        bound_checks+=1

    unit=[]
    for n,endpoint,word,z,adj in [
        (231,233,(1,1,2,1,1,2,6,1,1,1,1,2,2,1,2,1,1),F(1441352971,5077565),(283,285)),
        (285,283,(3,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2),F(1178670569,5077565),(231,233))]:
        y,w,xs=decode(F(n),17,3,1)
        D,N=numerators(w)
        require((y,w,F(N[0],D),neighbors(z,1))==(endpoint,word,z,adj),'unit refinement cycle')
        require(early_cycle(xs,y) is None,'unit cycle not an early actual cycle')
        unit.append(dict(n=n,endpoint=endpoint,root=str(z),neighbors=adj))
    require(refine(F(231),17,3,1)['path']==['231','283','1'],'first nearest exit')
    require(refine(F(285),17,3,1)['path']==['285','233'],'second nearest exit')
    require(F(1441352971+1178670569,5077565)==516,'refinement trace mean is even 258')
    require(refine(F(257),17,3,1)['path']==['257','415','5','1'],'first trace-neighbor failure')
    require(refine(F(259),17,3,1)['path']==['259','365'],'second trace-neighbor failure')
    unit_graphs=[analyze(d,early_return=True) for d in range(2,18)]
    require([g['length'] for g in unit_graphs if g['cyclic_components']]==[17],'unit graph cycle scope')
    require(unit_graphs[-1]['samples'][0]['vertices']==[231,285],'unit graph exact component')

    old=analyze(3,3,17)
    require(any(s['vertices']==[1,5,7] and s['closed'] for s in old['samples']),
            'exact-length decoder has a closed false trap')
    y,w,xs=decode(F(1),3,3,17)
    require(early_cycle(xs,y)==(0,2,(F(1),F(5))),'first-repeat repair')
    closed_test=[analyze(d,3,b,early_return=True) for b in range(1,60,2) for d in range(2,9)]
    require(not any(g['closed_nonreturn_components'] for g in closed_test),
            'finite early-return closed-component first test')

    eight=(1,1,3,1,1,2,1,3)
    base=source_case(eight)
    restored=source_case(eight,restore_source_grid=True)
    require(base['original_attempts']==12,'same retained seed family')
    require(base['refinements']==restored['refinements'],'source-grid restoration first test')
    require(base['refinements'][0]['visited']==17 and not base['refinements'][0]['hits'],
            'exhausted eight-phase seed graph')
    longword=(1,)*12+(2,3,7)
    long=source_case(longword)
    require([(r['length'],len(r['hits'])) for r in long['refinements']]==[(5,4),(15,2)],
            'retained harmonic refinement exact returns')
    for row in long['refinements']:
        for hit in row['hits']:
            vals=list(map(F,hit['values']));y,w,xs=decode(vals[0],len(vals),3,1)
            require(y==vals[0] and xs==vals and w==hit['word'],'all new literal rows and closure')
            require(len(set(vals))==len(vals),'primitive target rank')
    offset=source_case((1,3,2,1,1,2,5,1,1,4,7),3,59)
    require(len(offset['refinements'][0]['hits'])==4,'offset harmonic refinement returns')

    cases=[('retained',longword,3,1),('eight_phase',eight,3,1),
           ('offset59',(1,3,2,1,1,2,5,1,1,4,7),3,59),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1)]
    expected={'minus5':0,'minus17':1,'five13':1,'five17':0}
    for name,w,m,b in cases:
        if name in expected:
            actual=source_case(w,m,b)
            require(sum(len(r['hits']) for r in actual['refinements'])==expected[name],'harmonic native controls')
    cuts={name:test_case(w,m,b) for name,w,m,b in cases}
    require(cuts['retained']['root']=='4836217/3605639','retained minimum root')
    require(cuts['eight_phase']['root']=='4727/1909','eight-phase minimum root')
    for name in ('retained','eight_phase'):
        require(cuts[name]['native_q']==1 and cuts[name]['result']['counts']=={'fixed_point':2},
                'full conductor cancellation but only trivial returns')
    for name in ('minus5','minus17'):
        require(cuts[name]['result']=='wrong_sign_root','negative control')
    for name in ('five13','five17'):
        require(cuts[name]['result']['hits'][0]['values']==['1','3'],'5x+1 lower control return')
    for k in range(2,7):
        a=(3**k).bit_length()
        for w in compositions(a,k):
            D,N=numerators(w)
            if len(set(N))==k:
                xs=[F(n,D) for n in N];i=xs.index(min(xs))
                v=tuple(w[(i+t)%k] for t in range(1,k));dv,nv=numerators(v)
                z=F(nv[0],dv)
                require(0<z<min(xs) and z<k-1,'minimum-cut bound across primitive word samples')

    return dict(status='passed',bound_checks=bound_checks,unit_cycle=unit,
                         unit_graph_lengths=list(range(2,18)),early_closed_cases=len(closed_test),
                         eight_graph=base['refinements'][0],minimum_cuts=cuts)
