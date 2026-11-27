"""Exact complete-class, transport, and affine-Hankel evidence.

Default: full grade extensions; moving-grade transport; seven single-row and
two block order restrictions; thirty narrow-window primal minima; three
formal truncation families; four full formal contact minima; complete
image-kernel cutoffs; twenty-five balanced determinants and twenty-four
shallow-interval determinants, including full contents and contact lifts.
--quick runs only the three analytic-constructor finite tests and reports
that reduced coverage. Arithmetic is exact integer/rational python-flint or
Fraction. Bounded enumeration refuses without certification. Dependencies:
repository tools and the neighboring direct_confluence evidence helpers;
the ordinary source is its retained assets/block_phases.json source_realizer.
Fresh generated files are disposable output, never cached success inputs.
The finite checks do not prove the asymptotic theorems or the arbitrary-H1
estimate. Expected full runtime: a few minutes on a development machine.
Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/evidence/main.py
"""
from pathlib import Path
import subprocess
import sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent

def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    modules=['formal_truncations','affine_hankel','shallow_hankel']
    if not args.quick:
        modules=['grade_extensions','moving_grade','order_restriction',
                 'block_restriction','narrow_windows','formal_contacts',
                 'image_kernel']+modules
    else:
        print('REDUCED COVERAGE: analytic constructors only; all full-lattice legs omitted.',flush=True)
    for module in modules:
        print('CHECK',module,flush=True)
        result=subprocess.run([sys.executable,str(HERE/'util'/f'{module}.py')],check=False)
        if not checker.check(module,result.returncode==0):
            return checker.finish()
    checker.check('declared module coverage',len(modules)==(3 if args.quick else 10))
    sys.path.insert(0,str(HERE/'util'))
    from coverage import run
    run(checker,args.quick)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
