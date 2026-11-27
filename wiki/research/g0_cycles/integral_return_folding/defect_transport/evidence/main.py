"""Replay the nine exact finite defect-transport probes.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick have identical finite coverage, documented in _index.md.
All arithmetic is integral or rational; the longer sample uses a fixed seed.
Allow a few minutes and 1 GiB. Infinite statements require the written proofs.
"""

from __future__ import annotations

import io
import json
import runpy
import sys
from contextlib import redirect_stdout
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checks import CHECK, require  # noqa: E402

PROBES = (
    'defect_transport',
    'mixed_recovery',
    'integer_carry_repair',
    'carry_cycles',
    'one_defect_carry',
    'long_defect_guard',
    'guard_continuation',
    'j1_initial_states',
    'j1_bridge',
)


def main() -> int:
    """Recompute all domains; saved output is never an input."""
    evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    results = {}
    for name in PROBES:
        captured = io.StringIO()
        with redirect_stdout(captured):
            runpy.run_path(str(HERE / 'util' / f'{name}.py'), run_name='__main__')
        text = captured.getvalue()
        (output / f'{name}.txt').write_text(text)
        results[name] = json.loads(text[text.index('{'):])
        print(f'Replayed {name}.', flush=True)

    r = results['defect_transport']
    require(len(r['canonical_correction_failures']) == 8, 'all eight correction witnesses')
    require(r['finite_reset_search']['attempts'] == 36855, 'complete short L_r reset domain')
    require(r['finite_reset_search']['hits'] == 0, 'no reset in that finite domain')
    require(len(r['control_cycles']) == 4, 'all four ordinary comparison cycles')
    r = results['mixed_recovery']
    require((r['attempts'], r['hits']) == (45000, 0), 'fixed-seed longer reset domain')
    r = results['integer_carry_repair']
    require(r['edges'] == {'P': 58, 'Q': 49, 'D': 14}, 'complete carry128 dictionaries')
    r = results['carry_cycles']
    require({tuple(c) for c in r['cycles']} == {(0,), (1,), (3,)}, 'normal bounded carry cycles')
    r = results['one_defect_carry']
    require((r['D_residues'], r['D_edges_tested']) == (1287, 13069), 'complete D residues and bounded edges')
    require({(c['entry'], c['exit'], c['loss']) for c in r['closed_walks']} == {(-248, -294, 4), (-113, -134, 2), (1, 1, 0)}, 'closed carry controls')
    r = results['long_defect_guard']
    require((r['reset_attempts'], r['reset_hits']) == (122865, 8623), 'complete bounded mixed M_j resets')
    r = results['guard_continuation']
    require([(c['j'], c['K'], c['A'], c['saved']) for c in r['complete_positive_windows']] == [(2, 39, 62, 11), (3, 41, 65, 12), (4, 46, 73, 12)], 'three complete positive-conductor windows')
    r = results['j1_initial_states']
    require(r['attempts'] == 98292 and len(r['states']) == 12, 'complete fixed-state domain')
    require(all(c['hits'] == 0 for c in r['states']), 'no saving in the fixed-state domain')
    r = results['j1_bridge']
    require((r['attempts'], r['hits']) == (257985, 0), 'complete two-run bridge rectangle')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
