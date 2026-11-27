"""Replay exact finite-source witnesses and bounded diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/finite_horizon/evidence/main.py

Checks: the 81809 first-exit counterexample; complete B_12 radical intervals
for the flat fraction; finite polynomial boundaries; endpoint-floor and
carry inequalities on the retained panel; exact exponent constants; and
complete plus-map diagnostics on B_4 and B_8 through B_12. Native controls
and moving all-odd sources retain their stated finite/truncated scope.
All integer paths and power enclosures are exact. Fractional-power band
sums are floating diagnostics and prove no uniform estimate. The standard
library and tools are the only dependencies. Runtime is a few seconds,
single threaded, well below 1 GiB. Output is disposable under output/.
The default and --quick execute the same small declared domain.
"""
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__).parse_args()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    checker=Checker()
    try:
        flags=['-O'] if sys.flags.optimize else []
        for name in ('markov_panel','exact'):
            with (output/(name+'.out')).open('w') as stream:
                subprocess.run([sys.executable,*flags,str(HERE/'util'/(name+'.py'))],
                               stdout=stream,stderr=subprocess.STDOUT,check=True)
        exact=json.loads((output/'exact.json').read_text())
        witness=exact['killed_pairing_counterexample']
        checker.check('exact first exit and rebound with both window clocks',
            witness==dict(z=81809,R=8191,R2=1062881,first_t=16,first_o=8,
                          second_t=12,second_o=12))
        fraction=exact['flat_fraction']
        checker.check('complete B12 certified flat fraction',
            fraction['H']==12 and
            Fraction('0.2288380')<Fraction(fraction['lower'])
            <=Fraction(fraction['upper'])<Fraction('0.2288381') and
            Fraction(fraction['lower'])>Fraction(764,5445))
        checker.check('retained endpoint, carry and two-window panel coverage',
            (exact['endpoint_floor_checks'],exact['carry_checks'],exact['two_window_checks'])
            ==(1875,61,15))
        checker.check('finite-horizon and initial-defect exponent separation',
            exact['new_supplier_beta_below']=='7/8' and
            exact['first_two_window_exponent']=='55/64' and
            all(Fraction(row['carry_log_upper'])<Fraction(1,12)
                for row in exact['horizon_constants'] if row['H']>=4096))
        panel=json.loads((output/'markov_panel.json').read_text())
        checker.check('finite boundary coefficient domains',panel['identity_checks']==80)
        bands={row['H']:row for row in panel['bands']}
        checker.check('declared complete plus-map bands and finite first test',
            set(bands)=={4,8,9,10,11,12} and
            all(row['capped']==0 for row in bands.values()) and
            all(bands[h]['Qlambda_N_W']==0 for h in range(8,13)))
        roots={row['z']:row for row in panel['panel']}
        checker.check('complete retained spike heads and first-exit charge',
            [roots[z]['gamma'] for z in (13,20,27,31,63728127)]==[1,1,10,9,14]
            and roots[81809]['gamma']==1 and roots[81809]['exit']>0
            and roots[81809]['lambda_killed']==0)
        checker.check('all-odd family uses actual complete heads',
            [row['z'] for row in panel['all_odd']]==
            [2**(h+1)-1 for h in (4,8,12,20,40,80,160)]
            and all(not row['capped'] for row in panel['all_odd'])
            and panel['all_odd'][1]['S']==0)
        minus,five=panel['controls_bands']
        checker.check('native control boundaries explicitly retained',
            (minus['a'],minus['b'],minus['capped'])==(3,-1,0)
            and (five['a'],five['b'],five['capped'],five['Q_known_horizon'])==(5,1,132,6)
            and five['Qlambda_N_W'] is None)
    except Exception as exc:
        checker.check('complete declared evidence replay',False,f'{type(exc).__name__}: {exc}')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
