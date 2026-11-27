"""Exact author evidence for three ordinary-original bank reductions.

Default runs every group: the unbounded short-tail proof's finite diagnostics;
the complete nonpower-word certificate and binary/ternary delay intersections;
and the later-cut factorization's literal panels, full constant fibers, complete
fixed-E price banks, paid calibration and native controls. Inputs are fixed
formulas and words reconstructed by the code, with no cached success consumed.
Arithmetic is Python integers and rational-affine identities; the giant actual
source is never expanded. Full runtime is about one minute on a comparable host
and resident memory below 2 GiB. Disposable JSON is written only to output/.
These checks support the written reductions, not independent review or Collatz.
"""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
from tools import Checker,evidence_parser

def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--group',choices=('short','nonpower','late','all'),default='all')
    args=parser.parse_args()
    (Path(__file__).resolve().parent/'output').mkdir(parents=True,exist_ok=True)
    checker=Checker()
    from util import short_bank,nonpower,late,priced_exits,calibration
    groups={'short':[short_bank],'nonpower':[nonpower],'late':[late,priced_exits,calibration]}
    for name,modules in groups.items():
        if args.group not in (name,'all'):continue
        for module in modules:
            try:
                module.main()
                checker.check(name+': '+module.__name__+' exact mathematical obligations',True)
            except Exception as error:
                checker.check(name+': '+module.__name__+' exact mathematical obligations',False,
                              type(error).__name__+': '+str(error))
    return checker.finish()

if __name__=='__main__':sys.exit(main())
