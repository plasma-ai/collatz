"""Check transfer payment, nonlinear lifts, and literal conductor selection.

From the repository root:
    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/main.py

Uses exact Python integers/Fraction, the repository Checker, and local assets.
Default scope includes the 2,205 binary sources through length 16; the declared
large-cancellation filter through length 28; denominators 5..1000 and minima
at most 40; complete native power certificates; and 80 finite graph boxes.
Expected runtime is a few minutes on one CPU. Run under a 4-GiB ceiling.
--quick checks retained literal witnesses, affine counterexamples, polynomial
coefficients, and the small native125 certificate; it omits the large panels.
No finite check proves universal selection, ordinary cycles or frozen support.
The unbounded theorems use the written proofs L12423-L12425. All obligations
remain active under -O; logs and generated products go only to ignored output/.
"""

import contextlib
from fractions import Fraction as F
import importlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'util'))

from storage import output_path


def witness_assets():
    from transfer_checks import affine, compose, cycle
    from polynomial_lift import coefficients
    from block_charge import baseline, verify_target
    from hard_fibers import carry, minimum_source

    data = json.loads((ROOT / 'assets/witnesses.json').read_text())
    p = data['polynomial']
    u, w = tuple(p['source_word']), tuple(p['primitive_target_word'])
    q, r = cycle(u)[0], cycle(w)[0]
    a, _, cs = coefficients(q, r, p['degree'])
    v = w * p['target_repeats']
    us, ub = affine(u)
    vs, vb = affine(v)
    checks = [
        q == min(cycle(u)) == F(47, 125),
        r == min(cycle(w)) == F(1163, 3125),
        r < q,
        a == F(p['leading_coefficient']),
        all(c.denominator == 1 for c in cs),
        vs == us ** p['degree'],
        vb == (1 - vs) * r,
        ub == (1 - us) * q,
    ]
    if not all(checks):
        raise RuntimeError('Retained polynomial witness failed')
    p = data['signed_prefix']
    s = minimum_source(tuple(p['source']['word']))
    v = tuple(p['target']['word'])
    result = verify_target(s, v)
    b = baseline(tuple(s['word']), p['k'])
    sb = sv = 0
    losses = []
    for x, y in zip(b, v):
        sb += x
        sv += y
        losses.append(sb - sv)
    H = tuple(F(x) for x in p['target']['affine'])
    if losses != p['losses'] or result['Y'] != 9403 or carry(v) != 861267785:
        raise RuntimeError('Retained signed-prefix witness failed')
    if compose(affine(v), H) != compose(H, affine(tuple(s['word']))):
        raise RuntimeError('Retained full affine identity failed')


def run_module(name, args):
    saved = sys.argv
    sys.argv = [name] + [str(x) for x in args]
    try:
        importlib.import_module(name).main()
    finally:
        sys.argv = saved


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases = [
        ('transfer_checks', []),
        ('polynomial_lift', []),
        ('power_census', [125, 47]),
    ]
    if args.quick:
        print(
            'Reduced scope: literal witnesses, coefficient checks, affine failures and native125 only.'
        )
    else:
        cases += [
            ('power_census', [3125]),
            ('power_census', [15625]),
            ('power_census', [78125, 561875]),
            ('power_census', [390625, 2809375]),
            ('native_controls', []),
            ('binary_conductor', [16]),
            ('two_run_repair', []),
            ('hard_fibers', [28, 1000000, 1000]),
            ('small_denominators', [1000, 40]),
            ('block_charge', []),
            ('bounded_drop', []),
            ('signed_drop', []),
            ('verify_selection', []),
            ('global_panel', []),
        ]
    for i, (name, argv) in enumerate(cases):
        print('checking', name, *argv, flush=True)
        log = io.StringIO()
        try:
            with contextlib.redirect_stdout(log):
                run_module(name, argv)
        except Exception as error:
            checker.check(name + str(argv), False, str(error))
            break
        else:
            checker.check(name + str(argv), True)
        finally:
            output_path(f'{i:02d}_{name}.txt').write_text(log.getvalue())
    try:
        witness_assets()
    except Exception as error:
        checker.check('retained exact witnesses', False, str(error))
    else:
        checker.check('retained exact witnesses', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
