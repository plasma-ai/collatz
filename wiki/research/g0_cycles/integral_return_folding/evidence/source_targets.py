# evidence: entry
"""Exact source-conditioned interface and low-exit counterexamples.

Default and --quick have identical scope: all260 resonant primitive
necklaces through fourteen macros, all phase guards, and every target
composition needed for the six retained counterexamples. Allow a few
seconds and256 MiB. No random search or cached success is used.
"""
import json
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
from runpy import run_path
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
LIB=run_path(str(HERE/'util/return_certificates.py'))
require=LIB['require']


def numerator(word):
    n=0
    for i,e in enumerate(word):
        n=3**e*n+e*2**i
    return n


def bits(runs):
    return tuple(int(i%2==0) for i,n in enumerate(runs) for _ in range(n))


def primitive(word):
    return all(word != word[:d]*(len(word)//d)
               for d in range(1,len(word)) if len(word)%d==0)


def three_target(k,z,g):
    p2=[pow(2,j,g) for j in range(k+z+1)]
    p3=[pow(3,j,g) for j in range(k+1)]
    for a,c in combinations(range(1,k),2):
        u=(p3[a]-p2[a])*p3[k-a]%g
        v=(p3[c-a]-p2[c-a])*p3[k-c]*p2[a]%g
        w=(p3[k-c]-p2[k-c])*p2[c]%g
        for b,d in combinations(range(1,z),2):
            if (u+v*p2[b]+w*p2[d])%g==0:
                return [a,b,c-a,d-b,k-c,z-d]
    return None


def verify_counterexamples():
    data=json.loads((HERE/'assets/source_target_witnesses.json').read_text())
    rows=data['power_repairs']+data['coprime_counterexamples']
    for row in rows:
        word=tuple(e for c in row['source_macro']
                   for e in ((1,1,0) if c=='A' else (1,1,1,0,0)))
        a,k,g=row['A'],row['K'],row['g']
        delta=2**a-3**k
        require(primitive(row['source_macro']) and primitive(word), 'primitive source at both scales')
        require((len(word),sum(word),numerator(word))==(a,k,row['N']), 'literal source totals and numerator')
        require(delta==row['Delta'] and gcd(row['N'],delta)==g and 0<g<delta,
                'full source gcd and nonordinary scope')
        require(numerator(bits([k,a-k]))%g!=0, 'no one-exit target')
        for aa in range(1,k):
            for bb in range(1,a-k):
                require(numerator(bits([aa,bb,k-aa,a-k-bb]))%g!=0,
                        'complete two-exit exclusion')
        repair=row.get('power_target')
        if repair:
            base=bits(repair['base_runs']); power=repair['power']
            require((len(base)*power,sum(base)*power)==(a,k), 'power target totals')
            db=2**len(base)-3**sum(base)
            require(delta%db==0 and db==repair['base_Delta'], 'geometric denominator')
            geom=delta//db; rem=g//gcd(g,geom)
            require(rem==repair['remaining_modulus'] and numerator(base)%rem==0,
                    'full gcd admission after primitive-root reduction')
            require(numerator(base*power)==geom*numerator(base), 'literal geometric numerator')
            require(numerator(base*power)%g==0 and primitive(base), 'admissible primitive-root repair')
        else:
            require(gcd(a,k)==1, 'coprime totals exclude nontrivial powering')
            target=bits(row['three_exit_runs'])
            require((len(target),sum(target))==(a,k) and numerator(target)%g==0,
                    'exact three-exit repair')
    for row in data['three_exit_tests']:
        target=three_target(row['K'],row['A']-row['K'],row['g'])
        require(target==row['three_exit_runs'], 'complete three-exit first-hit or exclusion')
        if target:
            require(numerator(bits(target))%row['g']==0, 'independent three-exit numerator')


def verify_counting():
    for a in range(2,13):
        observed={}
        for w in product((0,1),repeat=a):
            k=sum(w)
            if k in (0,a):
                continue
            e=LIB['exits'](w)
            observed[k,e]=observed.get((k,e),0)+1
        for k in range(1,a):
            for e in range(1,min(k,a-k)+1):
                require(e*observed[k,e]==a*comb(k-1,e-1)*comb(a-k-1,e-1),
                        'exact rooted exit-count formula')


def main():
    evidence_parser(__doc__).parse_args()
    guards=run_path(str(HERE/'util/conditioned_guards.py'),init_globals=LIB)
    guards['check_pair']()
    trap=guards['least_two_exit'](14,24,23)
    require(trap==json.loads((HERE/'assets/low_exit.json').read_text()), 'complete retained rank trap')
    shared={'numerator':numerator,'require':require}
    run_path(str(HERE/'util/resonant_census.py'),init_globals=shared)['main']()
    verify_counterexamples()
    verify_counting()
    LIB['native_controls']()
    return LIB['CHECK'].finish()


if __name__=='__main__':
    raise SystemExit(main())
