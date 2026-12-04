"""Exact checks for binary contact lifts, native Hankel trapping and saturation.

Checks: six explicit anisotropic defect lattices and sixteen multiple-defect
panels; sixteen unit-discrepancy lifts; the first-failure determinant identity
on all binary words of length twelve and one hundred fixed signed words;
five unchanged positive originals, their companions, guards and source atoms;
nineteen nonroot primitive projection lattices and one absent seed; eleven
aligned two-filter dyadic saturations and one absent seed; four burst-cycle
controls, the simple-ray identity and eight stopped-chain energies.

Inputs: assets/native_sources.json; the sibling windows original-source asset
and code definitions; sibling arithmetic/util/balanced.py and its decoder.
Arithmetic: exact integers and rational numbers through python-flint and the
declared repository environment. Approximate diagnostic logarithms are never
used to decide a check. Both modes run this complete finite domain.
Expected runtime: several minutes. Outputs under output/ are disposable.
No finite check establishes an all-width price or convergence estimate.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/main.py
"""
from contextlib import redirect_stdout
import json
from pathlib import Path
import sys
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from kernel_support import CHECKER,OUT,need

def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    import kernel_tests
    import repair_tests
    import projection_span
    import dyadic_saturation
    import residual_tests
    with (OUT/'details.txt').open('w') as details:
        with redirect_stdout(details):
            kernel_tests.main()
            repair_tests.main()
            expected=json.loads((HERE/'assets/native_sources.json').read_text())['native']
            actual=json.loads((OUT/'repair_tests.json').read_text())['native']
            need(len(actual)==len(expected)==5,'five complete unchanged native originals')
            for a,e in zip(actual,expected):
                need({k:a[k] for k in e}==e,'literal source, companion, digits, endpoints and original atom agree')
            projection_span.main()
            dyadic_saturation.main()
            residual_tests.main()
            projected=json.loads((OUT/'projection_span.json').read_text())
            saturated=json.loads((OUT/'dyadic_saturation.json').read_text())
            need(len(projected)==20 and sum('lattice_index_bits' in r for r in projected)==19,'complete projection domain including absent seed')
            need(len(saturated)==12 and sum('passes' in r for r in saturated)==11,'complete saturation domain including absent seed')
            for row in saturated:
                if 'passes' not in row:
                    continue
                need(row['remaining_odd_index']==1,'localized saturation reaches full contact kernel')
                need(row['all_source_price_margins_nonpositive'],'no finite source price is discarded')
                need(sum(s['divided_bits'] for s in row['passes'])==row['dyadic_bits_removed'],'every divided index bit is accounted for')
                need(row['number_of_passes']<=row['w']*row['common_delta_v2'],'dyadic exponent bounds saturation passes')
    print('Finite scope: exact identities, unchanged sources, complete lattices and controls. Uniform native height and full residual estimates remain open.')
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
