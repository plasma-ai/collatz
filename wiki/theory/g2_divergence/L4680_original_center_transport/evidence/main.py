"""Exact original-center, finite-bank, and predecessor evidence.

Full checks reconstruct the six preload parameter rows and both 12806-bit
originals using the retained L4678 construction; replay all center guards,
primitive cancellations, finite banks and native controls; compare optimized
center choices with independent small enumeration; and run complete one-block
predecessor tests plus the explicitly bounded inverse beam. All obligations
use integers or Fractions. Logarithms label output only. Expected runtime is
under five minutes. No network, private inputs, Lean, or quick mode is needed.
The finite inverse beam is not an exhaustive inverse-tree test. Late center
probes are actual input words, not asserted output bursts or minimum orbits.

From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4680_original_center_transport/evidence/main.py
"""

from contextlib import redirect_stdout
from pathlib import Path
import importlib
import runpy
import sys
import traceback
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
LEGS=('transport','repairs','one_block','precision','original_height','joint_height','ancestor_paths')

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    sys.path.insert(0,str(HERE/'util'))
    # Importing transport registers the retained L4678/L4673 exact helpers.
    importlib.import_module('transport')
    for name in ('preload',)+LEGS:
        with (output/(name+'.log')).open('w') as log:
            try:
                with redirect_stdout(log):
                    if name=='preload':
                        producer=importlib.import_module('preload')
                        producer.OUTPUT=output
                        producer.main()
                    else:
                        runpy.run_path(str(HERE/'util'/(name+'.py')),run_name='__main__')
            except Exception as exc:
                traceback.print_exc(file=log)
                checker.check(name,False,str(exc))
            else:
                checker.check(name,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
