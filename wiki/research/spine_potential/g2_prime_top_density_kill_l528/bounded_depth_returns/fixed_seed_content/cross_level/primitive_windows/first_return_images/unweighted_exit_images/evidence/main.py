"""Check unweighted exit images, paid lifts, exact optima and formal controls.

Eight sequential deterministic probes use Python integers and fractions.
The five discovered coefficient rows are retained in assets/; discovery is
not replayed. Finite checks do not prove the universal image arguments or
supply a divergent integer orbit. See the owning evidence page for scope.
"""
import ast
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
NAMES = ('finite_optima', 'ecce_images', 'formal_controls', 'first_return',
         'second_zero', 'long_delay', 'delayed_image', 'terminal_phase')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for driver in sorted((HERE / 'util').glob('*.py')):
        check.check(driver.stem + '_explicit_guards', not any(
            isinstance(node, ast.Assert) for node in ast.walk(ast.parse(driver.read_text()))))
    reports = {}
    for name in NAMES:
        result = subprocess.run(
            [sys.executable, *(['-O'] if sys.flags.optimize else []),
             str(HERE / 'util' / (name + '.py')), str(output / (name + '.json'))],
            cwd=ROOT, capture_output=True, text=True, check=False)
        (output / (name + '.stdout')).write_text(result.stdout)
        (output / (name + '.stderr')).write_text(result.stderr)
        check.check(name + '_arithmetic', result.returncode == 0, result.stderr[-4000:])
        if result.returncode:
            return check.finish()
        try:
            reports[name] = json.loads((output / (name + '.json')).read_text())
        except (OSError, ValueError) as exc:
            check.check(name + '_report', False, repr(exc))
            return check.finish()
    f = reports['finite_optima']
    g = reports['formal_controls']
    e = reports['ecce_images']
    a = reports['first_return']
    d = reports['second_zero']
    l = reports['long_delay']
    u = reports['delayed_image']
    t = reports['terminal_phase']
    coverage = {
        'prefix_identities': (f['X1_checks'], f['X2_checks']) == (2563, 10260),
        'fixed_precision_witnesses': len(f['search_rows']) == 5 and all(
            x['efficiency_at_exact_precision'] == '1' for x in f['search_rows']),
        'explicit_ecce_family': len(f['explicit_rows']) == 36,
        'ecce_full_pullbacks': e['pullback_checks'] == 2142,
        'ecce_paid_directions': len(e['primitive_direction_lifts']) == 9,
        'exact_phase_cover': g['coverage_qmax'] == 10 and g['parameter_checks'] == 139,
        'formal_minima_tape': (g['tape_length'], len(g['blocks']), len(g['finite_minima']),
                              len(g['shallow_pd_anchors'])) == (2984, 40, 40, 40),
        'finite_ordinary_realizer': g['ordinary_prefix_length'] == 180
                                    and g['ordinary_seed_bits'] == 181,
        'first_return_coverage': a['counts'] == dict(general_identity=12360,
            pullback=5660, scalar_lift=5660, long_delay=87, short_image=2500, price_floor=12360),
        'second_zero_coverage': d['counts'] == dict(boundary_price=300,
            delay_pullback=861, double_zero_parameter=35000),
        'long_delay_coverage': l['counts'] == dict(ladder=126, source_lift=56, control_identity=829),
        'formal_circuit_witness': l['formal_circuit_repair']['coefficients'] == [0,1392,-1624,240,7]
                                and l['formal_circuit_repair']['Q'] == '2048/175',
        'arbitrary_exit_coverage': (u['image_checks'], u['scalar_lifts']) == (693,154),
        'terminal_phase_coverage': (t['balanced_pairs'],t['lifts'],len(t['exit_family'])) == (6771,5144,9),
        'terminal_reference': t['reference_control']['primitive_x'] == [1215,-37]
                              and t['reference_control']['Qx'] == '8192/313',
        'phase_sources': [x['n'] for x in t['exit_family']] == [13,269,909,17293,656269,11,17,4591,6811],
    }
    for name, okay in coverage.items():
        check.check(name, okay)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
