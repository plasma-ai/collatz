"""Exact finite signed-edit evidence for L8785--L8789 and source selection.

Run: uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/evidence/main.py
Default and --quick run the same eight legs. Integer/Fraction arithmetic;
standard library and tools.Checker only. Normally under two minutes, 2 GiB.
Reconstruct all retained finite banks and literal witnesses, compare their
exact data, and check prefix identities, guards, controls and full-tail
certificates. The infinite results use the written proofs, not this census.
Outputs are disposable. No ordinary infinite realization of a formal tape
is inferred. All obligations also execute under python -O.
"""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
NAMES = ('pair_checks', 'variable_clock', 'zero_insertion', 'zero_bank', 'edit_guards', 'source_lock', 'guard_scope', 'height_charge')

def main():
    evidence_parser(__doc__ or '').parse_args()
    checker = Checker()
    for name in NAMES:
        try:
            spec = importlib.util.spec_from_file_location(name, HERE/'util'/f'{name}.py')
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            with contextlib.redirect_stdout(io.StringIO()):
                module.main()
            actual = json.loads((HERE/'output'/f'{name}.json').read_text())
            expected = json.loads((HERE/'assets'/f'{name}.json').read_text())
            if actual != expected:
                raise RuntimeError('reconstructed witness data differ from retained inputs')
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
