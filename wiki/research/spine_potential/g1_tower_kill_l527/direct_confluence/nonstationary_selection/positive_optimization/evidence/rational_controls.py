# evidence: entry
"""Check literal rational-source controls for complete positive images.

Exact inputs: T_1 seed27 and T_7 seed2889, at (n,N)=(8,12),(16,24),
(25,40); every raw-tail level and evaluated heads L=max(N,t) for
t=40,64,96,128. Also check 12000 primitive prefix identities, 6400
quotient/state identities, and 32 coefficient denominators for each of
the rational seeds28,4/3,6/5,34/7. Literal sources are reconstructed,
including an independent 256-bit comparison with the rational seed.
Arithmetic: integers, Fraction and python-flint, using the full contact
helpers declared by this evidence owner. Expected runtime: a few seconds.
These finite checks prove no cofinal H1 estimate or infinite limit.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/rational_controls.py
"""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE / 'util'))
from tools import Checker, evidence_parser
import rational_source_controls as R


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    result = {}
    try:
        result['primitive_prefixes'] = R.test_primitive_oddparts()
        result['quotient_states'] = R.test_quotient_states()
        result['denominators'] = R.test_denominators()
        checker.check('primitive prefix prices, literal state boundaries and exact quotient denominators',
                      result['primitive_prefixes'] == 12000 and result['quotient_states'] == 6400
                      and len(result['denominators']) == 4)
        controls = [R.test_images(1, 27), R.test_images(7, 2889)]
        result['images'] = controls
        for control, expected in zip(controls, ([4, 4, 4], [6, 11, 11])):
            raw = [x for x in control['cases'] if x['kind'] == 'raw']
            high = [x for x in control['cases'] if x['kind'] == 'residual' and x['t'] >= 64]
            R.require([x['best']['guaranteed'] for x in raw] == expected,
                      'complete raw endpoint optima match the stated finite values')
            R.require(len(high) == 9 and all(x['guaranteed'] == expected[-1] for x in high),
                      'complete high-head certificates match the stated finite values')
        raw_levels = sum(x['levels'] for c in controls for x in c['cases'] if x['kind'] == 'raw')
        residual_cases = sum(x['kind'] == 'residual' for c in controls for x in c['cases'])
        checker.check('complete rational image minima, original lifts, all tail coordinates and content',
                      raw_levels == 76 and residual_cases == 24)
    except Exception as exc:
        checker.check('declared rational-control domain', False, str(exc))
        return checker.finish()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'rational_controls.json').write_text(json.dumps(result, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
