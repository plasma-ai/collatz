"""Verify two affine source-weight schedules and the declared finite repairs.

Run from the repository root with uv run --no-sync python -O and this path.
Default: exact witness replay plus complete finite banks and all scoped probes,
about two minutes, using the Python standard library and the retained L12992
arithmetic helpers. --quick replays both full witnesses only; it does not
certify any absence census. Generated JSON/logs go only to ignored output/.
No finite computation proves the H2 finite-extension implication.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
import sys
import time

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
OUT=HERE/'output'
sys.path.insert(0,str(HERE/'util'))
from witness import replay, need


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    OUT.mkdir(exist_ok=True)
    started=time.monotonic()
    try:
        result=replay()
    except Exception as exc:
        checker.check('two_complete_source_weight_blocks',False,str(exc))
        return checker.finish()
    checker.check('two_complete_source_weight_blocks',True)
    (OUT/'witness_replay.json').write_text(json.dumps(result,indent=2)+'\n')
    if not args.quick:
        probes=[('fixed_blocks',()),('anchor_rows',()),('weak_price',()),
                ('common_content',()),('return_centers',()),('variable_return_blocks',()),
                ('return_core_graph',()),('affine_weights',()),('weight_price',()),
                ('supported_affine_weights',()),('variable_weight_blocks',()),
                ('variable_weight_blocks',('--full-support',)),('affine_saturation',()),
                ('variable_weight_blocks',('--full-support','--replant')),('replant_witness',())]
        for name,flags in probes:
            key=name+''.join('_'+x.removeprefix('--').replace('-','_') for x in flags)
            saved=sys.argv
            try:
                script=HERE/'util'/(name+'.py')
                sys.argv=[str(script),*flags]
                with (OUT/(key+'.log')).open('w') as log,redirect_stdout(log):
                    runpy.run_path(str(script),run_name='__main__')
            except Exception as exc:
                checker.check(key,False,str(exc))
                return checker.finish()
            finally:
                sys.argv=saved
            checker.check(key,True)
        try:
            load=lambda name:json.loads((OUT/(name+'.json')).read_text())
            fixed=load('fixed_blocks')['results']
            need(fixed['prime_at_most_cut']['full_fresh_count']==6,'six globally fresh narrow blocks')
            need(fixed['all_actual_differences']['full_fresh_count']==13,'thirteen globally fresh wide blocks')
            need(load('return_core_graph')['all_nonnative_core_arcs']==0,'observed-return graph absence')
            need(load('affine_weights')['globally_native_affine_targets']==0,'native affine weight absence')
            need(load('supported_affine_weights')['causally_supported_affine_targets']==2,'two repaired individual outputs')
            need(load('variable_weight_blocks_full_support')['complete_two_edge_blocks']==0,
                 'retained planting fails within the declared affine producer')
            repaired=load('variable_weight_blocks_replant_full_support')
            need(repaired['certified_plantings']==12 and repaired['first_certified_originals']==7,
                 'causal source-supported replanted domain')
            checked=load('replant_witness')
            need(checked['replayed_continuations']==400 and checked['fresh_originals_and_triples_continuations']==105,
                 'selected earliest-history continuation counts')
            need(checked['fixed_104_109_112_fresh_histories']==2,'fixed-cut repair reproduced')
        except Exception as exc:
            checker.check('finite_domain_and_scope_counts',False,str(exc))
        else:
            checker.check('finite_domain_and_scope_counts',True)
    print(f'Elapsed: {time.monotonic()-started:.1f} seconds')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
