"""Exact source-completion, reset, running-minimum and pd-drop controls.

Reconstructs both retained integer fixtures. Finite two-rank optima use
matched remaining-odd caps, never an asserted infinite exponent cutoff.
All claimed finite witnesses are regenerated; no cached result is read.
"""
from fractions import Fraction as F
from tools import Checker, evidence_parser
from util import capacity as c
from util import fragments as f


def mixed_cases():
    count=0
    for seed in (7,27,97,871,6171,837799,63728127):
        xs=c.tolls.complete_orbit(seed)
        anchors=c.tolls.pd_anchors(xs)
        for c0,c1 in zip(anchors,anchors[1:]):
            r=c.chain_rows(xs,[c0,c1])[0]
            if not r['o']:
                continue
            a=8
            pieces=[]
            source=3**(a+r['o'])*r['B']-1
            for l,K in c.runs(3**a*r['m']-1):
                H=max(0,(3**a*r['toll']).bit_length()-r['k'])
                left=min(K,max(l,H))
                if left<K and not (source>>(r['k']+left))&1:
                    left+=1
                if left<K:
                    piece=(a+r['o'],r['k']+left,r['k']+K)
                    c.check(piece[1:] in c.runs(source),'maximal mixed-stretch suffix')
                    pieces.append(piece)
            c.valid(r['B'],pieces)
            count+=1
    return count


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker=Checker()
    xs,cs,ds=c.base.control()
    ys,ats=c.tolls.crt_orbit()
    for name,orbit,anchors,s in [('deep',xs,cs,12),('crt',ys,ats,8)]:
        rows=c.chain_rows(orbit,anchors)
        bare=c.backwards(rows,s,False)
        complete=c.backwards(rows,s,True)
        checker.check(f'{name}: maximal completion adds no source reward',
                      all(x['before']==x['after'] for x in complete)
                      and complete[-1]['selected']==bare[-1]['selected'])
        rm=c.rm_test(orbit,anchors)
        checker.check(f'{name}: exact running-minimum storage checks',
                      rm==({'pairs':190,'structural':37} if name=='deep'
                           else {'pairs':3,'structural':3}))
        identities=c.finite_identity(rows,s)
        expected_sum='93461/10' if name=='deep' else '668'
        checker.check(f'{name}: complete finite shifted and unshifted reset identities',
                      identities['sum_R']==expected_sum)
        expected=F(14897,25) if name=='deep' else F(3543,25)
        for filling in (False,True):
            fragments=f.fragment_transport(rows,s,filling)
            initial=fragments[-1]
            checker.check(f'{name}: discarded-region repair, filling={filling}',
                          F(initial['geometric']['value'])==expected
                          and F(initial['harmonic']['value'])==expected
                          and initial['geometric']['profitable_intervals']==2)
            print(name,'filling',filling,'source',initial)
        terminal=c.backwards(rows,s,False,True)[-1]
        expected_terminal=F(14897,25) if name=='deep' else F(25047,50)
        expected_harmonic=F(14897,25) if name=='deep' else F(37858,75)
        checker.check(f'{name}: retain actual terminal inventory',
                      F(terminal['geometric'])==expected_terminal
                      and F(terminal['harmonic'])==expected_harmonic)
        if name=='crt':
            checker.check('terminal CRT ancestry recovers a third maximal source interval',
                          terminal['selected']==[(0,160,288),(128,363,417),(256,872,1312)])
        for filling in (False,True):
            extra=f.fragment_transport(rows,s,filling,True)[-1]
            checker.check(f'{name}: fragments preserve terminal inventory, filling={filling}',
                          F(extra['geometric']['value'])==expected_terminal
                          and F(extra['harmonic']['value'])==expected_harmonic)
        print(name,'RM',rm,'remainder sum',identities['sum_R'],flush=True)
    mixed=mixed_cases()
    checker.check('mixed pd stretches retain shallow odd letters',mixed==45)
    formal=c.depth_word_test()
    checker.check('formal H1 word permits arbitrarily small relative depth drops',
                  formal['adjacent_checks']==10865 and formal['interior_checks']==54325
                  and formal['drop_ratios'][0]=='17/256'
                  and formal['drop_ratios'][-1]=='33/1024')
    concentrated=f.concentrated()
    last=concentrated[-1]
    checker.check('concentrated positive integer with globally pd collapse',
                  last==dict(D=16384,next_depth=40,bank_bits=245,initial_y_bits=16629,
                             depth_ratio='5/2048',prescribed_pd=7,total_prescribed=7,
                             min_pd_depth_through_window=24,orbit_length=144149))
    checker.check('all four finite controls certify their prescribed pd anchors',
                  len(concentrated)==4 and all(x['prescribed_pd']==7 for x in concentrated))
    print('Concentrated actual pd controls:',concentrated)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
