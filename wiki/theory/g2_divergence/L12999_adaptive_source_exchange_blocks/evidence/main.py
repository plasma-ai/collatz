"""Check three complete adaptive schedules and scoped finite comparisons.

Run from the repository root with uv run --no-sync python -O and this path.
Default: independent original-row replays, the complete recovery/continuation
comparisons and native-reset slices; a few minutes. --quick: all three witness
replays only, below a second. Standard library, tools.Checker and retained
L12992/L12996 arithmetic inputs. Outputs are ignored. No H2 supplier is proved.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
import sys
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
OUT=HERE/'output'
sys.path.insert(0,str(HERE/'util'))
from replay import replay_all,need


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    OUT.mkdir(exist_ok=True)
    try:
        result=replay_all()
        (OUT/'witness_replay.json').write_text(json.dumps(result,indent=2)+'\n')
    except Exception as exc:
        checker.check('three_complete_original_row_replays',False,str(exc))
        return checker.finish()
    checker.check('three_complete_original_row_replays',True)
    if not args.quick:
        for name in ('adaptive_continuations','reset_probe'):
            saved=sys.argv
            try:
                path=HERE/'util'/(name+'.py')
                sys.argv=[str(path)]
                with (OUT/(name+'.log')).open('w') as log,redirect_stdout(log):
                    runpy.run_path(str(path),run_name='__main__')
            except Exception as exc:
                checker.check(name,False,str(exc))
                return checker.finish()
            finally:
                sys.argv=saved
            checker.check(name,True)
        try:
            load=lambda name:json.loads((OUT/(name+'.json')).read_text())
            repair=load('repair_tests')
            need(repair['complete_recovery_bank']==42403 and repair['rational_identity_pairs']==28441,
                 'declared complete recovery and rational-identity domains')
            rows=repair['summary']
            need([r['name'] for r in rows]==['remainder_5','remainder_1','remainder_37',
                                           'remainder_15149','remainder_6469705075'],
                 'declared recovery-prefix domain')
            need(sum(r['recoveries'] for r in rows)==31,'all31 recovery occurrences')
            wanted=[(True,True,6,0),(False,True,4,0),(False,True,5,1),
                    (False,False,0,0),(False,False,0,0)]
            got=[(r['fixed_prefix'],r['adaptive_prefix'],r['adaptive_supported_recoveries'],
                  r['different_adaptive_supported_recoveries']) for r in rows]
            need(got==wanted,'fixed versus adaptive support comparison')
            cont=load('adaptive_continuations')
            keys=('raw_first_occurrences','distinct_first_outputs','complete_two_edges',
                  'globally_fresh_original_continuations','fresh_with_consuming_second',
                  'second_edge_native_resets')
            got=[tuple(r['summary'][k] for k in keys) for r in cont]
            need(got==[(38,1,304,0,0,304),(43,2,1124,203,47,1124)],
                 'earliest-history continuation scope')
            reset=load('reset_probe')
            need(reset['bank']==45305,'complete native-reset superset')
            keys=('occurrences','distinct_outputs','defect_one_occurrences','defect_one_outputs',
                  'upward_occurrences','unit_divisor_occurrences')
            got=[tuple(r['summary'][k] for k in keys) for r in reset['cases']]
            need(got==[(565,10,165,3,389,343),(390,10,84,2,207,259),(372,11,82,2,197,248)],
                 'declared complete native-reset slices')
            need(all(r['d']==1 for r in reset['cases'][1]['defect_one']),
                 'no proper-divisor defect-one reset in the declared qB slice')
            need(reset['cases'][2]['summary']['consumes_divisor_absent_from_qB']==1,
                 'unique new-divisor occurrence in the specified last slice')
        except Exception as exc:
            checker.check('declared_scope_counts',False,str(exc))
        else:
            checker.check('declared_scope_counts',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
