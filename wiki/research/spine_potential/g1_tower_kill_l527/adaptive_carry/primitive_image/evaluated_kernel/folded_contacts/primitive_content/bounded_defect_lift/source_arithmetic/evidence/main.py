"""Rebuild complete-source auxiliaries, pencils, and exact controls.

Default: all 40 retained source auxiliaries, all 32 retained pencil
polynomials, 96 balanced-power identities, two branch determinants,
16 countermodel terms and 46,233 complete hops from seeds 1..4096.
--quick reduces auxiliaries to the first case of each (block, cut, slope)
design, pencils to the first order of each family, and orbit seeds to 128.
Both modes retain the complete function and cycle controls.
Expected runtime: tens of seconds. Single-threaded python-flint; no external
inputs. Proofs, not these finite checks, establish the analytic statements.
Every decision about content, valuation, roots or gain uses exact arithmetic.
Diagnostic logarithms are not acceptance tests. Output is disposable.
"""

# ruff: noqa: E402
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))
import branch_zero_test as branches
import logarithmic_probe as hops
import nonlinear_zero as nonlinear
import source_auxiliary as auxiliaries
import stride_hankel as pencils
from source_checks import checker, require


def first_designs(rows, keys, quick):
    if not quick:
        return rows
    seen, selected = set(), []
    for row in rows:
        key = tuple(row[k] for k in keys)
        if key not in seen:
            seen.add(key)
            selected.append(row)
    return selected


def rebuild_auxiliaries(quick):
    inputs = json.loads((HERE / 'assets/original_polynomials.json').read_text())
    require(len(inputs) == 40, 'forty retained complete-source inputs')
    selected = first_designs(inputs, ('block', 'cut', 'slope'), quick)
    rebuilt = []
    for old in selected:
        result = auxiliaries.construct(
            old['degree'], old['zdegree'], old['block'], old['cut'], old['slope']
        )
        require(len(result) == 1, 'one-dimensional auxiliary kernel')
        new = result[0]
        for field in (
            'primitive_coefficients', 'denominator', 'full_gcd', 'H',
            'first_formal_order', 'positive_real_roots', 'actual_degree',
        ):
            require(new[field] == old[field], f'complete auxiliary witness: {field}')
        demand = sum(j + 1 for j in new['profile']) - 1
        require(new['rank'] == demand, 'full retained contact rank')
        require(new['first_formal_order'] == demand, 'first uncancelled coefficient')
        require(new['actual_degree'] == new['degree'], 'specialization retains degree')
        require(new['integer_root_obstruction_prime'] == 3, 'no integer root modulo three')
        if new['degree'] > 1:
            require(new['exact_gain_negative'], 'nonlinear norm strictly exceeds 2^H')
        rebuilt.append(new)
    if not quick:
        require(sum(r['degree'] > 1 for r in rebuilt) == 37, '37 nonlinear failures')
        require(sum(r['exact_gain_positive'] for r in rebuilt) == 1, 'one positive affine gain')
    return rebuilt


def rebuild_pencils(quick):
    inputs = json.loads((HERE / 'assets/pencil_polynomials.json').read_text())
    require(len(inputs) == 32, '32 retained complete pencil inputs')
    selected = first_designs(
        inputs, ('stride', 'col_stride', 'offset', 'normalization'), quick
    )
    rebuilt = []
    pencils.check_uniform_guards()
    for old in selected:
        new = pencils.construct(
            old['N'], old['stride'], old['name'], old['offset'],
            old['col_stride'], old['normalization'],
        )
        for field in (
            'primitive_coefficients', 'denominator', 'full_gcd', 'other_gcd',
            'H', 'denominator_2', 'denominator_3', 'gcd_2', 'gcd_3',
            'gain_positive', 'gain_negative', 'positive_coefficients',
        ):
            require(new[field] == old[field], f'complete pencil witness: {field}')
        require(new['positive_coefficients'], 'retained pencil has positive coefficients')
        rebuilt.append(new)
    return rebuilt


def component_identity():
    csk = pencils.csk
    for ell in range(16):
        for c, z in zip(csk.cs, csk.zs):
            even = c * csk.R**(ell + csk.tm(ell)) * csk.q**(ell * (2*ell-1)) * z**(2*ell)
            odd = c * csk.R**(ell+1) * csk.q**(ell * (2*ell+1)) * z**(2*ell+1)
            even_split = c * (csk.q**4)**(ell*(ell-1)//2) * (csk.R*csk.q*z*z)**ell * (
                (1+csk.R)/2 + (1-csk.R)*branches.sig(ell)/2
            )
            odd_split = c*csk.R*z * (csk.q**4)**(ell*(ell-1)//2) * (csk.R*csk.q**3*z*z)**ell
            require(even == even_split and odd == odd_split, 'actual q^4 component identity')


def actual_zero_controls():
    path = ROOT / 'wiki/theory/g1_tower/L1451_affine_carry_certificates/evidence/main.py'
    spec = importlib.util.spec_from_file_location('original_source_zero_controls', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.zero_controls(checker)
    require(pencils.Q(32, 25) > 1, 'five-map inverse ratio fails real convergence')


def main():
    args = evidence_parser(__doc__).parse_args()
    component_identity()
    actual_zero_controls()
    branch_rows = [branches.run(b) for b in (4, 8)]
    require(
        [r['normalized_determinant_v2'] for r in branch_rows] == [13440, 217600],
        'actual four/eight branch determinant valuations',
    )
    powers = nonlinear.actual_source_power_test()
    countermodel = nonlinear.specialization_countermodel()
    complete_hops = hops.actual_hops(128 if args.quick else 4096)
    if not args.quick:
        require(complete_hops['identities'] == 46233, 'complete hop count')
        require(complete_hops['dependent'] == 2880, 'dependent-face count')
        require(complete_hops['positive_clearance'] == 28930, 'positive-clearance count')
    auxiliary_rows = rebuild_auxiliaries(args.quick)
    pencil_rows = rebuild_pencils(args.quick)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(json.dumps(dict(
        reduced_scope=args.quick, branches=branch_rows, powers=powers,
        countermodel=countermodel, complete_hops=complete_hops,
        formal_costs=hops.formal_costs(), cycles=hops.controls(),
        auxiliaries=auxiliary_rows, pencils=pencil_rows,
    ), indent=2) + '\n')
    print(f'Complete-source auxiliaries: {len(auxiliary_rows)}; pencils: {len(pencil_rows)}; '
          f'balanced-power checks: {len(powers["checks"])}; complete hops: {complete_hops["identities"]}.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
