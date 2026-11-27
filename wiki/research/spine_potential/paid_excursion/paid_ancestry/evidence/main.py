"""Exact source-paid ancestry, transport, and GE finite evidence.

Run with uv run --no-sync python -O and this path from the repository root.
Full and --quick have identical coverage. All decisions use integers or
Fractions. The 32-odd per-edge inverse searches visit about three million
states; the -1 shadow check uses odd budget 56. Expected runtime is minutes
under 1 GiB. No interval of positive endpoints is enumerated. No finite
check proves a uniform source bound, GE avoidance, or L529.
"""
import contextlib
import importlib
import importlib.util
import io
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from locations import OUT, PAID


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    check = Checker()
    with (OUT / 'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        rep = importlib.import_module('repetition_audit')
        rows = rep.main()
        check.check('eleven exact optima and all named chains retain source-paid certificates',
                    len([r for r in rows if 'H' in r]) == 11
                    and all(F(r['price_over_combined']) <= 1 for r in rows))
        importlib.import_module('overlap_control')
        stress = json.loads((OUT / 'overlap_control.json').read_text())
        check.check('one unchanged ordinary original defeats the two paid terms alone at C=1',
                    len({r['m'] for r in stress}) == 1
                    and F(stress[-2]['price_over_combined']) > 217
                    and F(stress[-1]['price_over_combined']) > 8 * 10**13)

        importlib.import_module('ge_normalization')
        importlib.import_module('ge_overlap')
        normal = json.loads((OUT / 'ge_normalization.json').read_text())
        ge = json.loads((OUT / 'ge_overlap.json').read_text())
        check.check('GE dictionary, boundary, extra-carry controls, and complexity first tests',
                    normal['v_residues'] == {'8': 88, '9': 19}
                    and [r['v0'] for r in normal['extra_carry_controls']] == [29, 78]
                    and ge[-1]['p6'] == 64 and ge[-1]['N'] == 69)

        primitives = importlib.import_module('branch_gadgets').primitives
        decode = importlib.import_module('ab_intersection').decode
        library = primitives(14)
        four = [w for w, p, q, b, o, r in library if decode(r, o) is not None]
        check.check('complete short primitive catalogue and four compatible words',
                    len(library) == 14764
                    and set(four) == {'1', '110', '111100', '111110010'})
        symbolic = importlib.import_module('ab_primitive_search').search(32)
        check.check('complete bounded symbolic repair includes genuinely longer primitive words',
                    symbolic['nodes'] == 1053269 and len(symbolic['compatible']) == 1290)
        (OUT / 'ab_primitive_search_32.json').write_text(json.dumps(symbolic, indent=2) + '\n')
        importlib.import_module('gadget_summary')
        gadget = json.loads((OUT / 'gadget_summary.json').read_text())['first_new'][0]
        check.check('explicit long gadget has its actual positive source and both native paths',
                    gadget['source'] == 1379671151 and gadget['endpoint'] == 181449523271
                    and gadget['parent'] == 176597907547 and gadget['o'] == 24)
        importlib.import_module('restricted_ancestry').main()
        bounded = json.loads((OUT / 'restricted_ancestry_32.json').read_text())
        check.check('complete per-edge bounded closures, distinct from full ancestry',
                    [r['ancestor_count'] for r in bounded['closures']] == [181, 356]
                    and [r['inverse_search_nodes'] for r in bounded['closures']] == [914015, 1790688]
                    and {k: len(v) for k, v in bounded['languages'].items()} == {'paired': 18, 'GE': 3})
        importlib.import_module('transport_check').main()
        transport = json.loads((OUT / 'transport_check.json').read_text())
        check.check('actual short-gadget counterfamily and full-carry copying tests',
                    len(transport['dead_family']) == 7
                    and [r['gadget_count'] for r in transport['stress_transports']] == [38, 74]
                    and all(r['whole_prefix_copies'] == 0 and r['max_copied_prefix'] == 1
                            for r in transport['stress_transports']))
        importlib.import_module('copy_cost').main()
        copy = json.loads((OUT / 'copy_cost.json').read_text())
        check.check('complete endpoint 91 tree, source-copy controls, and long-gadget shadows',
                    copy['target_91']['A_exact'] == 6 and copy['target_91']['D_exact'] == 4
                    and copy['target_91']['max_ancestor_odd'] == 8
                    and len(copy['controls']) == 13
                    and all(r['checked_ancestor_count'] == 6 for r in copy['long_gadget_shadow']
                            if 'checked_ancestor_count' in r))
        shadow = importlib.import_module('shadow_exact').search(-1, 56)
        check.check('negative endpoint shadow through 56 odd inverses only; no infinite assertion',
                    len(shadow['live']) == 56 and shadow['nodes'] == 4655066)
        (OUT / 'shadow_exact_56.json').write_text(json.dumps(shadow, indent=2) + '\n')
        importlib.import_module('shadow_moments')
        moments = json.loads((OUT / 'shadow_moments.json').read_text())
        check.check('finite Haar word moments keep their finite cutoff', len(moments) == 8)

        # Reuse the existing path-based exact phase checks, with their package
        # context, rather than a frozen-revision or cached-success replay.
        spec = importlib.util.spec_from_file_location(
            'paid_phase_util', PAID / 'evidence/util/__init__.py',
            submodule_search_locations=[str(PAID / 'evidence/util')])
        if spec is None or spec.loader is None:
            raise RuntimeError('Existing finite-phase package is unavailable')
        package = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = package
        spec.loader.exec_module(package)
        phase = importlib.import_module('paid_phase_util.finite_phase')
        capture = io.StringIO()
        with contextlib.redirect_stdout(capture):
            phase.run()
        records = [json.loads(line) for line in capture.getvalue().splitlines()]
        check.check('original selected mu0, eleven optima, reflection, and ordered dual controls',
                    sum(r['test'] == 'paid' for r in records) == 11
                    and sum(r['test'] == 'cuts' for r in records) == 4)
        original_records = importlib.import_module('paid_phase_util.records')
        states, _, _ = original_records.orbit(27, 27)
        core = lambda x: (x + 1) >> original_records.v2(x + 1)
        check.check('repeated odd cores remain at the same original',
                    core(states[1]) == core(states[26]) == 21
                    and core(states[2]) == core(states[27]) == 63)
        (OUT / 'finite_phase.json').write_text(json.dumps(records, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
