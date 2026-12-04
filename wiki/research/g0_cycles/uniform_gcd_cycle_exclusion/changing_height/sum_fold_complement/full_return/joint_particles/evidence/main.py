"""Exact evidence for the joint-particle normal form and complete word operations.

Rebuilds the retained complete sources and local controls. No source-conditioned
unit-forcing selector or exclusion of E_min is checked or claimed.
"""
import json
from pathlib import Path
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    here=Path(__file__).resolve().parent
    sys.path.insert(0,str(here/'util'))
    import particle_checks
    import flag_checks
    import transfer_checks
    check=Checker()
    particles=particle_checks.run()
    check.check('three complete ordinary control sources at their original forcings',
                len(particles['sources'])==3
                and all(s['closed'] and s['all_positive'] for s in particles['sources']))
    checks=[(s['delta'],s['ds'],s['d'],s['peak_population']) for s in particles['sources']]
    check.check('actual physical denominators and state populations',
                checks==[(17,[17],[1],3),(85,[17],[5],3),(5,[1],[5],1)])
    for source,power in zip(particles['sources'],(2454,2453,443)):
        check.check(source['name']+' exact population-capacity upper bound',
                    all((b['population']<<power)<=b['count'] for b in source['bins']))
    ray=particles['ray']
    check.check('fixed actual-denominator two-flip ray and five exact samples',
                ray['H']==40 and ray['delta']==((1<<80)-1)//3
                and [r['parameter'] for r in ray['rows']]==[0,1,2,1024,1<<40]
                and all(r['tags']==[(41,6,82),(41,1,82)] for r in ray['rows']))
    check.check('H49 exact certificate, six small resets, and native controls',
                not particles['auxiliary']['H49']['events']
                and [r['loss'] for r in particles['auxiliary']['resets']]
                ==[542,37278,2388382,152859038,9782981022,626110787998]
                and particles['auxiliary']['H31_guards']==(1,2147483647)
                and len(particles['native_controls'])==7)
    flags=flag_checks.run(particles['sources'])
    check.check('two complete global fixed-word original-rank minimum certificates',
                all(r['phase_certificate']['attained']
                    and r['phase_certificate']['normalized_word_period']==652
                    and r['phase_certificate']['candidate']['rank'][0]==1304
                    for r in flags[:2]))
    check.check('exact attaining flags and maximum intervals',
                [r['two'][-1]['flags'] for r in flags[:2]]==[[2,10,316],[2,12,316]]
                and [r['two'][-1]['rank'][1]//s['f'] for r,s in zip(flags,particles['sources'])][:2]
                ==[79558,76295])
    check.check('the displayed maximum intervals are strict',
                all(r['two'][-1]['rank'][1]%s['f'] for r,s in zip(flags[:2],particles['sources'][:2])))
    check.check('small control: failed phase attainment is not called a certificate',
                not flags[2]['phase_certificate']['attained']
                and len(flags[2]['all'])==32
                and flags[2]['all'][0]['rank']==flags[2]['two'][-1]['rank'])
    transfers=transfer_checks.run(particles['sources'],flags)
    check.check('every positive two-position transfer fails the complete unsigned condition',
                [r['tested'] for r in transfers]==[248682,248682,2478]
                and all(not r['unsigned_passes'] for r in transfers))
    repair=transfers[2]['repeated_repair']
    check.check('both-block repair keeps the original forcing and primitive period',
                (repair['tested'],repair['unsigned_passes'],repair['ordinary_one_flag'],repair['lower'])
                ==(590,590,3502,692)
                and repair['best']['rank'][0]==repair['original']['rank'][0]==44
                and repair['best']['rank']<repair['original']['rank'])
    check.check('exact repair word and newly recomputed actual denominators',
                repair['best']['word']==[6,6,11,4,4,4,7,9,3,5,11]*2
                and repair['best']['flags']==[2]
                and repair['best_actual_coordinates']==dict(delta=5,ds=[1],d=[5],all_positive=True)
                and repair['effective_unsigned_modulus']==repair['qM']==1)
    output=here/'output'
    output.mkdir(parents=True,exist_ok=True)
    for name,value in [('particles',particles),('flags',flags),('transfers',transfers)]:
        (output/(name+'.json')).write_text(json.dumps(value,indent=2)+'\n')
    print('Author checks only. Local rays are not closed sources; complete operation '
          'controls use changed forcing. The actual-source unit-forcing selector remains open.')
    return check.finish()


if __name__=='__main__':
    sys.exit(main())
