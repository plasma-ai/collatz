"""Replay joint-run certificates, rank laws, controls and bounded supply tests.

Exact Python integers/Fractions, SymPy, and a C++17 compiler are required.
The full deterministic run includes 667 forcings with odd starts <=10^6
through 40 odd steps, all 1,955,670 primitive necklaces in the 36 stated
K<=14 cells, four exact relation lattices, and the explicit finite profile
families. Allow ten minutes and four GiB; outputs and the compiled helper
are disposable. Run from the repository root with:
uv run --no-sync python -O <this path>
Checks remain active under -O. No output from an earlier run is consumed.
Finite tests and author replay supply neither an ordinary-source existence
theorem nor independent verification of the written infinite-family proof.
"""
import importlib
import json
from pathlib import Path
import sys
import time
from tools import evidence_parser

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'util'))
from common import HERE
from checks import CHECKER,require


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    start=time.monotonic()
    for name,entry in [('controls','main'),('complements','run'),('joint_profiles','run'),
                       ('rank_checks','run'),('projection_profiles','main'),
                       ('projection_refits','run'),('least_sources','main')]:
        print('CHECK',name,flush=True)
        getattr(importlib.import_module(name),entry)()
    comp=json.loads((HERE/'complements.json').read_text())['witnesses'][0]
    require(comp==json.loads((ROOT/'assets'/'complement_witness.json').read_text()),
            'complete retained complementary witness matches fresh reconstruction')
    require(comp['tails']==[2,3,4] and comp['source_maximum']=='135246869',
            'displayed complementary-rank source')
    require([r['maximum'] for r in comp['targets']]==['164640149','147843989'],
            'both full-certified complementary targets increase maximum')
    joint=json.loads((HERE/'joint_profiles.json').read_text())
    require([(r['all_legal'],r['separately_legal'],r['full_safe'],r['strict'])
             for r in joint['counts'].values()]==[(681,671,8,6),(7684,7312,51,18)],
            'complete jointly legal sparse domains and certificate counts')
    require(joint['chain_counts']==dict(legal=243,full_safe=49,strict=12,
                                       only_left_safe=6,only_left_strict=2),
            'complete three-choice whole-pair profile counts')
    w=joint['witness']
    require(w==json.loads((ROOT/'assets'/'joint_witness.json').read_text()),
            'complete retained joint-factor witness matches fresh reconstruction')
    require(w['maximum']=='437515872995423' and w['outside_every_zero_union']
            and w['negative_coefficients']==13,'displayed joint-factor strict witness')
    rank=json.loads((HERE/'rank_checks.json').read_text())
    expected=[(32,7,6,2,3,1),(128,62,128,62,31,31),(128,0,128,0,0,0),
              (8,1,8,1,1,1),(64,20,1,0,1,0),(2,0,2,0,0,0),
              (4,2,1,0,1,0),(2,1,1,0,1,0),(2,1,1,0,1,0)]
    keys=('profiles','rational_strict_maximum','actual_integral','strict_nonfixed',
          'low_nonempty_profiles','low_strict_nonfixed')
    require([tuple(r['counts'][k] for k in keys) for r in rank]==expected,
            'complete rank and admission control table')
    require(rank[0]['low_witnesses'][0]['maximum']=='427253048641631',
            'source-inequality-certified K30 target')
    print('CHECK signed_lattices',flush=True)
    lattice=importlib.import_module('lattices').lattice
    rows=[lattice(k,a) for k,a in [(17,27),(19,31),(29,46),(41,65)]]
    require([r['lambda2'] for r in rows]==['18548/17','978933/31','196820965/29','8375467207106/13'],
            'four exact second successive minima')
    require(all(r['lambda1']=='1' and r['qmax']==1 and r['two_prefix_moves_excluded'] for r in rows),
            'complete bounded lattice reductions exclude two-prefix relations')
    (HERE/'lattices.json').write_text(json.dumps(rows,indent=2)+'\n')
    print('Elapsed seconds:',round(time.monotonic()-start,1),flush=True)
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
