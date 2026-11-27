# ruff: noqa: E402
"""Rebuild exact finite controls for L10290-L10304 and signed transport.

Run from the repository root. Uses tools, SymPy and NumPy. The source-4 sign check uses a stated
binary64 arithmetic model and explicit quadrature error bounds. Default coverage includes exact
native resets, complementary rows, full endpoint kernels, integer block
guards, completed original-source pd cuts, and rational Fourier refits.
No cached output is read. Infinite identities and limits are proved in prose;
no finite run supplies the unresolved original H2 or GE_bin estimate.
--quick keeps all exact checks and reduces only exploratory spatial samples.
"""
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE / 'util'))
import exact_checks


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--exploratory',action='store_true')
    parser.add_argument('--outdir',type=Path,default=HERE / 'output')
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        records['exact'] = exact_checks.collect(checker)
        import joint_lift
        import joint_schur
        import joint_repairs
        import joint_arithmetic
        import head_cancellation
        import source_coordinate
        import small_windows
        import symbolic_limits
        import residue_curvature
        for name, module in (
            ('joint lift', joint_lift), ('joint Schur', joint_schur),
            ('joint repairs', joint_repairs), ('joint arithmetic', joint_arithmetic),
            ('head cancellation enclosure', head_cancellation),
            ('source-coordinate Schur', source_coordinate),
            ('guarded small windows', small_windows),
            ('symbolic and source-height limits', symbolic_limits),
            ('residue Schur and radial curvature', residue_curvature),
        ):
            records[name] = module.collect()
            checker.check(name + ': all explicit guards completed', True)
        if args.exploratory:
            import numerical
            records['exploratory'] = numerical.collect(checker,args.quick)
    except Exception as exc:
        checker.check('all evidence guards completed',False,repr(exc))
    args.outdir.mkdir(parents=True,exist_ok=True)
    (args.outdir / 'results.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
