"""Replay exact PS source, original-family, content, and response tests.

Run from the repository root with Python -O. Default coverage includes all
30 retained 15601-row source pair scans, seven complete canonical triangle
scans below height 40, original bounded witnesses, two streamed 190537-row
sources, 400000 legal bounded samples, all retained close gaps, finite phase
certification, 24000 structural presentations, and all 2048 small PS words.
The --quick mode omits the seven triangle censuses, the 400000 large-source
samples, and most random structural samples; it reports that reduced scope.
Every mathematical decision is exact (MPFR supplies directed interval
endpoints only). Floating output is descriptive. Requires installed gmpy2.
Memory is below 1 GiB; large sources retain only states below height 40.
The asymptotic proof and its imported logarithmic-form theorem are NOT
verified by these finite calculations. No L526 conclusion is asserted.
"""
from pathlib import Path
import json
import sys
import math
import gmpy2 as g
from tools import evidence_parser
sys.path.insert(0,str(Path(__file__).resolve().parent/'util'))
from checks import CHECKER, ASSETS, OUTPUT, load_word, require  # noqa: E402
import forms as p  # noqa: E402
import lemmas, structural, low, narrow  # noqa: E402

def save(name,value):
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT/(name+'.json')).write_text(json.dumps(value,indent=2)+'\n')
    print(name+': exact replay completed',flush=True)
    return value

def gap_check(src,row):
    values=[]
    for labs in [row['first'],row['second']]:
        cs=p.canonical(src,labs)
        z=sum((c*src['n'][i] for i,c in cs.items()),g.mpz(0))
        require(z!=0,'close-gap values are nonzero')
        values.append(p.strip(z))
    delta=abs(values[0]-values[1])
    require(0<delta<2*src['D'],'distinct original canonical norms differ by less than two')
    return dict(K=src['K'],seed=src['seed'],first=row['first'],second=row['second'],
                gap=float(g.mpq(delta,src['D'])))

def strict_check(src,row):
    if row['kind']=='pair':
        i,j=row['labels']
        require(src['h'][i]==src['h'][j], 'strict pair has equal heights')
        k=next(k for k,h in enumerate(src['h']) if h!=src['h'][i])
        tri=p.canonical(src,[i,j,k])
        # Orient the attached same pair to agree with the canonical pair.
        require(tri[k]==0 and abs(tri[i])==1 and tri[i]==-tri[j], 'degenerate triangle is the same pair')
        pair=(i,j) if tri[i]>0 else (j,i)
        cs,gg=p.bounded(tri,pair,1,1)
        require(gg==2,'actual combined gcd in pair embedding')
    else:
        tri=p.canonical(src,row['triangle'])
        pair=row['pair']
        require(src['h'][pair[0]]==src['h'][pair[1]],'attached pair has equal heights')
        cs,gg=p.bounded(tri,pair,row['p'],row['q'])
    z=sum((c*src['n'][i] for i,c in cs.items()),g.mpz(0))
    require(z!=0 and p.strip(z)<src['D'],'literal original bounded strict witness')
    return dict(seed=src['seed'],kind=row['kind'],labels=[i for i,c in cs.items() if c],
                coefficients=[str(c) for c in cs.values() if c],v2=p.val(z,2),v3=p.val(z,3))

def main():
    args=evidence_parser(__doc__,quick=True).parse_args()
    quick=args.quick
    print('Coverage: '+('REDUCED finite replay' if quick else 'FULL declared finite replay'),flush=True)
    phase=[lemmas.phase_bound(15601,24727),lemmas.phase_bound(190537,301994)]
    require([x['r'] for x in phase]==[15,18], 'certified finite phase exponents')
    save('elementary',dict(phase=phase,atoms=lemmas.atom_counterexample(),
                          response=lemmas.response(),controls=lemmas.controls()))
    witnesses=json.loads((ASSETS/'strict_witnesses.json').read_text())
    gaps=json.loads((ASSETS/'gap_witnesses.json').read_text())
    counts={5:(268,3172316,0),6:(263,2997411,2),7:(265,3066580,2),
            22:(268,3172316,2),23:(266,3101560,4),29:(272,3317040,8),30:(264,3031864,5)}
    require([r['seed'] for r in witnesses]==list(range(1,31)),'one retained strict witness per source')
    census=[];checked=[];gap_results=[];pairfree=[]
    for row in witnesses:
        src=p.source(row['seed'])
        require(g.gcd(src['n'][0],src['D'])<src['D'],'proper positive source')
        require(math.gcd(src['K'],src['E'])==1,'primitive exponent word')
        checked.append(strict_check(src,row))
        pairs=p.all_pairs(src)
        if not pairs['strict']:pairfree.append(row['seed'])
        if row['seed'] in counts and not quick:
            triangles=p.bottom_triangles(src)
            st=triangles['stats'];expected=counts[row['seed']]
            require((st['labels'],st['count'],st['strict'])==expected and st['zero']==0,
                    'complete canonical triangle census below height forty')
            census.append(dict(seed=row['seed'],**st))
        for gap in gaps:
            if gap['K']==15601 and gap['seed']==row['seed']:gap_results.append(gap_check(src,gap))
        if row['seed']==1:
            save('coefficient_counterexamples',lemmas.coefficient_witness(src))
            c=p.canonical(src,[100,200,7000]);z=sum((v*src['n'][i] for i,v in c.items()),g.mpz(0))
            require(abs(z)>(src['D']<<1197),'largest-gap witness lower real bound')
            content=structural.content([structural.collapse(src,c,[100,200]),structural.collapse(src,c,[7000])])
            require(content==(1,0,0),'merged counterexample whole content is one')
            save('wide_and_narrow',dict(wide=structural.wide_test(src,100 if quick else 12000),
                                       narrow=structural.narrow_test(src,100 if quick else 1000)))
            if not quick:
                ns=narrow.narrow_samples(src)
                require(ns['samples']['triangles']['minority_unit3_checks']==13977,
                        'minority coefficient unit test coverage')
                save('minority_samples',ns)
    require(pairfree==[5,6,7,22,23,29,30],'exact same-height pair-free source list')
    save('small_sources',dict(strict_witnesses=checked,pairfree=pairfree,low_triangle_census=census))
    large=[]
    for seed in [1,5]:
        src=low.low_source(seed,190537,301994)
        require(min(src['h'])==25 and max(src['h'])==15298,'streamed large-source height range')
        require(src['gcd_SD']==1,'large source is proper without common cancellation')
        pairs=p.all_pairs(src)
        require(not pairs['strict'],'all same-height pairs below forty are nonstrict')
        row=dict(seed=seed,pairs=pairs['stats'],labels=len(src['n']))
        if not quick:
            row['bounded']=low.bounded_search(src,cut=38)
            require(row['bounded']['count']==200000 and row['bounded']['strict']==0,
                    'declared legal bounded large-source sample')
        large.append(row)
        for gap in gaps:
            if gap['K']==190537 and gap['seed']==seed:gap_results.append(gap_check(src,gap))
    save('large_sources',large);save('canonical_gaps',gap_results)
    params=[]
    for K,E in [(306,485),(15601,24727),(190537,301994)]:
        mc,md,close=structural.closing_parameters(K,E)
        params.append(dict(K=K,E=E,mc=mc,md=md,close=close))
    src=structural.literal(load_word(306,485,1))
    require(g.gcd(src['n'][0],src['D'])<src['D'],'even-period source proper')
    require(min(src['h'])==11 and max(src['h'])==38,'even-period source heights')
    tails=structural.tail_test()
    require(tails['evaluations']==10240 and tails['contexts']==76 and tails['formal_zeros']==512,
            'all fixed-context tail cases including formal zeros')
    require(tails['tails2']==6 and tails['tails3']==128,'actual finite valuation events')
    save('parameters_and_tails',dict(parameters=params,tails=tails))
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
