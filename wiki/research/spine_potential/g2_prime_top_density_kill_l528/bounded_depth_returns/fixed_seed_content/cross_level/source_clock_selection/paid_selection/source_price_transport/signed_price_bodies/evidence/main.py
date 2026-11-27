"""Exact evidence for L10268--L10271 and the signed-price-body sketch.

Checks 34,027 normalization identities, 44,460 feasible target rows,
23,805 least-scalar targets, 888 complete integer images, 13,320 full-return
targets, four endpoint envelopes, finite local boxes, and six whole-future
full-pd/floor witnesses. All arithmetic is exact (Python integers/Fraction
and python-flint HNF). Exhaustive rational LP searches concern only the
listed finite windows. No DIV or cofinal supplier is inferred from a scan.
Full run only; no network, no optional inputs. Expected runtime: minutes.
Retained rows in assets/rows.json are reconstructed, never trusted as PASS.
"""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE / 'util'))
from tools import Checker, evidence_parser
import interfaces
import banks

JOBS = (
    ('normalization', interfaces.formula_tests),
    ('odd_targets', interfaces.general_odd_target_supply),
    ('early_targets', interfaces.early_three_column_supply),
    ('geometry', interfaces.selected_geometry),
    ('core_renewal', interfaces.core_and_renewal_tests),
    ('native_embedding', interfaces.native_embedding_control),
    ('tail', interfaces.tail_tests),
    ('least_scalar', banks.least_scalar_tests),
    ('signed_body', banks.signed_body_tests),
    ('embeddings', banks.embeddings_and_floor),
    ('full_return', banks.full_return_tests),
    ('fullpd_maximal_conductor', banks.fullpd_maximal_conductor),
    ('priced_transition', banks.priced_conductor_transition),
    ('conductor_amortization', banks.conductor_amortization),
    ('product_thresholds', banks.product_threshold_comparison),
)

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    for name, fun in JOBS:
        try:
            results[name] = fun()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(name, True)
    retained = json.loads((HERE / 'assets/rows.json').read_text())
    reconstructed = {
        'envelopes': [dict(z=x['z'], T=x['T'], U=x['U'], **x['endpoint_repair']) for x in results['geometry']],
        'local_embeddings': results['embeddings'],
        'maximal_conductor': results['fullpd_maximal_conductor'],
        'conductor_prices': results['conductor_amortization'],
    }
    reconstructed = json.loads(json.dumps(reconstructed, default=str))
    checker.check('reconstruct every retained exact witness', reconstructed == retained)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2, default=str) + '\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
