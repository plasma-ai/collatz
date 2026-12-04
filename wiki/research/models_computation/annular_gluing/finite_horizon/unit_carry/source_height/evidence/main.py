"""Exact finite evidence for source-height construction and its obstructions.

From the repository root:
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/main.py

Default: all deterministic groups described in the evidence index.
Integer and Fraction arithmetic only; expect about fifteen minutes, below 2 GiB.
The held unit-carry window/period routines and its L5013 witness are public
dependencies. The new 778-letter witness is owned by L5722. No discovery search, private
files, network access, or cached success is used. Finite checks do not prove
uniform integer P16. All obligations remain active under python -O.
"""

import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

GROUPS = {
    'L5720': ['lift_test', 'test_cells'],
    'L5721': ['free_tail_tests', 'late_rational_completion', 'attack_tests'],
    'L5722': ['replay_late_witness'],
    'L5723': ['supplier_bound_test'],
    'transport': ['paired_sources', 'coupled_carry'],
    'L5724': ['critical_supports'],
    'L5725': ['integer_profiles', 'boundary_profiles'],
    'L5726': ['deep_sources'],
    'L5727': ['dual_cells'],
    'L5728': ['terminal_progressions'],
    'L5729': ['source_refinements', 'suffix_bounds'],
    'L5730': ['shell_checks'],
    'L5731': ['anchor_certificates'],
    'L5732': ['rational_anchors'],
    'L5736': ['finite_profile_checks'],
    'L5737': ['crossing_checks'],
    'L5738': ['crossing_certificates'],
    'L5740': ['horizon_transport_checks'],
    'pinning': ['pinning_checks', 'block_height_checks'],
}


ALIASES = {'L5733': 'L5729', 'L5734': 'L5729', 'L5735': 'L5729', 'L5741': 'L5736'}


def run(group=None):
    parser = evidence_parser(__doc__, quick=False)
    if group is None:
        parser.add_argument(
            '--select', choices=['all', *GROUPS, *ALIASES], default='all'
        )
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    selected = group if group is not None else args.select
    selected = ALIASES.get(selected, selected)
    names = (
        [name for names in GROUPS.values() for name in names]
        if selected == 'all'
        else GROUPS[selected]
    )
    checker = Checker()
    output = {}
    for name in names:
        try:
            result = runpy.run_path(str(HERE / 'util' / (name + '.py')))
            data = result['run_checks']() if 'run_checks' in result else result['out']
            if not isinstance(data, dict) or not data:
                raise ValueError('empty evidence group')
            output[name] = data
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, type(exc).__name__ + ': ' + str(exc))
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / (selected + '.json')).write_text(json.dumps(output, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
