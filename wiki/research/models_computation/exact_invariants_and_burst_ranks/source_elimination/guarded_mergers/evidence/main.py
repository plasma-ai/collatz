"""Exact author evidence for guarded original-price mergers and return tests.

Default: every group (merger, returns, numerical, powers). Each group freshly
reconstructs its declared inputs, checks the native words and exact integer
identities, and fails explicitly under normal or optimized Python. Arithmetic
uses only Python integers and the repository tools package. The merger group
also compares its fresh words and constants with the retained witness in
assets/merger_words.json; no cached success or output file is an input.

The finite checks support the reductions proved on the linked claim pages.
They are not independent review or universal Collatz coverage. Expected full
runtime is under ten seconds and memory below 1 GiB on a comparable host.
Disposable JSON goes only to output/ beside this entry point.
"""
import sys
sys.dont_write_bytecode = True
from tools import Checker, evidence_parser


def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--group',choices=('merger','returns','numerical','powers','all'),default='all')
    args=parser.parse_args()
    checker=Checker()
    from util import paired_merger, adjacent_return, numerical_closure, power_guard
    groups={'merger':paired_merger,'returns':adjacent_return,'numerical':numerical_closure,'powers':power_guard}
    for name,module in groups.items():
        if args.group not in (name,'all'):
            continue
        try:
            module.main()
            checker.check(name+' exact reconstruction and mathematical obligations',True)
        except Exception as error:
            checker.check(name+' exact reconstruction and mathematical obligations',False,
                          type(error).__name__+': '+str(error))
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
