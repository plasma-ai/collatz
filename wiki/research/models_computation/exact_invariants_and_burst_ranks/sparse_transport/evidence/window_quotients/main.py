"""Exact finite evidence for past residues, deflation and quotient selection.

Checks: complete replay of the same four positive original sources; past
and carry detection; eight exact finite cylinder minima (lengths through
24, brute comparisons through 12); prescribed-residue lattices and reverse
carries; 20 saturated deflation identities; 32 exact quotient closest-vector
and full integer lift certificates; polynomial-bound relation witnesses
and the explicit source-dependent-zero control. All integers and rational
squared distances are exact. No asymptotic selector estimate is asserted.

Inputs: adjacent assets/published_values.json and the existing sibling
windows/assets source certificates, plus the sibling arithmetic decoder.
Dependencies: repository tools.Checker, python-flint and the declared
repository environment. Both modes run the whole finite domain.
Expected runtime: a few minutes, depending on the host.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/main.py
"""
from pathlib import Path
import importlib
import json
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))


def main():
    evidence_parser(__doc__).parse_args()
    ar = importlib.import_module('window_arithmetic')
    ar.ROOT.mkdir(exist_ok=True)
    published = json.loads((HERE / 'assets/published_values.json').read_text())
    native = ar.native_tests()
    cylinders = ar.cylinder_tests()
    ar.controls()
    ar.need(len(native) == 4, 'all four complete original sources')
    ar.need([x['minimum_bits'] for x in cylinders] == published['cylinder_minimum_bits'],
            'quoted finite cylinder minima')
    ar.need(all(x['count_including_zero'] == 1 for x in cylinders),
            'only zero in the stated square-root intervals')
    for name in ('past_cosets', 'reverse_carries', 'deflation',
                 'quotient_selection', 'primitive_relations'):
        importlib.import_module(name).main()
    quotient = json.loads((ar.ROOT / 'quotient_selection.json').read_text())
    actual = {(x['code'], row['w'], row['t']): row
              for x in quotient['native'] for row in x['tests']}
    ar.need(len(actual) == len(published['quotient_cases']) == 24,
            'all stated native quotient cases')
    for expected in published['quotient_cases']:
        row = actual[expected['code'], expected['w'], expected['t']]
        ar.need(all(row[k] == v for k,v in expected.items() if k != 'code'),
                'quoted exact quotient bounds')
    primitive = importlib.import_module('primitive_relations')
    y = 1
    digits = []
    values = [ar.M*y+ar.c0]
    for _ in range(64):
        e = -(ar.A*y+ar.c0)*pow(ar.d,-1,ar.B) % ar.B
        y = (ar.A*y+ar.c0+ar.d*e)//ar.B
        digits.append(e)
        values.append(ar.M*y+ar.c0)
    control = published['control']
    checked = primitive.deflate(digits, values, control['t'], control['w'],
                                control['coefficients'])
    ar.need(checked['Z'] == '0' and checked['H'] == '4'
            and checked['zero_line']['Vt'] == control['Vt']
            and checked['steps'] == 0, 'explicit primitive image on actual zero line')
    print('Scope: exact finite constructions and controls; L8078 and full positive exits remain open.')
    return ar.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
