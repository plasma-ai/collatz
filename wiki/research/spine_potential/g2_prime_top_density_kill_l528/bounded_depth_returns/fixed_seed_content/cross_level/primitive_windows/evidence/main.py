"""Reconstruct the finite evidence for L4338--L4343 and their scoped failures.

All inputs are in the helper programs. Searches report caps explicitly; a
successful replay does not turn a capped incumbent into a certified minimum.
"""
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
NAMES = (
    'linear_exits', 'adaptive_kernels', 'controls', 'paid_completion',
    'direction_prices', 'digit_roots', 'digit_content', 'digit_delays',
    'prefix_module', 'local_delays', 'hankel_banks', 'hankel_pairs',
    'source_precondition', 'source_language', 'repeated_words',
    'forced_targets', 'height_windows', 'height_banks', 'image_interface',
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    reports = {}
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for name in NAMES:
        result = subprocess.run(
            [sys.executable, *(['-O'] if sys.flags.optimize else []),
             str(HERE / 'util' / (name + '.py'))],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        (output / (name + '.stdout')).write_text(result.stdout)
        (output / (name + '.stderr')).write_text(result.stderr)
        check.check(name, result.returncode == 0, result.stderr[-4000:])
        if result.returncode:
            return check.finish()
        try:
            data = json.loads((output / (name + '.json')).read_text())
            reports[name] = data
            check.check(name + '_fresh_report', bool(data))
        except (OSError, ValueError) as exc:
            check.check(name + '_fresh_report', False, repr(exc))
            return check.finish()
    coverage = {
        'complete_original_prefix_basis_cases': len(reports['prefix_module']['bases']) == 7,
        'full_pullback_content_cases': reports['prefix_module']['complete_content_checks'] == 1515,
        'digit_pd_anchor_cases': reports['digit_roots']['global_pd_digit_constructions'] == 352,
        'all_declared_direction_prices': len(reports['direction_prices']) == 22,
        'all_fixed_span_pair_banks': len(reports['hankel_pairs']) == 57,
        'all_forced_target_banks': len(reports['forced_targets']) == 28,
        'all_logarithmic_window_cases': sum(len(v) for v in reports['height_windows'].values()) == 2712,
        'all_mixed_source_height_banks': len(reports['height_banks']) == 12,
        'all_run_count_controls': len(reports['image_interface']['fixed_dimension_unbounded_runs']) == 6,
    }
    for name, okay in coverage.items():
        check.check(name, okay)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
