"""Check the exact preterminal splice certificates and declared finite domains.

Full command from the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/main.py
Dependencies: Python standard library and repository tools harness.
Runtime: below five seconds. Inputs: the exact words, maps and finite ranges
in util/. Arithmetic: integers and Fraction. Limit: no universal unit selector
or independent proof review is supplied. All generated files go to output/.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tools import Checker, evidence_parser
from util import terminal_linkage, local_repairs, splice, terminal_completion, signed_lattice

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker=Checker()
    (Path(__file__).parent/'output').mkdir(exist_ok=True)
    for module in (terminal_linkage,local_repairs,splice,terminal_completion,signed_lattice):
        try:
            with redirect_stdout(StringIO()):
                module.main()
        except Exception as exc:
            checker.check(module.__name__+': '+str(exc),False)
        else:
            checker.check(module.__name__,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
