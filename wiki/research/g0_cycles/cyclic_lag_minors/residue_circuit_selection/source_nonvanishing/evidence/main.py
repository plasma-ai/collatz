"""Replay the declared source-nonvanishing and paid-selection checks.

Command: uv run --no-sync python followed by this path. Exact integers and
Fractions decide every obligation; display decimals are not premises.
Inputs are retained source words and neighboring corpus routines, resolved
from this file. Default and --quick have identical finite coverage.
Runtime is several minutes, with less than four GiB memory. No output file
is a retained input. The written proofs supply all universal implications.
"""
import contextlib
import io
import json
from fractions import Fraction
from pathlib import Path
import runpy
import sys
import tempfile
import time

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import nonvanishing_paths
import circuit_paths

MODULES=['local_zero_sets','prime_count','normalized_filters','pair_windows',
         'interval_covers','parity_basis']


def check_tables(checker,output):
    windows=json.loads((output/'pair_windows.json').read_text())
    root_sets=[(4,[1407,1423,1439,1455],7),(5,[1471,1503],13),
        (7,[11047,11175,11303,11431],11),(10,[92095,93119,94143,95167],13),
        (11,[147071,149119,151167],15)]
    checker.check('five finite-root input domains',len(windows)==len(root_sets))
    for row,pin in zip(windows,root_sets,strict=True):
        z=row['zero_set']
        checker.check(row['name']+' exact finite-root table',
            (z['precision'],z['nodes'],z['completed_future_precision'])==pin
            and all(v['reason']=='parity' for v in z['candidate_elimination'])
            and not row['rescued_integer_root_pairs'])
    checker.check('declared primitive pair height limits',
        all(Fraction(windows[i]['primitive_pair_best']['bound'])>bound
            for i,bound in [(0,6),(1,6),(3,74),(4,12)])
        and Fraction(windows[2]['primitive_pair_best']['bound'])<Fraction(122,1000))
    native_pairs=json.loads((output/'pair_controls.json').read_text())
    checker.check('native pair domain and norms',native_pairs==
        {'sources':31,'nonzero_native_pairs':2307,'equal_phase_pairs':0,'offset':5077565})
    primes=json.loads((output/'prime_count.json').read_text())
    checker.check('exact single and joint prime counts',
        primes['zero_counts']=={'79':6342,'45641':28} and primes['joint_zero_count']==0)
    pairs=json.loads((output/'interval_covers.json').read_text())
    expected_counts=[177,10261,9933,56976,795]
    checker.check('pair-family domains',
        [r['pair_count'] for r in pairs['stress']]==expected_counts)
    checker.check('pair covers retain their scope',
        [r['cover'] for r in pairs['stress']]==[False,False,True,False,False]
        and all(r['relevant_intervals']==0 for r in pairs['stress'] if not r['cover']))
    checker.check('fixed mixed bases have no strict joint certificate',
        [r['transport']['eligible_odd_pair_cycles'] for r in pairs['stress']]==[0,1,1,48,0]
        and all(r['transport']['joint_strict_count']==r['transport']['complete_joint_strict_count']==0
                for r in pairs['stress']))
    adapted=json.loads((output/'parity_basis.json').read_text())
    expected=[(2,0,2,42,1504537),(8,1,24,270,1555528),
        (4,2,20,279,18615),(1588,56,179444,639,4818750),
        (1,0,1,83,50347887)]
    checker.check('five parity-adapted input domains',len(adapted['stress'])==len(expected))
    for row,pin in zip(adapted['stress'],expected,strict=True):
        paths,evens,count,bits,lower=pin
        checker.check(row['name']+' declared domain',
            (row['odd_pair_paths'],row['even_fundamental_cycles'],row['tested_forms'],row['complete_Q_bits'])
            ==(paths,evens,count,bits))
        bound=Fraction(row['best_complete']['full_bound'])
        checker.check(row['name']+' exact height enclosure',
            Fraction(lower,10**6)<=bound<Fraction(lower+1,10**6))
        if row['name']!='third 306':
            checker.check(row['name']+' graph endpoint obstruction',
                row['endpoint_feasible_odd_pairs']==0 and row['complete_divisor_successes']==0)
    checker.check('only third source gains strict adapted forms',
        sum(r['graph_divisor_successes'] for r in adapted['stress'])==8
        and sum(r['complete_divisor_successes'] for r in adapted['stress'])==15)
    control=adapted['controls']
    checker.check('native and cleared adapted controls',
        (control['sources'],control['adapted_forms'],control['F_zero_but_shift_nonzero'],
         control['nonzero_native_forms'],control['complete_class_divisor_checks'])
        ==(31,3170,6,6333,6340))


def main():
    evidence_parser(__doc__).parse_args()
    nonvanishing_paths.OUTPUT.mkdir(exist_ok=True)
    output=Path(tempfile.mkdtemp(prefix='check-',dir=nonvanishing_paths.OUTPUT))
    nonvanishing_paths.OUTPUT=output
    circuit_paths.OUTPUT=output
    checker=Checker()
    complete=True
    for name in MODULES:
        print('Checking '+name+' ...',flush=True)
        started=time.monotonic()
        transcript=io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                runpy.run_path(str(HERE/'util'/f'{name}.py'),run_name='__main__')
        except Exception as error:
            checker.check(name,False,str(error))
            print(transcript.getvalue())
            complete=False
            break
        else:
            checker.check(name,True)
            (output/(name+'.txt')).write_text(transcript.getvalue())
            print('Elapsed %.2f s'%(time.monotonic()-started),flush=True)
    if complete:
        try:
            check_tables(checker,output)
        except Exception as error:
            checker.check('fresh output table checks',False,str(error))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
