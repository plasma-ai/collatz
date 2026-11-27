"""Exact source-exchange evidence, including finite searches.

Run from the repository root. Default runs the complete finite bank searches;
--quick checks all witnesses and algebraic probes without the complete searches.
No stored success output is read. No finite check proves the H2 supplier.
"""
from pathlib import Path
import json
import sys
import time

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import arithmetic_checks as a
import witness_checks as w
import finite_prime
import positive_h2
import expiry_tree


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    report={}
    started=time.monotonic()
    def run(name,fn):
        try:
            report[name]=fn()
        except Exception as exc:
            checker.check(name,False,str(exc))
        else:
            checker.check(name,True)
    run('primitive_original_paths',a.replay_paths)
    run('source_support_paths',lambda:[w.replay(tag) for tag in w.TAGS])
    run('positive_h2_family',lambda:[positive_h2.screen(k) for k in range(1,7)])
    run('fixed_prime_orientations',finite_prime.screen)
    run('finite_branching_bounds',lambda:[expiry_tree.screen(tag) for tag in
        ('source_support_fresh','gap_support_fresh','pigeonhole_joint')])
    run('repetition_rows',lambda:[a.repetitions(a.N,149),a.repetitions(2**100-5,100)])
    run('periodic_centers',lambda:a.center_tests(a.N,148))
    run('positive_gap_rows',lambda:a.gap_anchors(a.N,148))
    run('positive_gap_repair',a.gap_repair_witness)
    run('addresses',a.address_checks)
    run('finite_tails',lambda:[a.finite_tail(a.N,149),a.finite_tail(2**100-5,100)])
    if not args.quick:
        import support_bank as bank
        import gap_scale_checks
        import initial_activation
        def banks():
            counts=bank.regenerated_counts(bank.CUTS,bank.history(bank.N0,149))
            a.need(counts==[27194,26522,27183,28177,28067,28549,29970],'complete bank sizes')
            return counts
        def gaps():
            result=gap_scale_checks.main()
            a.need((result['candidates'],result['transport'])==(212,199),'fixed gap source domain')
            a.need((result['joint_initial_bank'],result['joint_raw'],result['joint_transport'])==(71,15857,15177),'joint gap domain')
            a.need(not result['divisor_cores'] and not result['joint_first'] and
                   not result['arbitrary_products_of_new_gap_divisors'],'new-gap restriction fails in this finite box')
            a.need(result['cumulative_support_first_count']==208 and result['cumulative_support_two_exchange_witness'],
                   'cumulative-source repair exists')
            return result
        def activate():
            result=initial_activation.run()
            a.need([r['distinct_paid_outputs'] for r in result]==[180,1487,11852],'complete activation domain')
            a.need(not any(r['uses_original_numerator'] for r in result),'no activation within this finite three-edge domain')
            return result
        run('complete_ratio_banks',banks)
        run('gap_support_search',gaps)
        run('initial_factor_activation',activate)
    report['seconds']=time.monotonic()-started
    out=HERE/'output'; out.mkdir(exist_ok=True)
    (out/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f"Elapsed: {report['seconds']:.1f} seconds")
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
