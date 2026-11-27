"""Exact finite evidence for L5254-L5260 and fractional source mergers.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py

The full check uses Python integers and rational arithmetic, the shared
Checker, and only local implementation modules and assets/cases.json.
It checks the finite shadows through 648 and all twelve excess thresholds;
two literal contracting progressions; the four specified complementary
sources; complete rank-bounded incoming depths one and two at two large
trunk endpoints and ten later meetings; all direct heads along the two
compressed trunks, with an analytic tail cutoff; the shifted-reserve
shadow identities; exact recursion/fuel counterexamples; the large
guarded crossing recipe; and the native control cycles. Small exhaustive
sets check the modular incoming selector. Expected runtime is a few minutes.

Every dependent generated input is freshly rebuilt in this invocation.
Disposable JSON and transcripts stay in ignored output/. Cached success
is never a premise. Universal assertions require the written proofs;
this finite evidence does not prove source coverage or the conjecture.
There is no reduced mode and no network or private-workspace dependency.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import time

from tools import evidence_parser
from util import (calibration, incoming, trunk_branch, parents, trunk_selector,
                  later_meetings, complement, shifted_reserve, exit_recursion,
                  recursive_fuel, crossing, fixed_meetings)
from util.common import OUTPUT, checker, record_check as check


def read(name):
    return json.loads((OUTPUT/(name+'.json')).read_text())


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    cases=json.loads((Path(__file__).parent/'assets/cases.json').read_text())
    modules=(calibration,incoming,trunk_branch,parents,trunk_selector,
             later_meetings,complement,shifted_reserve,exit_recursion,
             recursive_fuel,crossing,fixed_meetings)
    for module in modules:
        name=module.__name__.split('.')[-1]
        began=time.monotonic()
        print('Checking',name,flush=True)
        with (OUTPUT/(name+'.txt')).open('w') as transcript, redirect_stdout(transcript):
            module.main()
        print('Completed',name,'in',round(time.monotonic()-began,2),'seconds',flush=True)

    table=read('calibration')['bounded_excess_thresholds']
    check([[x['excess'],x['shadow_bound'],x['max_odds_to_one'],x['d_threshold']]
           for x in table]==cases['bounded_excess'],'complete bounded-excess table')
    p=read('parents')
    check([[x['l'],x['d']] for x in p['hard']]==cases['hard_sources'],'both fixed large roots')
    check(all(x['one_Q_parent'] is None and not x['two_Q_parents'] for x in p['hard']),
          'complete fixed-root exclusions')
    trunks=read('trunk_selector')['hard']
    check([[x['ell'],x['d']] for x in trunks]==cases['hard_sources'],'both full trunks')
    check(all(not row['reducing_parent_legs'] for x in trunks for row in x['explicit_trunk_indices']),
          'all finite-prefix trunk heads fail')
    check(all(not x['original_reducing_parent_legs'] for x in trunks),'original direct heads fail')
    check([x['n'] for x in read('complement')['examples']]==cases['complement_sources'],
          'fixed original complementary inputs')
    rec=read('exit_recursion')
    check([x['n'] for x in rec['fixed_complement_sources']]==cases['complement_sources'],
          'same originals followed through first unforced meeting')
    check(rec['stationary_length_witness']['n']==cases['stationary_source'],'fixed-r witness pin')
    fuel=read('recursive_fuel')
    check(fuel['switch']['n']==cases['switch_source'],'switch witness pin')
    check([fuel['same_r']['fuel_before'],fuel['same_r']['fuel_after']]==[12,1],
          'exact self-repeat fuel')
    check([fuel['switch']['fuel_before'],fuel['switch']['fuel_after']]==[11,60],
          'exact recharge counterexample')
    c=read('crossing')['construction']
    expected=cases['crossing']
    check([c['parameters'][x] for x in ('ell','d','r','e')]==[expected[x] for x in ('ell','d','r','e')],
          'crossing original parameters')
    check(c['parameters']['head_padding']==expected['a'] and c['S']==expected['S'],
          'crossing exact word parameters')
    check(c['cochain_norm_upper']==expected['quotient_cost'] and
          c['rank_ratio_upper_power_of_two']==-expected['rank_ratio_power'],
          'crossing cost and payment witness')
    fixed=read('fixed_meetings')['cases']
    check(len(fixed)==10,'five fixed originals and both meetings')
    check([x['n'] for x in fixed[::2]]==cases['complement_sources']+[cases['stationary_source']],
          'complete meeting input domain')
    check(all(x['strict_descent']['depth'] is None for x in fixed),
          'complete one/two-head exclusion at all ten meetings')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
